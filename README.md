# Trading Strategy Project

A comprehensive trading strategy implementation using Alpaca API for paper trading with multiple algorithmic approaches.

## Overview

This project implements several automated trading strategies for equity markets using historical and real-time data from the Alpaca broker API. All trading is performed in paper trading mode for backtesting and simulation purposes.

## Project Structure

### Core Modules

#### **brokarapi.py**
Core broker integration and order management module.
- **Features:**
  - Market order execution
  - Limit order execution
  - Stop-limit order execution
  - Integration with Alpaca Trading Client
- **Key Functions:**
  - `place_market_order()`: Execute market orders
  - `place_limit_order()`: Execute limit orders with specified price targets
- **Example:** Places market orders to buy/sell JPM shares

#### **emamacd.py**
EMA (Exponential Moving Average) and MACD (Moving Average Convergence Divergence) strategy.
- **Features:**
  - Fetches historical stock data (15-minute bars)
  - Calculates 13-period and 30-period EMAs
  - Uses Alpaca historical data client for 60-day lookback
  - Paper trading client integration
- **Data Range:** 60 days of historical dataa
- **Timeframe:** 15-minute bars

#### **ertt.py**
EMA Crossover with ADX (Average Directional Index) strategy - Backtesting focused.
- **Features:**
  - EMA Crossover strategy (13-period short, 30-period long)
  - ADX trend strength indicator (10-period window)
  - Backtesting framework integration
  - Customizable strategy parameters
- **Parameters:**
  - EMA Short Window: 13
  - EMA Long Window: 30
  - ADX Window: 10
  - ADX Threshold: 30
- **Framework:** Uses `backtesting.py` library for strategy backtesting

#### **livstream.py**
Real-time streaming and Z-score based mean reversion strategy.
- **Features:**
  - WebSocket live data streaming
  - Z-score calculation for mean reversion signals
  - Automatic order execution based on signals
  - Async data processing
- **Signals:**
  - **Buy Signal:** Z-score < -2 (price oversold)
  - **Sell Signal:** Z-score > 2 (price overbought)
- **Window:** 15-period rolling window for statistics
- **Default Asset:** JPM (JP Morgan)

#### **smv.py**
Statistical Mean Variance (SMV) strategy using rolling statistics.
- **Features:**
  - Calculates rolling mean and standard deviation
  - 50-period rolling window analysis
  - Historical data analysis (60-day lookback)
  - 15-minute bar data
- **Timeframe:** 15-minute bars
- **Default Asset:** JPM (JP Morgan)

## Setup & Installation

### Prerequisites
- Python 3.8+
- Alpaca API account (paper trading enabled)
- Environment variables configured

### Dependencies
```bash
pip install alpaca-py python-decouple pandas numpy ta backtesting matplotlib
```

### Configuration

Create a `.env` file in the project root:
```
ALPACA_KEY=your_api_key_here
ALPACA_SECRET=your_secret_key_here
```

The project uses `python-decouple` to load these credentials securely.

## Usage

### Running Individual Strategies

**EMA/MACD Strategy:**
```bash
python emamacd.py
```

**Backtesting EMA+ADX Strategy:**
```bash
python ertt.py
```

**Live Stream Z-Score Strategy:**
```bash
python livstream.py
```

**Statistical Mean Variance Analysis:**
```bash
python smv.py
```

**Place Orders via Broker API:**
```bash
python brokarapi.py
```

## Strategy Details

### 1. EMA Crossover (emamacd.py)
- Uses 13-period and 30-period exponential moving averages
- Traditional trend-following approach
- Buy when short EMA crosses above long EMA
- Sell when short EMA crosses below long EMA

### 2. EMA + ADX (ertt.py)
- Combines EMA crossover with ADX trend confirmation
- ADX > 30 indicates strong trend (filters out ranging markets)
- Reduces false signals in low-volatility conditions
- Suitable for backtesting and parameter optimization

### 3. Z-Score Mean Reversion (livstream.py)
- Real-time streaming of price data
- Identifies statistical outliers using Z-score
- Assumes price reverts to mean
- Lower latency trading with async processing
- Suitable for short-term trades

### 4. Rolling Statistics (smv.py)
- Calculates rolling mean and standard deviation
- Statistical deviation analysis
- 50-period rolling window
- Foundation for volatility-based strategies

## Trading Mode

⚠️ **All trading is executed in PAPER TRADING mode** - no real money is used. This is suitable for:
- Strategy development and testing
- Parameter optimization
- Learning and experimentation
- Risk-free backtesting

## Data Source

- **Provider:** Alpaca Markets
- **Data Types:** OHLC bars (Open, High, Low, Close)
- **Timeframes:** 15-minute bars, daily data
- **Default Symbol:** JPM (JP Morgan Chase)
- **Historical Lookback:** 60 days

## Technical Indicators Used

- **EMA (Exponential Moving Average):** Trend identification
- **MACD:** Momentum and trend confirmation
- **ADX (Average Directional Index):** Trend strength measurement
- **Z-Score:** Statistical normalization for mean reversion
- **Rolling Statistics:** Volatility and deviation analysis

## Important Notes

1. **Paper Trading Only:** All orders execute in paper trading environment
2. **API Credentials:** Requires valid Alpaca API keys with paper trading enabled
3. **Market Hours:** Strategies are optimized for US equity market hours
4. **Risk Management:** Implement proper position sizing and stop-loss strategies before live trading
5. **Backtesting:** Use `ertt.py` for thorough backtesting before deploying strategies

## Requirements

- alpaca-py >= 0.8.0
- python-decouple >= 3.5
- pandas >= 1.3.0
- numpy >= 1.20.0
- ta >= 0.10.0
- backtesting >= 0.3.3
- matplotlib >= 3.4.0

## License

CQF Final Project - Trading Strategies

## Author

Varsha Asarda
