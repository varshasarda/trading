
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
from alpaca.trading.client import TradingClient
from alpaca.trading.requests import MarketOrderRequest
from alpaca.trading.enums import OrderSide, TimeInForce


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
# print(data)
# Calculate the rolling mean and standard deviation
window = 50
data['Rolling Mean'] = data['close'].rolling(window=window).mean()
data['Rolling Std'] = data['close'].rolling(window=window).std()

# Calculate the Z-Score
data['Z-Score'] = (data['close'] - data['Rolling Mean']) / data['Rolling Std']
import numpy as np

def z_score(price_series):
    mean = np.mean(price_series)
    std_dev = np.std(price_series)
    return (price_series[-1] - mean) / std_dev

def mean_reversion_signal(price_series):
    z = z_score(price_series)
    if z > 2.5:
        return "Sell"
    elif z < -2.5:
        return "Buy"
    else:
        return "Hold"



# # Plot the Z-Score
# plt.figure(figsize=(12, 6))
# plt.plot(data.index, data['Z-Score'], label='Z-Score')
# plt.axhline(2, color='red', linestyle='--', label='Overbought (Z=2)')
# plt.axhline(-2, color='green', linestyle='--', label='Oversold (Z=-2)')
# plt.axhline(0, color='blue', linestyle='-', label='Mean (Z=0)')
# plt.title('Z-Score for JPM')
# plt.xlabel('Date')
# plt.ylabel('Z-Score')
# plt.legend(loc='upper left')
# plt.show()

# Trading logic
current_zscore = data['Z-Score'].iloc[-1]
current_price = data['close'].iloc[-1]

if current_zscore < -2.5:
    # Buy signal
    print(f"Buying JPM at {current_price}, Z-Score: {current_zscore}")
    # market_order_data = MarketOrderRequest(
    #     symbol="JPM",
    #     qty=1,
    #     side=OrderSide.BUY,
    #     time_in_force=TimeInForce.GTC
    # )
    # try:
    #     trading_client.submit_order(market_order_data)
    #     print("Order placed successfully.")
    # except Exception as e:
    #     print(f"Failed to place order: {e}")
elif current_zscore > 2.5:
    # Sell signal
    print(f"Selling JPM at {current_price}, Z-Score: {current_zscore}")
    # market_order_data = MarketOrderRequest(
    #     symbol="JPM",
    #     qty=1,
    #     side=OrderSide.SELL,
    #     time_in_force=TimeInForce.GTC
    # )
    # trading_client.submit_order(market_order_data)
    # try:
    #     trading_client.submit_order(market_order_data)
    #     print("Order placed successfully.")
    # except Exception as e:
    #     print(f"Failed to place order: {e}")
else:
    print("No trade signal.")
    
