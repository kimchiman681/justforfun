"""Base strategy class for backtesting."""

from abc import ABC, abstractmethod

import pandas as pd


class BaseStrategy(ABC):
    """
    Abstract base class for trading strategies.

    All custom strategies should inherit from this class and implement
    the generate_signals method.
    """

    def __init__(self, name: str = "BaseStrategy"):
        """
        Initialize the strategy.

        Args:
            name: Strategy name for identification
        """
        self.name = name

    @abstractmethod
    def generate_signals(self, data: pd.DataFrame) -> pd.Series:
        """
        Generate trading signals based on the input data.

        Args:
            data: DataFrame with OHLCV data (columns: open, high, low, close, volume)

        Returns:
            Series with signals:
                1 = Buy signal
                -1 = Sell signal
                0 = Hold/No action
        """
        pass

    def validate_data(self, data: pd.DataFrame) -> bool:
        """
        Validate that the input data has required columns.

        Args:
            data: DataFrame to validate

        Returns:
            True if valid, raises ValueError otherwise
        """
        required_columns = ["open", "high", "low", "close", "volume"]
        missing = [col for col in required_columns if col not in data.columns]

        if missing:
            raise ValueError(f"Missing required columns: {missing}")

        return True

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name='{self.name}')"
