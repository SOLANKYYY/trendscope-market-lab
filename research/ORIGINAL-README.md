# Stock Tracker & Price Predictor 📈

A Python application that fetches real-time financial data, visualizes market trends with professional candlestick charts, and applies Machine Learning to forecast future prices.

---

## ✨ Features
* **Live API Integration:** Fetches historical stock data via Alpha Vantage.
* **Professional Charts:** Generates "Nightclouds" style candlestick visualizations using `mplfinance`.
* **Technical Indicators:** Automatically calculates and plots 5, 10, and 20-day Moving Averages (MA).
* **Trend Prediction:** Uses a Linear Regression model to estimate future prices based on historical time-series trends.

## 🛠️ Tech Stack
| Category | Tools |
| :--- | :--- |
| **Language** | Python 3.x |
| **Data Analysis** | Pandas, NumPy |
| **Machine Learning** | Scikit-learn (Linear Regression) |
| **Visualization** | Matplotlib, Mplfinance |
| **API** | Alpha Vantage |

## 🚀 Getting Started

### 1. Prerequisites
Make sure you have Python installed. You will also need a free API Key from [Alpha Vantage](https://www.alphavantage.co/support/#api-key).

### 2. Installation
Clone this repository and install the required libraries:

```bash
git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
cd YOUR_REPO_NAME
pip install pandas numpy matplotlib mplfinance requests scikit-learn

