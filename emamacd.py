
from decouple import config
import pandas as pd
from datetime import datetime, date, timedelta
from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import StockBarsRequest
from alpaca.data.timeframe import TimeFrame, TimeFrameUnit
import numpy as np
from alpaca.trading.client import TradingClient
from alpaca.trading.requests import  MarketOrderRequest
from alpaca.trading.enums import OrderSide, TimeInForce
import matplotlib.pyplot as plt
import ta 

# Get the tokens for API access
api_key = config("ALPACA_KEY")
secret_key = config("ALPACA_SECRET")

# instatiate the trading client
client = StockHistoricalDataClient(api_key, secret_key)

# Initialize trading client
trading_client = TradingClient(api_key, secret_key, paper=True)



# Define the date range and frequency
end_date = datetime.today() - timedelta(days=1)
start_date = end_date - timedelta(days=60)
timeframe = TimeFrame(15, TimeFrameUnit.Minute)


#To get data from stocks,you will use request models by providing a 'stockBarRequest' Object.
#Historical data
request_params = StockBarsRequest(
    symbol_or_symbols = 'JPM',
    timeframe = timeframe,
    start= start_date,
    end = end_date
)

#Dataframe of stock data
bars = client.get_stock_bars(request_params).df

data = bars.loc['JPM']

# Calculate 12-period and 26-period EMAs
data['EMA_13'] = ta.trend.ema_indicator(data['close'], window=13)
data['EMA_30'] = ta.trend.ema_indicator(data['close'], window=30)

# Calculate ADX with a 14-period window
data['ADX'] = ta.trend.adx(data['high'], data['low'], data['close'], window=10)

def trend_signal(ema_13, ema_30, adx, adx_threshold=30):
    if ema_13 > ema_30 and adx > adx_threshold: 
        return 'Buy'
    elif ema_13 < ema_30 and adx > adx_threshold:
        return 'Sell'
    else:
        return 'Hold'

# Apply the trading logic to each row
data['TrendSignal'] = data.apply(lambda x: trend_signal(x['EMA_13'], x['EMA_30'], x['ADX']), axis=1)
filtered_df = data[data['TrendSignal'].isin(['Buy', 'Sell'])]
print(filtered_df)
