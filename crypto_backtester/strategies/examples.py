"""Example trading strategies."""

import pandas as pd
import numpy as np

from .base import BaseStrategy


class SMAStrategy(BaseStrategy):
    """
    Simple Moving Average Crossover Strategy.

    Generates buy signals when the short-term SMA crosses above the long-term SMA,
    and sell signals when the short-term SMA crosses below the long-term SMA.
    """

    def __init__(self, short_window: int = 10, long_window: int = 30):
        """
        Initialize SMA strategy.

        Args:
            short_window: Period for short-term SMA
            long_window: Period for long-term SMA
        """
        super().__init__(name=f"SMA({short_window},{long_window})")
        self.short_window = short_window
        self.long_window = long_window

    def generate_signals(self, data: pd.DataFrame) -> pd.Series:
        """Generate signals based on SMA crossover."""
        self.validate_data(data)

        short_sma = data["close"].rolling(window=self.short_window).mean()
        long_sma = data["close"].rolling(window=self.long_window).mean()

        signals = pd.Series(0, index=data.index)

        # Buy when short SMA crosses above long SMA
        signals[(short_sma > long_sma) & (short_sma.shift(1) <= long_sma.shift(1))] = 1

        # Sell when short SMA crosses below long SMA
        signals[(short_sma < long_sma) & (short_sma.shift(1) >= long_sma.shift(1))] = -1

        return signals


class RSIStrategy(BaseStrategy):
    """
    RSI (Relative Strength Index) Strategy.

    Generates buy signals when RSI is below oversold level,
    and sell signals when RSI is above overbought level.
    """

    def __init__(
        self, period: int = 14, oversold: float = 30, overbought: float = 70
    ):
        """
        Initialize RSI strategy.

        Args:
            period: RSI calculation period
            oversold: RSI level considered oversold (buy signal)
            overbought: RSI level considered overbought (sell signal)
        """
        super().__init__(name=f"RSI({period},{oversold},{overbought})")
        self.period = period
        self.oversold = oversold
        self.overbought = overbought

    def _calculate_rsi(self, prices: pd.Series) -> pd.Series:
        """Calculate RSI indicator."""
        delta = prices.diff()

        gain = delta.where(delta > 0, 0)
        loss = (-delta).where(delta < 0, 0)

        avg_gain = gain.rolling(window=self.period).mean()
        avg_loss = loss.rolling(window=self.period).mean()

        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))

        return rsi

    def generate_signals(self, data: pd.DataFrame) -> pd.Series:
        """Generate signals based on RSI levels."""
        self.validate_data(data)

        rsi = self._calculate_rsi(data["close"])

        signals = pd.Series(0, index=data.index)

        # Buy when RSI crosses above oversold level
        signals[(rsi > self.oversold) & (rsi.shift(1) <= self.oversold)] = 1

        # Sell when RSI crosses below overbought level
        signals[(rsi < self.overbought) & (rsi.shift(1) >= self.overbought)] = -1

        return signals


class MACDStrategy(BaseStrategy):
    """
    MACD (Moving Average Convergence Divergence) Strategy.

    Generates buy signals when MACD line crosses above signal line,
    and sell signals when MACD line crosses below signal line.
    """

    def __init__(
        self, fast_period: int = 12, slow_period: int = 26, signal_period: int = 9
    ):
        """
        Initialize MACD strategy.

        Args:
            fast_period: Fast EMA period
            slow_period: Slow EMA period
            signal_period: Signal line EMA period
        """
        super().__init__(name=f"MACD({fast_period},{slow_period},{signal_period})")
        self.fast_period = fast_period
        self.slow_period = slow_period
        self.signal_period = signal_period

    def _calculate_macd(
        self, prices: pd.Series
    ) -> tuple[pd.Series, pd.Series, pd.Series]:
        """Calculate MACD indicator."""
        fast_ema = prices.ewm(span=self.fast_period, adjust=False).mean()
        slow_ema = prices.ewm(span=self.slow_period, adjust=False).mean()

        macd_line = fast_ema - slow_ema
        signal_line = macd_line.ewm(span=self.signal_period, adjust=False).mean()
        histogram = macd_line - signal_line

        return macd_line, signal_line, histogram

    def generate_signals(self, data: pd.DataFrame) -> pd.Series:
        """Generate signals based on MACD crossover."""
        self.validate_data(data)

        macd_line, signal_line, _ = self._calculate_macd(data["close"])

        signals = pd.Series(0, index=data.index)

        # Buy when MACD crosses above signal line
        signals[
            (macd_line > signal_line) & (macd_line.shift(1) <= signal_line.shift(1))
        ] = 1

        # Sell when MACD crosses below signal line
        signals[
            (macd_line < signal_line) & (macd_line.shift(1) >= signal_line.shift(1))
        ] = -1

        return signals
