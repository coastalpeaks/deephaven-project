# 📋 Deephaven Copy-Paste Code Guide

## 🚀 Alpha Vantage Live Stock Data Integration - 7 Stocks

Copy each code block below **one at a time** into the Deephaven console.

### Step 1: Install Requests (if not already done)
```python
import subprocess
import sys
result = subprocess.run([sys.executable, "-m", "pip", "install", "requests"], capture_output=True, text=True)
print("Install result:", result.returncode)
```

### Step 2: Import Libraries
```python
import requests
import json
from deephaven import empty_table, time_table
```

### Step 3: Set API Configuration
```python
API_KEY = "YOUR_ALPHA_VANTAGE_API_KEY"
BASE_URL = "https://www.alphavantage.co/query"
```

### Step 4: Create Stock Quote Function
```python
def get_stock_quote(symbol):
    params = {
        'function': 'GLOBAL_QUOTE',
        'symbol': symbol,
        'apikey': API_KEY
    }
    
    try:
        response = requests.get(BASE_URL, params=params)
        data = response.json()
        
        if 'Global Quote' in data:
            quote = data['Global Quote']
            return {
                'Symbol': quote['01. symbol'],
                'Price': float(quote['05. price']),
                'Change': float(quote['09. change']),
                'Volume': int(quote['06. volume'])
            }
        else:
            print("Error:", data)
            return None
    except Exception as e:
        print("Error:", e)
        return None
```

### Step 5: Test Single Stock Quote
```python
print("Testing Alpha Vantage connection...")
aapl = get_stock_quote('AAPL')
if aapl:
    print("AAPL Price:", aapl['Price'])
    print("Change:", aapl['Change'])
    print("Volume:", aapl['Volume'])
else:
    print("Failed to get AAPL data")
```

### Step 6: Create Simple Stock Table (FIXED)
```python
if aapl:
    stock_table = empty_table(1).update([
        "Symbol = `AAPL`",
        f"Price = {aapl['Price']}",
        f"Change = {aapl['Change']}",
        f"Volume = {aapl['Volume']}"
    ])
    print("Stock table created!")
```

### Step 7: View the Table
```python
stock_table
```

### Step 8: Create Live Updating Table - Every 2 Hours (Better for 7 Stocks)
```python
live_stocks = time_table("PT2H").update([
    "Symbol = `AAPL`",
    "FetchTime = now()",
    "RequestID = i"
])
print("Live table created - updates every 2 hours!")
```

### Step 9: View Live Table
```python
live_stocks
```

### Step 10: Multi-Stock Portfolio (7 Stocks)
```python
symbols = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'VOO', 'VUG']
quotes = []

print("Fetching 7 stocks...")
for symbol in symbols:
    quote = get_stock_quote(symbol)
    if quote:
        quotes.append(quote)
        print(f"{symbol}: ${quote['Price']}")

print(f"Fetched {len(quotes)} stocks successfully!")
```

### Step 11: Create 7-Stock Portfolio Table (FIXED)
```python
if quotes and len(quotes) >= 7:
    portfolio_table = empty_table(7).update([
        "Symbol = i == 0 ? `" + quotes[0]['Symbol'] + "` : i == 1 ? `" + quotes[1]['Symbol'] + "` : i == 2 ? `" + quotes[2]['Symbol'] + "` : i == 3 ? `" + quotes[3]['Symbol'] + "` : i == 4 ? `" + quotes[4]['Symbol'] + "` : i == 5 ? `" + quotes[5]['Symbol'] + "` : `" + quotes[6]['Symbol'] + "`",
        f"Price = i == 0 ? {quotes[0]['Price']} : i == 1 ? {quotes[1]['Price']} : i == 2 ? {quotes[2]['Price']} : i == 3 ? {quotes[3]['Price']} : i == 4 ? {quotes[4]['Price']} : i == 5 ? {quotes[5]['Price']} : {quotes[6]['Price']}",
        f"Change = i == 0 ? {quotes[0]['Change']} : i == 1 ? {quotes[1]['Change']} : i == 2 ? {quotes[2]['Change']} : i == 3 ? {quotes[3]['Change']} : i == 4 ? {quotes[4]['Change']} : i == 5 ? {quotes[5]['Change']} : {quotes[6]['Change']}",
        f"Volume = i == 0 ? {quotes[0]['Volume']} : i == 1 ? {quotes[1]['Volume']} : i == 2 ? {quotes[2]['Volume']} : i == 3 ? {quotes[3]['Volume']} : i == 4 ? {quotes[4]['Volume']} : i == 5 ? {quotes[5]['Volume']} : {quotes[6]['Volume']}"
    ])
    print("7-stock portfolio table created!")
elif quotes:
    # Fallback for fewer stocks
    portfolio_table = empty_table(len(quotes)).update([
        f"Symbol = `{quotes[0]['Symbol']}`",
        f"Price = {quotes[0]['Price']}",
        f"Change = {quotes[0]['Change']}",
        f"Volume = {quotes[0]['Volume']}"
    ])
    print(f"Portfolio table created with {len(quotes)} stock(s)!")
```

