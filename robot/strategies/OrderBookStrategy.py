from freqtrade.strategy.interface import IStrategy
from pandas import DataFrame
from typing import Dict, List
import math

import logging
logger = logging.getLogger(__name__)


class OrderBookStrategy(IStrategy):
    INTERFACE_VERSION = 3
    timeframe = '1m'
    minimal_roi = {"0": 1}
    stoploss = -0.5
    trailing_stop = False
    process_only_new_candles = False
    use_exit_signal = False
    can_short = True

    def populate_indicators(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        # 首先检查 DataProvider 是否可用
        if self.dp:
            # 只在实盘或模拟盘模式下获取订单簿
            if self.dp.runmode.value in ('live', 'dry_run'):
                # 获取订单簿数据,参数1表示获取最佳买卖价
                ob = self.dp.orderbook(metadata['pair'], 1)

                # 打印订单簿信息
                logger.info(f"交易对: {metadata['pair']}")
                logger.info(f"最佳买价: {ob['bids'][0][0]}, 数量: {ob['bids'][0][1]}")
                logger.info(f"最佳卖价: {ob['asks'][0][0]}, 数量: {ob['asks'][0][1]}")

                # 继续其他指标计算
        return dataframe

    def populate_entry_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        return dataframe


    def populate_exit_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:

        return dataframe