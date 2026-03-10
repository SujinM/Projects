import yfinance as yf
import pandas as pd
import datetime

def get_stock_price(ticker, start_date=None, end_date=None):
    """Retrieves historical stock price data."""
    if end_date is None:
        end_date = datetime.date.today().strftime("%Y-%m-%d")
    if start_date is None:
        start_date = (datetime.date.today() - datetime.timedelta(days=365)).strftime("%Y-%m-%d")  # Default to 1 year

    try:
        data = yf.download(ticker, start=start_date, end=end_date, progress=False)
        if data.empty:
            print(f"No data found for ticker '{ticker}'. Check the ticker symbol.")
            return None
        return data
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

def calculate_average_price_for_days(df, num_days):
    """Calculates the average price over a specified number of days."""
    if df is None or df.empty:
        print("No stock data provided or data is empty.")
        return None

    if num_days <= 0 or num_days > len(df):  # Validate num_days
        print("Invalid number of days. It must be a positive integer within the range of available data.")
        return None

    average_price = df['Close'].iloc[-num_days:].mean()
    return average_price

def get_price_30_days_ago(df):
    """Gets the closing price 30 days ago (or as close as possible)."""
    if df is None or df.empty:
        return None

    thirty_days_ago = datetime.date.today() - datetime.timedelta(days=30)
    thirty_days_ago_str = thirty_days_ago.strftime("%Y-%m-%d")

    # Method 1:  Find the closest date (more robust)
    closest_date = min(df.index, key=lambda d: abs(d - pd.to_datetime(thirty_days_ago_str)))
    price_30_days_ago = df['Close'].loc[closest_date]

    # Method 2 (Less Robust): Try direct lookup (might fail if exact date isn't in data)
    # try:
    #     price_30_days_ago = df['Close'].loc[thirty_days_ago_str]
    # except KeyError:
    #     print("Price for exactly 30 days ago not found. Returning closest available price.")
    #     # Find the closest date (same as in Method 1)
    #     closest_date = min(df.index, key=lambda d: abs(d - pd.to_datetime(thirty_days_ago_str)))
    #     price_30_days_ago = df['Close'].loc[closest_date]

    return price_30_days_ago


# --- Example Usage ---
if __name__ == "__main__":
    ticker_symbol = input("Enter the stock ticker symbol (e.g., AAPL, MSFT): ").upper()

    stock_data = get_stock_price(ticker_symbol)  # No start/end dates specified

    if stock_data is not None:
        try:
            price_30_days_ago = get_price_30_days_ago(stock_data)

            if price_30_days_ago is not None:
                if isinstance(price_30_days_ago, pd.Series):  # Check if it's a Series
                    price_30_days_ago = price_30_days_ago.iloc[0]  # Get the first value
                print(f"The price approximately 30 days ago was: {price_30_days_ago:.2f}")


                

            else:
                print("Could not retrieve price for 30 days ago.")

        except ValueError:
            print("Invalid input. Please enter a valid integer for the number of days.")