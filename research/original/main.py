import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import mplfinance as mpf
import requests
from sklearn.linear_model import LinearRegression
from datetime import datetime

# -----------------------
# Your Alpha Vantage API Key
API_KEY = 'YOUR_API_KEY_HERE'  # Replace with your real API key from Alpha Vantage
# -----------------------

def fetch_stock_data(symbol):
    """Fetch stock data from Alpha Vantage"""
    url = f'https://www.alphavantage.co/query?function=TIME_SERIES_DAILY_ADJUSTED&symbol={symbol}&outputsize=full&apikey={API_KEY}&datatype=csv'
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = pd.read_csv(pd.compat.StringIO(response.text))
        data['timestamp'] = pd.to_datetime(data['timestamp'])
        data.set_index('timestamp', inplace=True)
        data.sort_index(inplace=True)
        return data
    except Exception as e:
        print("Error: Unable to fetch data. Please check the symbol or API key.")
        print(e)
        return None

def plot_candlestick(data):
    """Plot candlestick chart with black background"""
    mc = mpf.make_marketcolors(up='green', down='red', inherit=True)
    s = mpf.make_mpf_style(base_mpf_style='nightclouds', marketcolors=mc)
    
    # Plot with zoom enabled
    mpf.plot(data,
             type='candle',
             style=s,
             figsize=(15,10),
             title='Candlestick Chart',
             ylabel='Price ($)',
             volume=True,
             mav=(5,10,20),   # Moving Averages
             show_nontrading=False)

def predict_future_price(data, future_date):
    """Predict stock price for a future date using linear regression"""
    data = data.copy()
    data['Days'] = (data.index - data.index[0]).days
    X = data['Days'].values.reshape(-1, 1)
    y = data['adjusted_close'].values

    model = LinearRegression()
    model.fit(X, y)

    future_days = (future_date - data.index[0]).days
    predicted_price = model.predict(np.array([[future_days]]))
    
    return predicted_price[0]

def main():
    # Input stock symbol
    symbol = input("Enter Stock Symbol (Example: AAPL for Apple): ").upper()
    
    # Fetch data
    stock_data = fetch_stock_data(symbol)
    if stock_data is None:
        return
    
    print("\nData loaded successfully! Plotting candlestick chart...")

    # Plot candlestick
    plot_candlestick(stock_data)
    plt.show()

    # Input future prediction date
    date_input = input("\nEnter the date you want to predict the stock price for (YYYY-MM-DD): ")
    try:
        future_date = datetime.strptime(date_input, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Please enter date as YYYY-MM-DD")
        return

    predicted_price = predict_future_price(stock_data, future_date)
    print(f"\nPredicted stock price for {symbol} on {future_date.date()} is approximately: ${predicted_price:.2f}")

if __name__ == "__main__":
    main()

