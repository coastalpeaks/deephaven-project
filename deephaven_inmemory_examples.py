# Deephaven In-Memory Data Examples
# These work without file mounting - copy/paste into web IDE

from deephaven import empty_table, time_table
from deephaven.time import to_datetime
import deephaven.dtypes as dht

# 1. CREATE STOCK DATA IN MEMORY
print("Creating stock data...")
stock_data = empty_table(100).update([
    "Date = `2024-01-` + String.format(`%02d`, (i % 30) + 1)",
    "Symbol = i % 3 == 0 ? `AAPL` : i % 3 == 1 ? `GOOGL` : `MSFT`", 
    "Open = 100 + random() * 200",
    "High = Open + random() * 20",
    "Low = Open - random() * 15", 
    "Close = Low + random() * (High - Low)",
    "Volume = (long)(10000000 + random() * 50000000)"
])

print("✅ Stock data created with", stock_data.size, "rows")

# 2. CREATE SALES DATA IN MEMORY  
print("\nCreating sales data...")
sales_data = empty_table(50).update([
    "Timestamp = `2024-01-01T` + String.format(`%02d`, (i % 24)) + `:00:00`",
    "Product = i % 5 == 0 ? `iPhone` : i % 5 == 1 ? `MacBook` : i % 5 == 2 ? `iPad` : i % 5 == 3 ? `AirPods` : `Apple Watch`",
    "Price = i % 5 == 0 ? 999 : i % 5 == 1 ? 2399 : i % 5 == 2 ? 799 : i % 5 == 3 ? 249 : 399",
    "Quantity = (int)(1 + random() * 5)",
    "Region = i % 4 == 0 ? `North` : i % 4 == 1 ? `South` : i % 4 == 2 ? `East` : `West`"
])

print("✅ Sales data created with", sales_data.size, "rows")

# 3. CREATE REAL-TIME SENSOR DATA
print("\nCreating real-time sensor data...")
sensor_data = time_table("00:00:05").update([
    "sensor_id = `S00` + ((i % 3) + 1)",
    "temperature = 20.0 + random() * 10.0", 
    "humidity = 40.0 + random() * 20.0",
    "pressure = 1010.0 + random() * 10.0"
])

print("✅ Real-time sensor data created (updates every 5 seconds)")

# 4. ANALYSIS EXAMPLES

# Calculate stock statistics
print("\n📊 Analysis Examples:")
stock_stats = stock_data.agg_by([
    agg.avg("AvgClose=Close"),
    agg.max_("MaxHigh=High"), 
    agg.min_("MinLow=Low"),
    agg.sum_("TotalVolume=Volume")
], by=["Symbol"])

print("✅ Stock statistics by symbol calculated")

# Sales by region
sales_summary = sales_data.update("Revenue = Price * Quantity").agg_by([
    agg.sum_("TotalRevenue=Revenue"),
    agg.count_("OrderCount"),
    agg.avg("AvgOrderValue=Revenue")
], by=["Region"])

print("✅ Sales summary by region calculated")

# Moving averages for stock prices
stock_ma = stock_data.update([
    "MA_5 = Close.rolling_avg_tick(5)",
    "MA_10 = Close.rolling_avg_tick(10)"
])

print("✅ Moving averages calculated")

# 5. FILTERING AND SORTING
high_volume_stocks = stock_data.where("Volume > 30000000").sort("Volume", order=SortDirection.DESCENDING)
expensive_sales = sales_data.where("Price > 500").sort("Price", order=SortDirection.DESCENDING)

print("✅ Filtered datasets created")

print("\n🎉 All data created successfully!")
print("\nAvailable tables:")
print("- stock_data: Stock prices with OHLCV data")  
print("- sales_data: Product sales transactions")
print("- sensor_data: Real-time IoT sensor readings") 
print("- stock_stats: Aggregated statistics by symbol")
print("- sales_summary: Sales summary by region")
print("- stock_ma: Stock data with moving averages")
print("- high_volume_stocks: Filtered high-volume trades")
print("- expensive_sales: Filtered high-value sales")

print("\n💡 Try: Click on any table name to view the data!")
print("💡 Try: Right-click tables for sorting, filtering, plotting options")
print("💡 Try: sensor_data updates in real-time - watch it change!")