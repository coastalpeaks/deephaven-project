# Deephaven Real-Time Analytics Setup

A complete setup guide for **Deephaven Community Core** with Alpha Vantage stock data integration.

## 🚀 What This Repository Contains

### Setup Files
- `DEEPHAVEN_SETUP.md` - Complete installation and setup guide
- `start-deephaven.sh` - Quick startup script for Deephaven
- `docker_install_guide.md` - Docker installation instructions

### Alpha Vantage Integration
- `DEEPHAVEN_COPY_PASTE_GUIDE.md` - Step-by-step guide for 7-stock portfolio tracking
- `alpha_vantage_deephaven.py` - Complete Alpha Vantage integration code
- `deephaven_inmemory_examples.py` - In-memory data examples

## 📊 Features

### Real-Time Stock Portfolio Tracking
- **7-Stock Portfolio**: AAPL, MSFT, GOOGL, AMZN, NVDA, VOO, VUG
- **Live Updates**: Configurable intervals (hourly, 2-hour, daily)
- **Technical Analysis**: Moving averages, price changes, alerts
- **API Optimized**: Respects Alpha Vantage free tier limits

### Deephaven Capabilities
- **Real-time data streaming** - Tables update automatically
- **Interactive visualizations** - Click, filter, sort data
- **Time-series analysis** - Built for financial data
- **Live dashboards** - Create real-time monitoring

## 🔧 Quick Start

### 1. Get Alpha Vantage API Key
1. Visit https://www.alphavantage.co/support/#api-key
2. Sign up for a free account
3. Replace `YOUR_ALPHA_VANTAGE_API_KEY` in the code files

### 2. Install Deephaven
```bash
# Using Docker (Recommended)
docker run --rm --name deephaven -p 10000:10000 \
  -e "START_OPTS=-Dauthentication.psk=YOUR_SECURE_PASSWORD_HERE" \
  ghcr.io/deephaven/server:latest
```

### 3. Access Web IDE
Open: http://localhost:10000/?psk=YOUR_SECURE_PASSWORD_HERE

### 4. Run Alpha Vantage Integration
Copy code from `DEEPHAVEN_COPY_PASTE_GUIDE.md` into the Deephaven web IDE.

## 📈 What You'll Build

### Real-Time Portfolio Dashboard
- Live stock prices updating every 2 hours
- Portfolio performance analysis
- ETF vs individual stock comparison
- Price alerts and change notifications

### Interactive Data Tables
- **portfolio_table**: 7-stock real-time data
- **analysis_table**: Technical indicators and metrics
- **performance_table**: Advanced analytics with ETF detection
- **live_simulation**: Real-time price simulation

## 🎯 API Usage Optimization

**Free Tier Limits (Alpha Vantage):**
- 5 calls per minute
- 500 calls per day

**Optimized Schedule:**
- **7 stocks × 12 updates/day = 84 calls** (every 2 hours)
- **Leaves 416 calls for testing and manual queries**

## 💡 Key Features

### Real-Time Analytics
- **Streaming data** that updates automatically
- **Interactive filtering** and sorting
- **Live visualizations** and charts
- **Alert system** for price movements

### Financial Analysis
- **Moving averages** (5-day, 20-day)
- **Price change calculations**
- **Volume analysis** and alerts
- **Portfolio performance metrics**

## 🔒 Security Notes

- **API keys are not included** in this repository
- Replace placeholder values with your actual credentials
- Use environment variables for production deployments
- Keep your Alpha Vantage API key secure

## 📚 Documentation

- `DEEPHAVEN_COPY_PASTE_GUIDE.md` - Complete 22-step integration guide
- `DEEPHAVEN_SETUP.md` - System requirements and installation
- Visit https://deephaven.io/core/docs/ for official documentation

## 🚀 Next Steps

1. **Set up Deephaven** following the setup guide
2. **Get your API key** from Alpha Vantage
3. **Run the integration** using the copy-paste guide
4. **Explore advanced features** like real-time plotting
5. **Build custom dashboards** with your portfolio data

**Built for real-time financial data analysis with Deephaven Community Core!**

## ⚡ Technologies Used

- **Deephaven Community Core** - Real-time analytics engine
- **Alpha Vantage API** - Stock market data
- **Python** - Integration scripting  
- **Docker** - Containerized deployment
- **Interactive web IDE** - Data exploration and visualization