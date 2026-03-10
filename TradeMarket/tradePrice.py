import yfinance as yf
import pandas as pd
import time
import datetime
import os 
import threading

def get_stock_price(ticker, start_date=None, end_date=None):
    """Retrieves historical stock price data."""
    if end_date is None:
        end_date = datetime.date.today().strftime("%Y-%m-%d")
    if start_date is None:
        start_date = (datetime.date.today() - datetime.timedelta(days=365)).strftime("%Y-%m-%d") # Default to 1 year

    try:
        data = yf.download(ticker, start=start_date, end=end_date)
        if data.empty:
            print(f"No data found for ticker '{ticker}'. Check the ticker symbol.")
            return None
        return data
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

def calculate_daily_price_difference(df, price_column='Close'):
    """Calculates the daily price difference (change) for a given DataFrame."""
    if df is None or df.empty:
        print("No stock data provided or data is empty.")
        return None

    df['Daily_Change'] = df[price_column].diff()
    return df

def calculate_percentage_change(df, price_column='Close'):
    """Calculates the daily percentage price change."""
    if df is None or df.empty:
        print("No stock data provided or data is empty.")
        return None
    df['Percent_Change'] = df[price_column].pct_change() * 100
    return df


def get_current_price(ticker):
    """Retrieves the current price of a stock."""
    try:
        ticker_data = yf.Ticker(ticker)
        current_price = ticker_data.info.get('currentPrice')  # Use .get() to avoid KeyError
        if current_price is None:
            print(f"Could not retrieve current price for {ticker}.  Check ticker symbol or network.")
            return None
        return current_price
    except Exception as e:
        print(f"Error getting price for {ticker}: {e}")
        return None

def display_stock_info(ticker):
    """Displays basic info about the company (name, sector, etc.)"""
    try:
        ticker_info = yf.Ticker(ticker)
        info = ticker_info.info
        print(f"\n--- {ticker} Information ---")
        if "longName" in info:
            print(f"Name: {info['longName']}")
        if "sector" in info:
            print(f"Sector: {info['sector']}")
        if "industry" in info:
            print(f"Industry: {info['industry']}")
        # Add more info as needed (e.g., market cap, website, etc.)
    except Exception as e:
        print(f"Error retrieving info for {ticker}: {e}")

def clear_console():
    """Clears the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')  # Cross-platform clear

'''def monitor_price(ticker, interval=60):
    """Monitors the stock price at the specified interval in a separate thread."""

    stop_monitoring = threading.Event()  # Create an event to signal stopping

    def price_loop():  # Function to run in a separate thread
        try:
            display_stock_info(ticker)  # Display initial stock info *inside* the thread
            while not stop_monitoring.is_set():  # Check event to stop loop
                current_price = get_current_price(ticker)
                if current_price is not None:
                    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    clear_console()
                    print(f"--- {ticker} Price Monitor ---")
                    print(f"Time: {timestamp}")
                    print(f"Current Price: {current_price}")
                    display_stock_info(ticker)
                time.sleep(interval)
        except Exception as e:  # Handle any other exceptions within the thread
            print(f"A monitoring error occurred: {e}")

    thread = threading.Thread(target=price_loop)
    thread.daemon = True # Allow main thread to exit even if this is running (important)
    thread.start()  # Start the monitoring thread

    try:
        input("Press Enter to stop monitoring...\n")  # Wait for Enter key
        stop_monitoring.set()  # Signal the thread to stop
        # thread.join()  # Not usually needed with daemon=True
        print("\nPrice monitoring stopped.")
    except Exception as e:
        print(f"An error occurred: {e}") '''

def monitor_price(ticker, interval=60):
    """Monitors the stock price and calculates price differences in a separate thread."""

    stop_monitoring = threading.Event()

    def price_loop():
        try:
            display_stock_info(ticker)
            while not stop_monitoring.is_set():
                current_price = get_current_price(ticker)
                if current_price is not None:
                    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    clear_console()
                    print(f"--- {ticker} Price Monitor ---")
                    print(f"Time: {timestamp}")
                    print(f"Current Price: {current_price}")
                    display_stock_info(ticker)

                    # Get historical data for calculations (within the thread)
                    end_date = datetime.date.today().strftime("%Y-%m-%d")  # Today's date
                    start_date = (datetime.date.today() - datetime.timedelta(days=2)).strftime("%Y-%m-%d") # 30 days ago
                    historical_data = get_stock_price(ticker, start_date, end_date)

                    if historical_data is not None:
                        historical_data = calculate_daily_price_difference(historical_data)
                        historical_data = calculate_percentage_change(historical_data)

                        # Print latest daily change and percent change
                        latest_change = historical_data['Daily_Change'].iloc[-1]
                        latest_percent_change = historical_data['Percent_Change'].iloc[-1]
                        print(f"Daily Change: {latest_change:.2f}")
                        print(f"Percent Change: {latest_percent_change:.2f}%")

                time.sleep(interval)
        except Exception as e:
            print(f"A monitoring error occurred: {e}")

    thread = threading.Thread(target=price_loop)
    thread.daemon = True
    thread.start()

    try:
        input("Press Enter to stop monitoring...\n")
        stop_monitoring.set()
        print("\nPrice monitoring stopped.")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":

    while True:
        ticker_symbol = input("Enter the stock ticker symbol (e.g., AAPL, MSFT) or type 'exit': ").upper()
        if ticker_symbol == 'EXIT':
            break

        try:
            interval_seconds = int(input("Enter monitoring interval in seconds (e.g., 60 for 1 minute): "))
            if interval_seconds <= 0:
                raise ValueError("Interval must be greater than 0.")
            monitor_price(ticker_symbol, interval_seconds)
        except ValueError as ve:
            print(f"Invalid input: {ve}")
        except Exception as e:
            print(f"An error occurred: {e}")

        another_stock = input("Do you want to monitor another stock? (yes/no): ").lower()
        if another_stock != 'yes':
            break

    print("Exiting...") 
   
'''ticker_symbol = input("Enter the stock ticker symbol (e.g., AAPL, MSFT): ").upper()
interval_seconds = int(input("Enter monitoring interval in seconds (e.g., 60 for 1 minute): "))  # Get interval from user
monitor_price(ticker_symbol, interval_seconds)'''