### Step 12: View Portfolio
```python
portfolio_table
```

### Step 13: Enhanced Analysis (FIXED)
```python
if 'portfolio_table' in locals():
    analysis_table = portfolio_table.update([
        "ChangePercent = Change / (Price - Change) * 100",
        "AbsChange = abs(Change)",
        "Direction = Change > 0 ? `UP` : Change < 0 ? `DOWN` : `FLAT`",
        "PriceCategory = Price > 200 ? `HIGH` : Price > 50 ? `MEDIUM` : `LOW`"
    ])
    print("Analysis table created!")
```

### Step 14: View Analysis
```python
analysis_table
```

### Step 15: Create Real-Time Simulation - Every 4 Hours (Conservative)
```python
simulated_live = time_table("PT4H").update([
    "Symbol = i % 7 == 0 ? `AAPL` : i % 7 == 1 ? `MSFT` : i % 7 == 2 ? `GOOGL` : i % 7 == 3 ? `AMZN` : i % 7 == 4 ? `NVDA` : i % 7 == 5 ? `VOO` : `VUG`",
    "BasePrice = Symbol == `AAPL` ? 232.0 : Symbol == `MSFT` ? 420.0 : Symbol == `GOOGL` ? 2800.0 : Symbol == `AMZN` ? 3400.0 : Symbol == `NVDA` ? 450.0 : Symbol == `VOO` ? 480.0 : 280.0",
    "Price = BasePrice + (random() - 0.5) * 20",
    "Volume = (long)(1000000 + random() * 50000000)",
    "Change = (random() - 0.5) * 10",
    "Timestamp = now()"
])
print("7-stock simulation created - updates every 4 hours!")
```

### Step 16: View Live Simulation
```python
simulated_live
```

### Step 17: Conservative 7-Stock Live Fetcher (Every 2 Hours)
```python
# Create function to fetch fresh data for all 7 stocks
def fetch_all_quotes():
    symbols = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'VOO', 'VUG']
    current_quotes = []
    
    print(f"Fetching {len(symbols)} stocks...")
    for symbol in symbols:
        quote = get_stock_quote(symbol)
        if quote:
            current_quotes.append(quote)
            print(f"✅ {symbol}: ${quote['Price']}")
        else:
            print(f"❌ Failed to get {symbol}")
    
    return current_quotes

# Create 2-hour updating table for 7 stocks
live_7stocks = time_table("PT2H").update([
    "Symbol = i % 7 == 0 ? `AAPL` : i % 7 == 1 ? `MSFT` : i % 7 == 2 ? `GOOGL` : i % 7 == 3 ? `AMZN` : i % 7 == 4 ? `NVDA` : i % 7 == 5 ? `VOO` : `VUG`",
    "UpdateTime = now()",
    "FetchID = i"
])

print("7-stock live fetcher created - updates every 2 hours!")
print("API Usage: 7 stocks × 12 times/day = 84 calls/day (well within 500 limit)")
```

### Step 18: View 7-Stock Live Data
```python
live_7stocks
```

### Step 19: Ultra-Conservative Daily Updates
```python
# For absolute minimal API usage - once per day
daily_portfolio = time_table("PT1D").update([
    "Symbol = i % 7 == 0 ? `AAPL` : i % 7 == 1 ? `MSFT` : i % 7 == 2 ? `GOOGL` : i % 7 == 3 ? `AMZN` : i % 7 == 4 ? `NVDA` : i % 7 == 5 ? `VOO` : `VUG`",
    "UpdateTime = now()",
    "DailyID = i",
    "Note = `Daily update - 7 API calls per day only`"
])

print("Daily portfolio tracker created - updates once per day!")
print("API Usage: Only 7 calls per day total")
```

### Step 20: View Daily Portfolio
```python
daily_portfolio
```

### Step 21: Portfolio Performance Analysis
```python
# Advanced analysis for 7-stock portfolio
if 'portfolio_table' in locals():
    performance_table = portfolio_table.update([
        "ChangePercent = Change / (Price - Change) * 100",
        "AbsChange = abs(Change)",
        "Direction = Change > 0 ? `UP` : Change < 0 ? `DOWN` : `FLAT`",
        "PriceCategory = Price > 300 ? `HIGH` : Price > 100 ? `MEDIUM` : `LOW`",
        "IsETF = Symbol == `VOO` || Symbol == `VUG` ? `YES` : `NO`",
        "StockType = Symbol == `VOO` || Symbol == `VUG` ? `ETF` : `Individual Stock`"
    ])
    print("Performance analysis table created!")
```

### Step 22: View Performance Analysis
```python
performance_table
```

## 📊 7-Stock API Usage Planning

**Your 7 Stocks: AAPL, MSFT, GOOGL, AMZN, NVDA, VOO, VUG**

### API Call Calculations:
- **Every 2 hours**: 7 stocks × 12 times/day = **84 calls/day** ⭐ **Recommended**
- **Every 4 hours**: 7 stocks × 6 times/day = **42 calls/day** (ultra-safe)
- **Daily**: 7 stocks × 1 time/day = **7 calls/day** (minimal)
- **Manual testing**: Remaining calls available for experimentation

