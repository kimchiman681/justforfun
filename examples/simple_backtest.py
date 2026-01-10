#!/usr/bin/env python3
"""
Simple backtest example demonstrating the crypto backtester framework.

This example shows how to:
1. Fetch historical data from an exchange
2. Create and apply a trading strategy
3. Run a backtest
4. Analyze the results
"""

from crypto_backtester.data.fetcher import DataFetcher
from crypto_backtester.strategies.examples import SMAStrategy, RSIStrategy, MACDStrategy
from crypto_backtester.engine.backtester import Backtester
from crypto_backtester.analysis.metrics import PerformanceAnalyzer


def main():
    # Initialize data fetcher (using Binance by default)
    print("Fetching historical data...")
    fetcher = DataFetcher(exchange="binance")

    # Fetch 1000 hourly candles for BTC/USDT
    data = fetcher.fetch_ohlcv(
        symbol="BTC/USDT",
        timeframe="1h",
        limit=1000,
    )
    print(f"Fetched {len(data)} candles")
    print(f"Date range: {data.index[0]} to {data.index[-1]}")

    # Create strategies to test
    strategies = [
        SMAStrategy(short_window=10, long_window=30),
        SMAStrategy(short_window=20, long_window=50),
        RSIStrategy(period=14, oversold=30, overbought=70),
        MACDStrategy(fast_period=12, slow_period=26, signal_period=9),
    ]

    # Initialize backtester
    backtester = Backtester(
        initial_capital=10000,
        commission=0.001,  # 0.1% commission
        slippage=0.0005,  # 0.05% slippage
    )

    # Run backtest for each strategy
    print("\n" + "=" * 60)
    print("RUNNING BACKTESTS")
    print("=" * 60)

    best_strategy = None
    best_return = float("-inf")

    for strategy in strategies:
        print(f"\nTesting: {strategy.name}")

        # Run backtest
        result = backtester.run(data, strategy, position_size=0.95)

        # Analyze results
        analyzer = PerformanceAnalyzer(result)
        metrics = analyzer.get_metrics_summary()

        print(f"  Total Return: {metrics['total_return_percent']:.2f}%")
        print(f"  Win Rate: {metrics['win_rate']:.2f}%")
        print(f"  Sharpe Ratio: {metrics['sharpe_ratio']:.2f}")
        print(f"  Max Drawdown: {metrics['max_drawdown_percent']:.2f}%")

        if metrics["total_return_percent"] > best_return:
            best_return = metrics["total_return_percent"]
            best_strategy = (strategy, result)

    # Print detailed summary for best strategy
    if best_strategy:
        print("\n" + "=" * 60)
        print(f"BEST STRATEGY: {best_strategy[0].name}")
        print("=" * 60)

        analyzer = PerformanceAnalyzer(best_strategy[1])
        analyzer.print_summary()

        # Optionally save plots
        # analyzer.plot_equity_curve(save_path="equity_curve.png")
        # analyzer.plot_drawdown(save_path="drawdown.png")


if __name__ == "__main__":
    main()
