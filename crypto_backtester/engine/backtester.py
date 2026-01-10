"""Backtesting engine for simulating trading strategies."""

from dataclasses import dataclass, field
from typing import Optional

import pandas as pd
import numpy as np

from ..strategies.base import BaseStrategy


@dataclass
class Trade:
    """Represents a single trade."""

    entry_time: pd.Timestamp
    entry_price: float
    exit_time: Optional[pd.Timestamp] = None
    exit_price: Optional[float] = None
    quantity: float = 0.0
    side: str = "long"  # "long" or "short"
    pnl: float = 0.0
    pnl_percent: float = 0.0


@dataclass
class BacktestResult:
    """Results from a backtest run."""

    initial_capital: float
    final_capital: float
    total_return: float
    total_return_percent: float
    trades: list[Trade] = field(default_factory=list)
    equity_curve: pd.Series = field(default_factory=pd.Series)
    positions: pd.Series = field(default_factory=pd.Series)
    signals: pd.Series = field(default_factory=pd.Series)

    @property
    def num_trades(self) -> int:
        """Total number of completed trades."""
        return len([t for t in self.trades if t.exit_time is not None])

    @property
    def winning_trades(self) -> int:
        """Number of profitable trades."""
        return len([t for t in self.trades if t.pnl > 0])

    @property
    def losing_trades(self) -> int:
        """Number of losing trades."""
        return len([t for t in self.trades if t.pnl < 0])

    @property
    def win_rate(self) -> float:
        """Percentage of winning trades."""
        if self.num_trades == 0:
            return 0.0
        return self.winning_trades / self.num_trades * 100


class Backtester:
    """
    Backtesting engine for evaluating trading strategies.

    Simulates trading on historical data with realistic assumptions.
    """

    def __init__(
        self,
        initial_capital: float = 10000.0,
        commission: float = 0.001,
        slippage: float = 0.0005,
    ):
        """
        Initialize the backtester.

        Args:
            initial_capital: Starting capital for the backtest
            commission: Trading commission as a decimal (e.g., 0.001 = 0.1%)
            slippage: Simulated slippage as a decimal (e.g., 0.0005 = 0.05%)
        """
        self.initial_capital = initial_capital
        self.commission = commission
        self.slippage = slippage

    def run(
        self,
        data: pd.DataFrame,
        strategy: BaseStrategy,
        position_size: float = 1.0,
    ) -> BacktestResult:
        """
        Run a backtest on the given data with the specified strategy.

        Args:
            data: DataFrame with OHLCV data
            strategy: Trading strategy to test
            position_size: Fraction of capital to use per trade (0-1)

        Returns:
            BacktestResult with detailed performance data
        """
        # Generate signals
        signals = strategy.generate_signals(data)

        # Initialize tracking variables
        capital = self.initial_capital
        position = 0.0
        entry_price = 0.0
        entry_time = None
        trades: list[Trade] = []
        equity_curve = []
        positions = []

        for i, (timestamp, row) in enumerate(data.iterrows()):
            current_price = row["close"]
            signal = signals.iloc[i]

            # Calculate current equity
            if position > 0:
                current_equity = capital + position * current_price
            else:
                current_equity = capital

            equity_curve.append(current_equity)
            positions.append(position)

            # Process signals
            if signal == 1 and position == 0:  # Buy signal, no position
                # Calculate position size
                trade_capital = capital * position_size
                execution_price = current_price * (1 + self.slippage)
                commission_cost = trade_capital * self.commission

                position = (trade_capital - commission_cost) / execution_price
                capital -= trade_capital
                entry_price = execution_price
                entry_time = timestamp

            elif signal == -1 and position > 0:  # Sell signal, have position
                # Close position
                execution_price = current_price * (1 - self.slippage)
                proceeds = position * execution_price
                commission_cost = proceeds * self.commission

                capital += proceeds - commission_cost

                # Record trade
                pnl = (execution_price - entry_price) * position - commission_cost
                pnl_percent = (execution_price / entry_price - 1) * 100

                trade = Trade(
                    entry_time=entry_time,
                    entry_price=entry_price,
                    exit_time=timestamp,
                    exit_price=execution_price,
                    quantity=position,
                    side="long",
                    pnl=pnl,
                    pnl_percent=pnl_percent,
                )
                trades.append(trade)

                position = 0.0
                entry_price = 0.0
                entry_time = None

        # Close any open position at the end
        if position > 0:
            final_price = data["close"].iloc[-1] * (1 - self.slippage)
            proceeds = position * final_price
            commission_cost = proceeds * self.commission
            capital += proceeds - commission_cost

            pnl = (final_price - entry_price) * position - commission_cost
            pnl_percent = (final_price / entry_price - 1) * 100

            trade = Trade(
                entry_time=entry_time,
                entry_price=entry_price,
                exit_time=data.index[-1],
                exit_price=final_price,
                quantity=position,
                side="long",
                pnl=pnl,
                pnl_percent=pnl_percent,
            )
            trades.append(trade)

        final_capital = capital
        total_return = final_capital - self.initial_capital
        total_return_percent = (final_capital / self.initial_capital - 1) * 100

        return BacktestResult(
            initial_capital=self.initial_capital,
            final_capital=final_capital,
            total_return=total_return,
            total_return_percent=total_return_percent,
            trades=trades,
            equity_curve=pd.Series(equity_curve, index=data.index),
            positions=pd.Series(positions, index=data.index),
            signals=signals,
        )
