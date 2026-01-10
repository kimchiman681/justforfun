# Crypto Backtester

A Python-based cryptocurrency trading strategy backtesting framework.

## Features

- **Data Fetching**: Fetch historical OHLCV data from multiple exchanges via CCXT
- **Strategy Framework**: Easy-to-use base class for implementing custom trading strategies
- **Backtesting Engine**: Fast and accurate backtesting with realistic trade simulation
- **Performance Analysis**: Comprehensive metrics including Sharpe ratio, max drawdown, win rate, and more

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

```python
from crypto_backtester.data.fetcher import DataFetcher
from crypto_backtester.strategies.examples import SMAStrategy
from crypto_backtester.engine.backtester import Backtester
from crypto_backtester.analysis.metrics import PerformanceAnalyzer

# Fetch historical data
fetcher = DataFetcher(exchange='binance')
data = fetcher.fetch_ohlcv('BTC/USDT', timeframe='1h', limit=1000)

# Create strategy
strategy = SMAStrategy(short_window=10, long_window=30)

# Run backtest
backtester = Backtester(initial_capital=10000)
results = backtester.run(data, strategy)

# Analyze performance
analyzer = PerformanceAnalyzer(results)
analyzer.print_summary()
```

## Project Structure

```
crypto_backtester/
├── data/
│   └── fetcher.py          # Data fetching from exchanges
├── strategies/
│   ├── base.py             # Base strategy class
│   └── examples.py         # Example strategies (SMA, RSI, etc.)
├── engine/
│   └── backtester.py       # Backtesting engine
└── analysis/
    └── metrics.py          # Performance metrics
```

## Creating Custom Strategies

```python
from crypto_backtester.strategies.base import BaseStrategy

class MyStrategy(BaseStrategy):
    def __init__(self, param1, param2):
        super().__init__()
        self.param1 = param1
        self.param2 = param2

    def generate_signals(self, data):
        # Your strategy logic here
        # Return: 1 for buy, -1 for sell, 0 for hold
        signals = []
        for i in range(len(data)):
            # Example logic
            signals.append(0)
        return signals
```

## Supported Exchanges

- Binance
- Coinbase
- Kraken
- Upbit
- And more (via CCXT)

## License

MIT License
