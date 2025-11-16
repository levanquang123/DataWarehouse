# lakehouse_demo.py
import pandas as pd
import duckdb
import time

print("🚀 DEMO DATA LAKEHOUSE - QUERY NHANH")
print("="*50)

# Đọc file và query luôn
file_path = r"D:\Năm 3\kho dữ liệu\Bài tập lớn\data\raw\yellow_tripdata_2024-01.parquet"

# Query 1
start_time = time.time()
conn = duckdb.connect()

# Đọc trực tiếp từ Parquet và query
query1 = """
SELECT passenger_count, 
       COUNT(*) as trip_count,
       AVG(total_amount) as avg_total,
       AVG(trip_distance) as avg_distance
FROM read_parquet(?)
WHERE trip_distance > 0 AND total_amount > 0
GROUP BY passenger_count 
ORDER BY passenger_count;
"""
result1 = conn.execute(query1, [file_path]).fetchdf()
query1_time = time.time() - start_time

print("📊 QUERY 1 - Phân bố hành khách:")
print(result1)
print(f"⏱️ Thời gian: {query1_time:.2f} giây\n")

# Query 2
start_time = time.time()
query2 = """
SELECT DATE(tpep_pickup_datetime) as pickup_date,
       COUNT(*) as daily_trips,
       SUM(total_amount) as daily_revenue
FROM read_parquet(?)
WHERE trip_distance > 0 AND total_amount > 0
GROUP BY DATE(tpep_pickup_datetime)
ORDER BY pickup_date
LIMIT 10;
"""
result2 = conn.execute(query2, [file_path]).fetchdf()
query2_time = time.time() - start_time

print("📊 QUERY 2 - Doanh thu 10 ngày gần nhất:")
print(result2)
print(f"⏱️ Thời gian: {query2_time:.2f} giây")

conn.close()