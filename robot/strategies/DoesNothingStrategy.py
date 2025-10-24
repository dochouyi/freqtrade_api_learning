from freqtrade.strategy.interface import IStrategy
from typing import Dict, List, Optional
from functools import reduce
from pandas import DataFrame, Series
import talib.abstract as ta
import logging
import pandas as pd
import numpy as np
from datetime import datetime, timedelta, timezone
from freqtrade.persistence import Trade,Order
import time


logger = logging.getLogger(__name__)


class DoesNothingStrategy(IStrategy):

    minimal_roi = {
        "0": 0.01
    }
    stoploss = -0.05
    timeframe = '1m'
    startup_candle_count = 10
    process_only_new_candles = False
    use_exit_signal = True
    use_custom_stoploss = True
    position_adjustment_enable = True  # 启用加仓
    # 例子特定变量
    max_entry_position_adjustment = 5  # 最多补仓5次
    # 该数字在下面有进一步说明
    max_dca_multiplier = 2          # 每次补仓翻倍
    use_custom_roi = True


    def populate_indicators(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        logger.info('populate_indicators')
        # dataframe['rsi'] = ta.RSI(dataframe, 4)
        # # logger.info(dataframe.iloc[-1])
        #
        # if self.dp.runmode.value in ('live', 'dry_run'):
        #     ticker = self.dp.ticker(metadata['pair'])
        #     # logger.info(ticker)
        #
        #     last_price = ticker['last']
        #     logger.info(f"Last price is {last_price}")

        return dataframe

    def populate_entry_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        logger.info('populate_entry_trend')

        dataframe['enter_long'] = 0
        dataframe.loc[
            (
            ),
            'enter_long'] = 0

        dataframe.at[dataframe.index[-1], 'enter_long'] = 1
        logger.info('enter_long')

        return dataframe

    def populate_exit_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        logger.info('populate_exit_trend')
        dataframe['exit_long'] = 0
        dataframe.loc[
            (
            ),
            'exit_long'] = 0


        # dataframe.at[dataframe.index[-1], 'exit_long'] = 1
        # logger.info('exit_long')
        return dataframe



    def bot_start(self, **kwargs) -> None:

        logger.info('bot_start')
        # if self.config["runmode"].value in ("live", "dry_run"):
        #     logger.info(self.config["runmode"].value)


    def bot_loop_start(self, current_time: datetime, **kwargs) -> None:

        logger.info('bot_loop_start')


    def custom_stake_amount(self, pair: str, current_time: datetime, current_rate: float,
                            proposed_stake: float, min_stake: Optional[float], max_stake: float,
                            leverage: float, entry_tag: Optional[str], side: str,
                            **kwargs) -> float:

        logger.info('custom_stake_amount')
        # logger.info(proposed_stake)
        return proposed_stake


    def custom_exit(self, pair: str, trade: 'Trade', current_time: 'datetime', current_rate: float,
                    current_profit: float, **kwargs):

        logger.info('custom_exit')
        # return 'exit'

    def custom_stoploss(self, pair: str, trade: 'Trade', current_time: datetime,
                        current_rate: float, current_profit: float, after_fill: bool,
                        **kwargs) -> Optional[float]:

        logger.info('custom_stoploss')
        # return -0.001

    def custom_roi(self, pair: str, trade: Trade, current_time: datetime, trade_duration: int,
                   entry_tag: str | None, side: str, **kwargs) -> float | None:
        logger.info('custom_roi')
        # return 0.05 if side == "long" else 0.02


    def custom_entry_price(self, pair: str, trade: Optional['Trade'], current_time: datetime, proposed_rate: float,
                           entry_tag: Optional[str], side: str, **kwargs) -> float:
        logger.info('custom_entry_price')
        # logger.info(proposed_rate)

        return proposed_rate

    def custom_exit_price(self, pair: str, trade: Trade,
                          current_time: datetime, proposed_rate: float,
                          current_profit: float, exit_tag: Optional[str], **kwargs) -> float:


        logger.info('custom_exit_price')


    def check_entry_timeout(self, pair: str, trade: 'Trade', order: 'Order',
                            current_time: datetime, **kwargs) -> bool:
        logger.info('check_entry_timeout')
        return False

    def check_exit_timeout(self, pair: str, trade: Trade, order: 'Order',
                           current_time: datetime, **kwargs) -> bool:
        logger.info('check_exit_timeout')
        return False

    def confirm_trade_entry(self, pair: str, order_type: str, amount: float, rate: float,
                            time_in_force: str, current_time: datetime, entry_tag: Optional[str],
                            side: str, **kwargs) -> bool:
        logger.info('confirm_trade_entry')
        return True

    def confirm_trade_exit(self, pair: str, trade: Trade, order_type: str, amount: float,
                           rate: float, time_in_force: str, exit_reason: str,
                           current_time: datetime, **kwargs) -> bool:

        logger.info('confirm_trade_exit')
        return True


    def adjust_trade_position(self, trade: Trade, current_time: datetime,
                              current_rate: float, current_profit: float,
                              min_stake: Optional[float], max_stake: float,
                              current_entry_rate: float, current_exit_rate: float,
                              current_entry_profit: float, current_exit_profit: float,
                              **kwargs) -> Optional[float]:


        logger.info('adjust_trade_position')
        return None

    def adjust_entry_price(self, trade: Trade, order: Optional[Order], pair: str,
                           current_time: datetime, proposed_rate: float, current_order_rate: float,
                           entry_tag: Optional[str], side: str, **kwargs) -> float:

        logger.info('adjust_entry_price')
        return current_order_rate


    def leverage(self, pair: str, current_time: datetime, current_rate: float, **kwargs) -> float:
        logger.info(f'leverage')
        return 10

    def order_filled(self, pair: str, trade: Trade, order: Order, current_time: datetime, **kwargs) -> None:

        logger.info(f'order_filled')
        return None