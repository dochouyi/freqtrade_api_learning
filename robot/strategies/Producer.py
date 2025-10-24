from freqtrade.strategy.interface import IStrategy
from pandas import DataFrame
import numpy as np
import talib.abstract as ta

import logging

logger = logging.getLogger(__name__)

class ProducerStrategy(IStrategy):
    INTERFACE_VERSION = 3

    # 参数设置
    timeframe = "1m"
    minimal_roi = {"0": 1}
    stoploss = -0.5

    trailing_stop = False
    process_only_new_candles = True
    use_exit_signal = False
    can_short = True


    @staticmethod
    def typical_price(df: DataFrame):
        # (high + low + close) / 3
        return (df['high'] + df['low'] + df['close']) / 3.0

    @staticmethod
    def bollinger_bands(series, window=20, stds=2.0):
        ma = series.rolling(window=window, min_periods=window).mean()
        sd = series.rolling(window=window, min_periods=window).std(ddof=0)
        upper = ma + stds * sd
        lower = ma - stds * sd
        return lower, ma, upper

    @staticmethod
    def crossed_above(series: DataFrame, level_or_series):
        # 返回一个布尔Series，表示当前bar是否从下方穿越到上方
        prev = series.shift(1)
        if np.isscalar(level_or_series):
            return (prev <= level_or_series) & (series > level_or_series)
        else:
            prev_level = level_or_series.shift(1)
            return (prev <= prev_level) & (series > level_or_series)
    def populate_indicators(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        # RSI
        dataframe['rsi'] = ta.RSI(dataframe)

        # Bollinger on Typical Price
        tp = self.typical_price(dataframe)
        bb_lower, bb_mid, bb_upper = self.bollinger_bands(tp, window=20, stds=2.0)
        dataframe['bb_lowerband'] = bb_lower
        dataframe['bb_middleband'] = bb_mid
        dataframe['bb_upperband'] = bb_upper

        # TEMA
        dataframe['tema'] = ta.TEMA(dataframe, timeperiod=9)

        return dataframe

    def populate_entry_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        return dataframe


    def populate_exit_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:

        return dataframe
