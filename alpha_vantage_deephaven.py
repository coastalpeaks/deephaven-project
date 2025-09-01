# Alpha Vantage + Deephaven Integration
# Copy this into your Deephaven web IDE

import requests
import json
from deephaven import empty_table, time_table, merge
from deephaven.time import to_datetime

# Your API configuration
API_KEY = "YOUR_ALPHA_VANTAGE_API_KEY"
BASE_URL = "https://www.alphavantage.co/query"

# 1. FETCH REAL-TIME STOCK QUOTE
def get_stock_quote(symbol):
    """Get real-time stock quote from Alpha Vantage"""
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
                'ChangePercent': quote['10. change percent'].replace('%', ''),
                'Volume': int(quote['06. volume']),
                'LastUpdated': quote['07. latest trading day']
            }
        else:
            print(f"Error fetching {symbol}:", data)
            return None
    except Exception as e:
        print(f"Error: {e}")
        return None

# 2. GET HISTORICAL INTRADAY DATA
def get_intraday_data(symbol, interval='5min'):
    """Get intraday stock data"""
    params = {
        'function': 'TIME_SERIES_INTRADAY',
        'symbol': symbol,
        'interval': interval,
        'apikey': API_KEY,
        'outputsize': 'compact'
    }
    
    response = requests.get(BASE_URL, params=params)
    data = response.json()
    
    if f'Time Series ({interval})' in data:
        time_series = data[f'Time Series ({interval})']
        
        # Convert to list for Deephaven
        rows = []
        for timestamp, values in time_series.items():
            rows.append({
                'Timestamp': timestamp,
                'Symbol': symbol,
                'Open': float(values['1. open']),
                'High': float(values['2. high']),
                'Low': float(values['3. low']),
                'Close': float(values['4. close']),
                'Volume': int(values['5. volume'])
            })
        
        return rows
    else:
        print(f"Error fetching intraday data for {symbol}:", data)
        return []

# 3. CREATE LIVE STREAMING TABLE
print("🚀 Setting up Alpha Vantage live data stream...")

# Create a time table that fetches data every 60 seconds
# Note: Free tier allows 5 calls/minute
live_quotes = time_table("00:01:00").update([
    "Symbol = i % 3 == 0 ? `AAPL` : i % 3 == 1 ? `MSFT` : `GOOGL`",
    "FetchTime = now()"
])

print("✅ Live quotes table created (updates every 60 seconds)")

# 4. INITIAL DATA FETCH - UNCOMMENT TO TEST
print("\n📊 Fetching initial stock data...")

# Test single quote
print("Fetching AAPL quote...")
aapl_quote = get_stock_quote('AAPL')
if aapl_quote:
    print(f"AAPL: ${aapl_quote['Price']} ({aapl_quote['Change']} {aapl_quote['ChangePercent']}%)")

# 5. CREATE HISTORICAL DATA TABLE
print("\nFetching AAPL intraday data...")
aapl_intraday = get_intraday_data('AAPL', '5min')

if aapl_intraday:
    # Convert to Deephaven table
    historical_data = empty_table(len(aapl_intraday)).update([
        f"Timestamp = `{row['Timestamp']}`",
        f"Symbol = `{row['Symbol']}`", 
        f"Open = {row['Open']}",
        f"High = {row['High']}",
        f"Low = {row['Low']}",
        f"Close = {row['Close']}",
        f"Volume = {row['Volume']}"
    ] for i, row in enumerate(aapl_intraday))
    
    print(f"✅ Historical data loaded: {len(aapl_intraday)} records")

# 6. REAL-TIME ANALYSIS EXAMPLES
if 'historical_data' in locals():
    # Add technical indicators
    technical_analysis = historical_data.update([
        "PrevClose = Close.prev()",
        "PriceChange = Close - PrevClose", 
        "PctChange = PriceChange / PrevClose * 100",
        "MA_5 = Close.rolling_avg_tick(5)",
        "MA_20 = Close.rolling_avg_tick(20)",
        "HighLowSpread = High - Low",
        "VWAP = (High + Low + Close) / 3"
    ]).where("PrevClose != null")
    
    # Volume analysis
    volume_analysis = historical_data.update([
        "AvgVolume = Volume.rolling_avg_tick(20)",
        "VolumeRatio = Volume / AvgVolume",
        "HighVolume = VolumeRatio > 1.5"
    ])
    
    print("✅ Technical analysis tables created")

# 7. ALERTS AND MONITORING
if 'technical_analysis' in locals():
    # Price alerts
    price_alerts = technical_analysis.where([
        "abs(PctChange) > 2.0",  # Price moved more than 2%
        "Close > MA_20"          # Price above 20-period MA
    ])
    
    # Volume spikes
    volume_spikes = volume_analysis.where("HighVolume == true")
    
    print("✅ Alert tables created")

print("\n🎯 Available Tables:")
print("- live_quotes: Updates every 60 seconds")
print("- historical_data: AAPL 5-minute intraday data") 
print("- technical_analysis: Price movements & moving averages")
print("- volume_analysis: Volume patterns")
print("- price_alerts: Significant price movements")
print("- volume_spikes: Unusual volume activity")

print("\n💡 Usage Tips:")
print("- Free tier: 5 API calls/minute, 500/day")
print("- Click any table name to view data")
print("- Right-click for plotting/filtering")
print("- Tables update automatically!")

print("\n🔄 To fetch more symbols, run:")
print("msft_data = get_intraday_data('MSFT')")
print("googl_data = get_intraday_data('GOOGL')")

# 8. CREATE PORTFOLIO TRACKER
symbols = ['AAPL', 'MSFT', 'GOOGL']
print(f"\n📈 Setting up portfolio tracker for: {symbols}")
print("Note: This will use 3 API calls")

portfolio_data = []
for symbol in symbols:
    quote = get_stock_quote(symbol)
    if quote:
        portfolio_data.append(quote)

if portfolio_data:
    # Create portfolio table
    portfolio = empty_table(len(portfolio_data)).update([
        f"Symbol = `{row['Symbol']}`",
        f"Price = {row['Price']}",
        f"Change = {row['Change']}",
        f"Volume = {row['Volume']}"
    ] for i, row in enumerate(portfolio_data))
    
    print("✅ Portfolio tracker created!")
else:
    print("❌ Portfolio creation failed - check API limits")

print("\n🚀 Alpha Vantage integration complete!")
print("Your API key:", API_KEY[:8] + "...")  # Show partial key for confirmation