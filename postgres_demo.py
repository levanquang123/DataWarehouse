# postgres_demo.py
import pandas as pd
from sqlalchemy import create_engine
import time

print("🚀 DEMO DATA WAREHOUSE - QUERY NHANH")
print("="*50)

# Kết nối PostgreSQL
engine = create_engine("postgresql+psycopg2://postgres:123456@localhost:5432/nyc_taxi_dw")

# Query 1: Phân tích hành khách
start_time = time.time()
query1 = """
SELECT passenger_count, 
       COUNT(*) as trip_count,
       AVG(total_amount) as avg_total,
       AVG(trip_distance) as avg_distance
FROM trips 
GROUP BY passenger_count 
ORDER BY passenger_count;
"""
result1 = pd.read_sql(query1, engine)
query1_time = time.time() - start_time

print("📊 QUERY 1 - Phân bố hành khách:")
print(result1)
print(f"⏱️ Thời gian: {query1_time:.2f} giây\n")

# Query 2: Doanh thu theo ngày
start_time = time.time()
query2 = """
SELECT DATE(tpep_pickup_datetime) as pickup_date,
       COUNT(*) as daily_trips,
       SUM(total_amount) as daily_revenue
FROM trips 
GROUP BY DATE(tpep_pickup_datetime)
ORDER BY pickup_date
LIMIT 10;
"""
result2 = pd.read_sql(query2, engine)
query2_time = time.time() - start_time

print("📊 QUERY 2 - Doanh thu 10 ngày gần nhất:")
print(result2)
print(f"⏱️ Thời gian: {query2_time:.2f} giây")