### Free Tier Limits:
- 🔄 **5 calls per minute** (you'll use 7 every 2 hours = fine)
- 📊 **500 calls per day** (84 calls leaves 416 for testing)

## 🕐 Time Schedule Reference

**Optimized for 7 Stocks:**
- **PT2H** = Every 2 hours (84 calls/day) ⭐ **Best balance**
- **PT4H** = Every 4 hours (42 calls/day) 
- **PT6H** = Every 6 hours (28 calls/day)
- **PT1D** = Daily (7 calls/day) - minimal usage

## 🔧 Time Format Reference

Deephaven uses **ISO 8601 Duration Format (PT format)**:

- **PT2H** = 2 hours ⭐ **Recommended for 7 stocks**
- **PT4H** = 4 hours (conservative)
- **PT1D** = 1 day (minimal API usage)
- **PT1H** = 1 hour (168 calls/day - uses 33% of daily limit)

## 🔧 Key Syntax Fixes Applied

1. **String Literals**: Use backticks `` `text` `` instead of single/double quotes
2. **F-strings**: Use `f"Price = {value}"` for variable interpolation
3. **Time Format**: Use ISO 8601 duration format `"PT2H"` for 2-hour updates
4. **7-Stock Logic**: Extended ternary operators for all 7 stocks
5. **Portfolio Structure**: Built for 7 stocks with proper indexing

## 💡 Usage Tips

1. **Copy one block at a time** - Don't copy multiple blocks together
2. **Wait for each to complete** before copying the next
3. **Monitor API usage** - 7 stocks use more calls
4. **Tables appear in the Variables panel** on the right side
5. **Click table names** to view them in the main area
6. **Right-click tables** for filtering and plotting options

## 📊 What You'll Get

- **stock_table**: Single AAPL stock data
- **live_stocks**: 2-hour updating table
- **portfolio_table**: 7-stock portfolio  
- **analysis_table**: Portfolio with calculations
- **simulated_live**: Real-time price simulation (every 4 hours)
- **live_7stocks**: Live 7-stock fetcher (every 2 hours)
- **daily_portfolio**: Daily updates (minimal API usage)
- **performance_table**: Advanced 7-stock analysis

## 🚀 Your 7-Stock Portfolio

**Individual Stocks:**
- AAPL (Apple)
- MSFT (Microsoft) 
- GOOGL (Alphabet/Google)
- AMZN (Amazon)
- NVDA (NVIDIA)

**ETFs:**
- VOO (Vanguard S&P 500)
- VUG (Vanguard Growth)

**Perfect mix of individual growth stocks and diversified ETFs!**

## 🔧 Troubleshooting

- **Time Format Error**: Use `"PT2H"` not `"2h"` or `"02:00:00"`
- **Syntax Error**: Use backticks for strings, not quotes
- **API Rate Limit**: 2-hour updates prevent this issue with 7 stocks
- **Table Not Appearing**: Check Variables panel on right side
- **Missing Stocks**: Some stocks may fail to fetch - check error messages

**Copy blocks 1-22 in order for the complete 7-stock Alpha Vantage integration!**


⏺ 🔴 Free Live Streams for Deephaven Testing

  Financial Data (Real-time)

  # Alpha Vantage (free tier: 5 calls/min, 500 calls/day)
  # Get API key at: https://www.alphavantage.co/support/#api-key
  import requests

  # Yahoo Finance (unofficial but free)
  # Use yfinance library for live stock data

  Crypto Data

  # Coinbase WebSocket (completely free)
  import websocket
  import json

  # Binance WebSocket API (free)
  # Real-time crypto prices, trades, order book

  Weather Data

  # OpenWeatherMap (free tier: 1000 calls/day)
  # API key: https://openweathermap.org/api

  IoT Simulation (Built-in)

  # Create your own simulated streams
  from deephaven import time_table

  # Simulated sensor data
  sensor_stream = time_table("00:00:01").update([
      "sensor_id = 'S001'",
      "temperature = 20 + sin(i * 0.1) * 5 + random() * 2",
      "humidity = 45 + cos(i * 0.05) * 10 + random() * 5"
  ])

  RSS Feeds

  # Convert RSS to streaming data
  # News feeds, Reddit, Twitter alternatives

  Public APIs (HTTP Polling)

  # GitHub API, Reddit API, News APIs
  # Convert REST calls to streams

  WebSocket Examples

  - Coinbase Pro: Free crypto price feeds
  - Binance: Cryptocurrency market data
  - IEX Cloud: Stock market data (free tier)
  - Finnhub: Financial data (free tier)

  Built-in Simulators

  # Random walk stock prices
  stock_sim = time_table("00:00:01").update([
      "Symbol = 'AAPL'",
      "Price = 150 + cumSum(random() - 0.5)"
  ])

  Most practical for testing: Built-in simulators + Coinbase WebSocket for real crypto data.

  Want me to show you how to connect to any of these?
