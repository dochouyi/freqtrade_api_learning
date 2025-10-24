from freqtrade.strategy.interface import IStrategy
from pandas import DataFrame
from typing import Dict, List
import math

import logging
logger = logging.getLogger(__name__)


class TickerStrategy(IStrategy):
    INTERFACE_VERSION = 3
    timeframe = '1m'
    minimal_roi = {"0": 1}
    stoploss = -0.5
    trailing_stop = False
    process_only_new_candles = False
    use_exit_signal = False
    can_short = True

    def populate_indicators(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        # 检查 DataProvider 是否可用
        if self.dp:
            # 只在实盘或模拟盘模式下获取实时ticker数据
            if self.dp.runmode.value in ('live', 'dry_run'):
                ticker = self.dp.ticker(metadata['pair'])

                # ticker 包含更详细的价格信息
                logger.info(f"最新价格: {ticker['last']}")
                logger.info(f"买一价: {ticker['bid']}")
                logger.info(f"卖一价: {ticker['ask']}")

                # 24小时最高价
                high_24h = ticker['high']
                # 24小时最低价
                low_24h = ticker['low']
                # 24小时交易量(基础货币)
                volume_24h = ticker['baseVolume']
                # 24小时交易量(计价货币)
                quote_volume_24h = ticker['quoteVolume']

                # 使用logger打印输出
                logger.info(f"{metadata['pair']} - 24h最高: {high_24h}, 24h最低: {low_24h}, 24h交易量: {volume_24h}")


        return dataframe

    def populate_entry_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        return dataframe


    def populate_exit_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:

        return dataframe