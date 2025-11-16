    # lakehouse_full_demo.py
import pandas as pd
import duckdb
import time
import os

def run_lakehouse_full_demo():
    print("🔹 [DATA LAKEHOUSE] Đo toàn bộ quá trình: Đọc file + Transform + Query")
    print("📊 Mô phỏng kiến trúc Lakehouse thực tế")
    
    # TỔNG THỜI GIAN BẮT ĐẦU
    total_start = time.time()
    
    # 1. EXTRACT - Đọc từ Data Lake (file Parquet)
    print("\n🔹 1. EXTRACT - Đọc từ Data Lake (Parquet)...")
    extract_start = time.time()
    
    file_path = r"D:\Năm 3\kho dữ liệu\Bài tập lớn\data\raw\yellow_tripdata_2024-01.parquet"
    df = pd.read_parquet(file_path)
    extract_time = time.time() - extract_start
    
    print(f"   📊 Số dòng ban đầu: {len(df):,}")
    print(f"   ⏱️ Thời gian đọc file: {extract_time:.2f} giây")
    
    # 2. TRANSFORM - Làm sạch dữ liệu
    print("\n🔹 2. TRANSFORM - Làm sạch dữ liệu...")
    transform_start = time.time()
    
    # Chọn columns cần thiết
    columns = [
        "tpep_pickup_datetime", "tpep_dropoff_datetime",
        "passenger_count", "trip_distance", 
        "fare_amount", "tip_amount", "total_amount"
    ]
    df_cleaned = df[columns].copy()
    
    # Lọc dữ liệu
    df_cleaned = df_cleaned.dropna()
    df_cleaned = df_cleaned[df_cleaned["trip_distance"] > 0]
    df_cleaned = df_cleaned[df_cleaned["total_amount"] > 0]
    
    transform_time = time.time() - transform_start
    print(f"   📊 Sau khi làm sạch: {len(df_cleaned):,} dòng")
    print(f"   ⏱️ Thời gian transform: {transform_time:.2f} giây")
    
    # 3. LOAD - Vào DuckDB (In-memory Analytics)
    print("\n🔹 3. LOAD - Vào DuckDB để analytics...")
    load_start = time.time()
    
    conn = duckdb.connect()
    conn.register('trips_lakehouse', df_cleaned)
    load_time = time.time() - load_start
    
    print(f"   ⏱️ Thời gian load: {load_time:.2f} giây")
    
    # 4. ANALYTICS - Chạy query so sánh
    print("\n🔹 4. ANALYTICS - Chạy query phân tích...")
    
    # Query 1: Phân tích passenger_count
    query1_start = time.time()
    result1 = conn.execute("""
        SELECT passenger_count, 
               COUNT(*) as trip_count,
               AVG(total_amount) as avg_total,
               AVG(trip_distance) as avg_distance
        FROM trips_lakehouse 
        GROUP BY passenger_count 
        ORDER BY passenger_count;
    """).fetchdf()
    query1_time = time.time() - query1_start
    
    print("   📊 Query 1 - Phân bố hành khách:")
    print(result1.head(10))
    
    # Query 2: Doanh thu theo ngày
    query2_start = time.time()
    result2 = conn.execute("""
        SELECT DATE(tpep_pickup_datetime) as pickup_date,
               COUNT(*) as daily_trips,
               SUM(total_amount) as daily_revenue
        FROM trips_lakehouse 
        GROUP BY DATE(tpep_pickup_datetime)
        ORDER BY pickup_date;
    """).fetchdf()
    query2_time = time.time() - query2_start
    
    print(f"   📊 Query 2 - Doanh thu theo ngày: {len(result2)} ngày")
    
    # TỔNG KẾT
    total_time = time.time() - total_start
    etl_time = extract_time + transform_time + load_time
    total_query_time = query1_time + query2_time
    
    print(f"\n✅ [LAKEHOUSE] HOÀN THÀNH!")
    print(f"⏱️ Thời gian ETL (Đọc + Transform + Load): {etl_time:.2f} giây")
    print(f"⏱️ Thời gian Query: {total_query_time:.2f} giây") 
    print(f"⏱️ Tổng thời gian: {total_time:.2f} giây")
    
    # Lưu kết quả để so sánh
    result1.to_csv("lakehouse_full_results.csv", index=False)
    
    conn.close()
    
    return {
        'extract_time': extract_time,
        'transform_time': transform_time, 
        'load_time': load_time,
        'etl_time': etl_time,
        'query1_time': query1_time,
        'query2_time': query2_time,
        'total_query_time': total_query_time,
        'total_time': total_time,
        'row_count': len(df_cleaned)
    }

if __name__ == "__main__":
    lakehouse_results = run_lakehouse_full_demo()
