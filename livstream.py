from decouple import config
from alpaca.data.live.stock import StockDataStream
from alpaca.trading.client import TradingClient
from alpaca.trading.requests import MarketOrderRequest, OrderSide, TimeInForce
import asyncio
import time

# Get the tokens for API access
api_key = config("ALPACA_KEY")
secret_key = config("ALPACA_SECRET")

# Initialize the WebSocket client for streaming
stream = StockDataStream(api_key, secret_key)

# Initialize the TradingClient for order management
trading_client = TradingClient(api_key, secret_key, paper=True)  # Use paper=True for paper trading

# Initialize data storage for prices
prices = []

# Define the window size for Z-score calculation
window = 15  # 15 data points

# Define Z-score thresholds for generating signals
z_score_buy_threshold = -2
z_score_sell_threshold = 2

# Function to calculate Z-score
def calculate_z_score(prices, window):
    if len(prices) < window:
        return None
    rolling_mean = sum(prices[-window:]) / window
    rolling_std = (sum([(p - rolling_mean)**2 for p in prices[-window:]]) / window)**0.5
    z_score = (prices[-1] - rolling_mean) / rolling_std
    return z_score

# Coroutine to handle incoming bar data
async def handle_bars(bar):
    try:
        global prices
        prices.append(bar.close)  # Append the latest closing price
        print('handle bars - prices len {len(prices)}')
        # Calculate Z-score
        z_score = calculate_z_score(prices, window)
        print(f'z_score = {z_score}')

        # Generate trading signals based on Z-score
        if z_score is not None:
            if z_score < z_score_buy_threshold:
                await place_order('JPM', 10, 'buy')
                print(f"Buy signal generated. Z-score: {z_score}")
            elif z_score > z_score_sell_threshold:
                await place_order('JPM', 10, 'sell')
                print(f"Sell signal generated. Z-score: {z_score}")
    except Exception as e:
        print(f"Error in handle_bars: {e}")

# Function to place an order using Alpaca TradingClient
async def place_order(symbol, qty, side):
    try:
        order_side = OrderSide.BUY if side == 'buy' else OrderSide.SELL
        order_request = MarketOrderRequest(
            symbol=symbol,
            qty=qty,
            side=order_side,
            time_in_force=TimeInForce.GTC  # Good 'Til Canceled
        )
        order = trading_client.submit_order(order_request)
        print(f"Order placed: {side} {qty} shares of {symbol}")
        return order
    except Exception as e:
        print(f"Failed to place order: {e}")

# Function to stop the WebSocket connection
async def stop_stream():
    try:
        print("Stopping WebSocket stream...")
        await stream.stop_ws()
    except Exception as e:
        print(f"Failed to stop stream: {e}")

# Function to run the WebSocket stream with error handling and reconnection logic
def run_stream():
    while True:
        try:
            # Subscribe to minute bars for 'JPM'
            stream.subscribe_bars(handle_bars, 'JPM')
            print('run')
            # Run the WebSocket stream
            stream.run()
        except Exception as e:
            print(f"WebSocket error: {e}")
            print("Reconnecting in 10 seconds...")
            time.sleep(10)  # Wait before reconnecting
        except KeyboardInterrupt:
            print("Received exit signal, stopping...")
            asyncio.run(stop_stream())
            break

if __name__ == '__main__':
    print('main')
    run_stream()
