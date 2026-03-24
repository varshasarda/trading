
from decouple import config
import pandas as pd
from datetime import datetime, date, timedelta
from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import StockBarsRequest
from alpaca.data.timeframe import TimeFrame, TimeFrameUnit
import numpy as np
from alpaca.trading.client import TradingClient
from alpaca.trading.enums import OrderSide, TimeInForce
import matplotlib.pyplot as plt
import ta 
from alpaca.trading.requests import LimitOrderRequest, StopLimitOrderRequest, MarketOrderRequest



# Get the tokens for API access
api_key = config("ALPACA_KEY")
secret_key = config("ALPACA_SECRET")

# instatiate the trading client
api = TradingClient(api_key, secret_key, raw_data=True )
trading_client = TradingClient(api_key, secret_key, paper=True)

# placing the market order
def place_market_order(symbol, qty, side):
    order_data = MarketOrderRequest(
        symbol=symbol,
        qty=qty,
        side=side,
        time_in_force=TimeInForce.GTC  
    )
    try:
        trading_client.submit_order(order_data)
        print(f"Market order to {side} {qty} shares of {symbol} placed successfully.")
    except Exception as e:
        print(f"Failed to place market order: {e}")

# Example: Place a market order to buy 1 share of JPM
place_market_order(symbol="JPM", qty=1, side=OrderSide.BUY)

#place a limit order
def place_limit_order(symbol, qty, limit_price, side):
    order_data = LimitOrderRequest(
        symbol=symbol,
        qty=qty,
        limit_price=limit_price,
        side=side,
        time_in_force=TimeInForce.GTC  
    )
    try:
        trading_client.submit_order(order_data)
        print(f"{side.capitalize()} limit order for {qty} shares of {symbol} at {limit_price} placed successfully.")
    except Exception as e:
        print(f"Failed to place {side} limit order: {e}")

# Example: Place a limit order to buy 1 share of JPM at $50.00
place_limit_order(symbol="JPM", qty=1, limit_price=50.00, side=OrderSide.BUY)

#place stop limit order 
def place_stop_limit_order(symbol, qty, stop_price, limit_price, side):
    order_data = StopLimitOrderRequest(
        symbol=symbol,
        qty=qty,
        stop_price=stop_price,
        limit_price=limit_price,
        side=side,
        time_in_force=TimeInForce.GTC  
    )
    try:
        trading_client.submit_order(order_data)
        print(f"{side.capitalize()} stop-limit order for {qty} shares of {symbol} with stop at {stop_price} and limit at {limit_price} placed successfully.")
    except Exception as e:
        print(f"Failed to place {side} stop-limit order: {e}")

# Example: Place a stop-limit order to sell 1 share of JPM with a stop price of $150.00 and limit price of $149.00
place_stop_limit_order(symbol="JPM", qty=1, stop_price=150.00, limit_price=149.00, side=OrderSide.SELL)


















