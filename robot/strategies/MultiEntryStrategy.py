from datetime import datetime, timedelta
from freqtrade.strategy import IStrategy
from freqtrade.persistence import Trade


class MultiEntryStrategy(IStrategy):
    position_adjustment_enable = True
    max_entry_position_adjustment = 9  # 额外入场 9 次,加首次共 10 次

    # 设置市场价格订单
    order_types = {
        "entry": "market",
        "exit": "market"
    }

    def adjust_trade_position(
            self,
            trade: Trade,
            current_time: datetime,
            current_rate: float,
            current_profit: float,
            min_stake: float,
            max_stake: float,
            current_entry_rate: float,
            current_exit_rate: float,
            current_entry_profit: float,
            current_exit_profit: float,
            **kwargs
    ):
        # 检查是否有未完成的订单
        if trade.has_open_orders:
            return None

            # 获取已完成的入场订单数量
        count_of_entries = trade.nr_of_successful_entries

        # 如果已经达到 10 次入场,不再继续
        if count_of_entries >= 10:
            return None

            # 检查距离上次入场是否已经过了 1 秒
        filled_entries = trade.select_filled_orders(trade.entry_side)
        if filled_entries:
            last_entry_time = filled_entries[-1].order_filled_date
            if (current_time - last_entry_time).total_seconds() < 1:
                return None

                # 返回入场金额(使用首次入场的金额)
        try:
            stake_amount = filled_entries[0].stake_amount_filled
            return stake_amount
        except Exception:
            return None