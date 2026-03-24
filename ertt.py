from decouple import config
import pandas as pd
from datetime import datetime, timedelta
from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import StockBarsRequest
from alpaca.data.timeframe import TimeFrame, TimeFrameUnit
from backtesting import Backtest, Strategy
from backtesting.lib import crossover
from backtesting.test import SMA, GOOG
import pandas as pd
import ta
import matplotlib.pyplot as plt

# Get the tokens for API access
api_key = config("ALPACA_KEY")
secret_key = config("ALPACA_SECRET")

# Instantiate the historical data client
client = StockHistoricalDataClient(api_key, secret_key)


#  window_ema_short_range = range(8, 15, 1)  # e.g., from 8 to 14
#     window_ema_long_range = range(20, 31, 1)  # e.g., from 20 to 30
#     window_adx_range = range(10, 21, 2)       # e.g., from 10 to 20
#     adx_threshold_range = range(20, 31, 2)    # e.g., from 20 to 30

# Custom strategy class
class EMACrossADXStrategy(Strategy):
    window_ema_short = 13
    window_ema_long = 30
    window_adx = 10
    adx_threshold = 30
    
    def init(self):
        # Convert self.data to a DataFrame
        self.data_df = pd.DataFrame({
            'Close': self.data.Close,
            'High': self.data.High,
            'Low': self.data.Low
        })

        # Calculate indicators using ta
        self.data_df['EMA_13'] = ta.trend.ema_indicator(self.data_df['Close'], window=self.window_ema_short)
        self.data_df['EMA_30'] = ta.trend.ema_indicator(self.data_df['Close'], window=self.window_ema_long)
        self.data_df['ADX'] = ta.trend.adx(self.data_df['High'], self.data_df['Low'], self.data_df['Close'], window=self.window_adx)
        
        # Store the indicators back in the Backtesting class's data array
        self.ema_13 = self.I(lambda: self.data_df['EMA_13'].values)
        self.ema_30 = self.I(lambda: self.data_df['EMA_30'].values)
        self.adx = self.I(lambda: self.data_df['ADX'].values)
    
    def next(self):
        # Implement trading logic
        if crossover(self.ema_13, self.ema_30) and self.adx[-1] > self.adx_threshold:
            self.buy()
        elif crossover(self.ema_30, self.ema_13) and self.adx[-1] > self.adx_threshold:
            self.sell()
def retrieve_historical_data(symbol, start_date, end_date):
    """Retrieve historical data from Alpaca and format it for Backtesting."""
    timeframe = TimeFrame(15, TimeFrameUnit.Minute)
    request_params = StockBarsRequest(
        symbol_or_symbols=symbol,
        timeframe=timeframe,
        start=start_date,
        end=end_date
    )
    bars = client.get_stock_bars(request_params).df
    data = bars.loc[symbol].reset_index()
    data.columns = data.columns.str.strip()
    column_mapping = {
        'open': 'Open',
        'high': 'High',
        'low': 'Low',
        'close': 'Close',
        'volume': 'Volume',
        'Date': 'timestamp'
    }
    data.rename(columns=column_mapping, inplace=True)
    data['Date'] = pd.to_datetime(data['timestamp'])
    data.set_index('Date', inplace=True)
    data = data[['Open', 'High', 'Low', 'Close', 'Volume']]
    return data

def plot_data(data):
    plt.figure(figsize=(12, 6))
    plt.plot(data.index, data['Close'], label='Close Price')
    plt.title('Stock Price Over Time')
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.legend()
    plt.show()

if __name__ == "__main__":
    symbol = 'JPM'
    end_date = datetime.today() - timedelta(days=1)
    start_date = end_date - timedelta(days=60)
    
    data = retrieve_historical_data(symbol, start_date, end_date)
    if not data.empty:
        bt = Backtest(data, EMACrossADXStrategy, cash=10000, commission=.002)
        stats = bt.run()
        print(stats)
        plot_data(data)

    else:
        print("No data available for backtesting.")
