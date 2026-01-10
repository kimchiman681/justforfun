"""Performance metrics and analysis for backtesting results."""

from typing import Optional

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from ..engine.backtester import BacktestResult


class PerformanceAnalyzer:
    """Analyze and visualize backtest performance."""

    def __init__(self, result: BacktestResult):
        """
        Initialize the analyzer.

        Args:
            result: BacktestResult from a backtest run
        """
        self.result = result

    def calculate_sharpe_ratio(
        self, risk_free_rate: float = 0.0, periods_per_year: int = 365 * 24
    ) -> float:
        """
        Calculate the Sharpe ratio.

        Args:
            risk_free_rate: Annual risk-free rate (default: 0)
            periods_per_year: Number of trading periods per year

        Returns:
            Sharpe ratio
        """
        returns = self.result.equity_curve.pct_change().dropna()

        if len(returns) == 0 or returns.std() == 0:
            return 0.0

        excess_returns = returns - risk_free_rate / periods_per_year
        sharpe = excess_returns.mean() / returns.std() * np.sqrt(periods_per_year)

        return sharpe

    def calculate_sortino_ratio(
        self, risk_free_rate: float = 0.0, periods_per_year: int = 365 * 24
    ) -> float:
        """
        Calculate the Sortino ratio (uses downside deviation only).

        Args:
            risk_free_rate: Annual risk-free rate (default: 0)
            periods_per_year: Number of trading periods per year

        Returns:
            Sortino ratio
        """
        returns = self.result.equity_curve.pct_change().dropna()

        if len(returns) == 0:
            return 0.0

        downside_returns = returns[returns < 0]

        if len(downside_returns) == 0 or downside_returns.std() == 0:
            return float("inf") if returns.mean() > 0 else 0.0

        excess_returns = returns.mean() - risk_free_rate / periods_per_year
        sortino = excess_returns / downside_returns.std() * np.sqrt(periods_per_year)

        return sortino

    def calculate_max_drawdown(self) -> tuple[float, float]:
        """
        Calculate maximum drawdown.

        Returns:
            Tuple of (max_drawdown_amount, max_drawdown_percent)
        """
        equity = self.result.equity_curve
        peak = equity.expanding(min_periods=1).max()
        drawdown = equity - peak
        drawdown_pct = (equity / peak - 1) * 100

        max_dd = drawdown.min()
        max_dd_pct = drawdown_pct.min()

        return max_dd, max_dd_pct

    def calculate_calmar_ratio(self, periods_per_year: int = 365 * 24) -> float:
        """
        Calculate Calmar ratio (annual return / max drawdown).

        Args:
            periods_per_year: Number of trading periods per year

        Returns:
            Calmar ratio
        """
        _, max_dd_pct = self.calculate_max_drawdown()

        if max_dd_pct == 0:
            return 0.0

        # Annualized return
        total_periods = len(self.result.equity_curve)
        total_return = self.result.total_return_percent / 100

        if total_periods < 2:
            return 0.0

        annual_return = (1 + total_return) ** (periods_per_year / total_periods) - 1

        calmar = (annual_return * 100) / abs(max_dd_pct)

        return calmar

    def calculate_profit_factor(self) -> float:
        """
        Calculate profit factor (gross profit / gross loss).

        Returns:
            Profit factor
        """
        gross_profit = sum(t.pnl for t in self.result.trades if t.pnl > 0)
        gross_loss = abs(sum(t.pnl for t in self.result.trades if t.pnl < 0))

        if gross_loss == 0:
            return float("inf") if gross_profit > 0 else 0.0

        return gross_profit / gross_loss

    def get_metrics_summary(self) -> dict:
        """
        Get a dictionary of all performance metrics.

        Returns:
            Dictionary with all metrics
        """
        max_dd, max_dd_pct = self.calculate_max_drawdown()

        avg_win = 0.0
        avg_loss = 0.0
        winning_trades = [t for t in self.result.trades if t.pnl > 0]
        losing_trades = [t for t in self.result.trades if t.pnl < 0]

        if winning_trades:
            avg_win = sum(t.pnl for t in winning_trades) / len(winning_trades)
        if losing_trades:
            avg_loss = sum(t.pnl for t in losing_trades) / len(losing_trades)

        return {
            "initial_capital": self.result.initial_capital,
            "final_capital": self.result.final_capital,
            "total_return": self.result.total_return,
            "total_return_percent": self.result.total_return_percent,
            "num_trades": self.result.num_trades,
            "winning_trades": self.result.winning_trades,
            "losing_trades": self.result.losing_trades,
            "win_rate": self.result.win_rate,
            "avg_winning_trade": avg_win,
            "avg_losing_trade": avg_loss,
            "profit_factor": self.calculate_profit_factor(),
            "sharpe_ratio": self.calculate_sharpe_ratio(),
            "sortino_ratio": self.calculate_sortino_ratio(),
            "max_drawdown": max_dd,
            "max_drawdown_percent": max_dd_pct,
            "calmar_ratio": self.calculate_calmar_ratio(),
        }

    def print_summary(self) -> None:
        """Print a formatted summary of performance metrics."""
        metrics = self.get_metrics_summary()

        print("\n" + "=" * 50)
        print("BACKTEST PERFORMANCE SUMMARY")
        print("=" * 50)

        print(f"\n{'Capital':-^50}")
        print(f"Initial Capital:     ${metrics['initial_capital']:,.2f}")
        print(f"Final Capital:       ${metrics['final_capital']:,.2f}")
        print(f"Total Return:        ${metrics['total_return']:,.2f}")
        print(f"Total Return %:      {metrics['total_return_percent']:.2f}%")

        print(f"\n{'Trade Statistics':-^50}")
        print(f"Total Trades:        {metrics['num_trades']}")
        print(f"Winning Trades:      {metrics['winning_trades']}")
        print(f"Losing Trades:       {metrics['losing_trades']}")
        print(f"Win Rate:            {metrics['win_rate']:.2f}%")
        print(f"Avg Winning Trade:   ${metrics['avg_winning_trade']:.2f}")
        print(f"Avg Losing Trade:    ${metrics['avg_losing_trade']:.2f}")
        print(f"Profit Factor:       {metrics['profit_factor']:.2f}")

        print(f"\n{'Risk Metrics':-^50}")
        print(f"Sharpe Ratio:        {metrics['sharpe_ratio']:.2f}")
        print(f"Sortino Ratio:       {metrics['sortino_ratio']:.2f}")
        print(f"Max Drawdown:        ${metrics['max_drawdown']:.2f}")
        print(f"Max Drawdown %:      {metrics['max_drawdown_percent']:.2f}%")
        print(f"Calmar Ratio:        {metrics['calmar_ratio']:.2f}")

        print("\n" + "=" * 50)

    def plot_equity_curve(
        self, title: str = "Equity Curve", save_path: Optional[str] = None
    ) -> None:
        """
        Plot the equity curve.

        Args:
            title: Plot title
            save_path: Path to save the plot (optional)
        """
        fig, ax = plt.subplots(figsize=(12, 6))

        ax.plot(self.result.equity_curve.index, self.result.equity_curve.values)
        ax.set_title(title)
        ax.set_xlabel("Date")
        ax.set_ylabel("Equity ($)")
        ax.grid(True, alpha=0.3)

        # Add horizontal line at initial capital
        ax.axhline(
            y=self.result.initial_capital,
            color="gray",
            linestyle="--",
            alpha=0.5,
            label="Initial Capital",
        )
        ax.legend()

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=150)
        else:
            plt.show()

        plt.close()

    def plot_drawdown(
        self, title: str = "Drawdown", save_path: Optional[str] = None
    ) -> None:
        """
        Plot the drawdown over time.

        Args:
            title: Plot title
            save_path: Path to save the plot (optional)
        """
        equity = self.result.equity_curve
        peak = equity.expanding(min_periods=1).max()
        drawdown_pct = (equity / peak - 1) * 100

        fig, ax = plt.subplots(figsize=(12, 4))

        ax.fill_between(
            drawdown_pct.index, drawdown_pct.values, 0, color="red", alpha=0.3
        )
        ax.plot(drawdown_pct.index, drawdown_pct.values, color="red", linewidth=1)
        ax.set_title(title)
        ax.set_xlabel("Date")
        ax.set_ylabel("Drawdown (%)")
        ax.grid(True, alpha=0.3)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=150)
        else:
            plt.show()

        plt.close()
