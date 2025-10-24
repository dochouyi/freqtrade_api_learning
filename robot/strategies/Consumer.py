from freqtrade.strategy import IStrategy, merge_informative_pair
from pandas import DataFrame
import numpy as np
import talib.abstract as ta

import logging

logger = logging.getLogger(__name__)

class ConsumerStrategy(IStrategy):
    INTERFACE_VERSION = 3

    # 参数设置
    timeframe = "1m"
    minimal_roi = {"0": 1}
    stoploss = -0.5

    trailing_stop = False
    process_only_new_candles = False
    use_exit_signal = False
    can_short = True

    # 预期从生产者数据合并后存在的列名（默认后缀为 default），这行代码在代码中无作用，只用用来看
    _columns_to_expect = ['rsi_default', 'bb_lowerband_default',
                          'bb_middleband_default','bb_upperband_default','tema_default']

    def populate_indicators(self, dataframe: DataFrame, metadata: dict) -> DataFrame:

        timeframe = self.timeframe

        producer_pairs = self.dp.get_producer_pairs()
        logging.info(f"Available producer pairs: {producer_pairs}")

        if len(producer_pairs) == 0:
            return dataframe
        producer_dataframe, _ = self.dp.get_producer_df(producer_pairs[0])  #返回的第二个数据是时间

        logging.info(f"Producer dataframe for {producer_pairs[0]}: {producer_dataframe.columns}")

        merged_dataframe = merge_informative_pair(
            dataframe, producer_dataframe,
            timeframe, timeframe,   #两者时间框架一致（都是 "1m"）
            append_timeframe=False,    #append_timeframe=False：不在列名中附加时间框架后缀。
            suffix="default"    #对合并进来的列加上 “_default” 后缀，避免和本地列冲突
        )
        logging.info(f"Merged dataframe columns: {merged_dataframe.columns}")
        return merged_dataframe


    def populate_entry_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        return dataframe


    def populate_exit_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:

        return dataframe
