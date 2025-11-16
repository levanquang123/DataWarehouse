import pandas as pd
from sqlalchemy import create_engine
import time  # THÊM DÒNG NÀY

# 1. Đường dẫn file parquet
file_path = r"D:\Năm 3\kho dữ liệu\Bài tập lớn\data\raw\yellow_tripdata_2024-01.parquet"

# 2. Đọc file parquet
print("🔹 Đang đọc file parquet...")
start_time = time.time()  # THÊM: ĐO THỜI GIAN
df = pd.read_parquet(file_path)
print("Số dòng ban đầu:", len(df))

# 3. Chọn các cột cần thiết
columns = [
    "tpep_pickup_datetime", "tpep_dropoff_datetime",
    "passenger_count", "trip_distance",
    "fare_amount", "tip_amount", "total_amount"
]
df = df[columns]

# 4. Làm sạch dữ liệu (loại bỏ dòng lỗi)
df = df.dropna()
df = df[df["trip_distance"] > 0]
df = df[df["total_amount"] > 0]
print("Sau khi làm sạch:", len(df))

# 5. Kết nối PostgreSQL - SỬA PASSWORD CHO ĐÚNG
# SỬA: password = 23456 → password = "123456"
engine = create_engine(f"postgresql+psycopg2://postgres:123456@localhost:5432/nyc_taxi_dw")

# 6. Ghi dữ liệu vào PostgreSQL - SẼ XÓA BẢNG CŨ VÀ TẠO MỚI
table_name = "trips"

print("🔹 Đang ghi dữ liệu vào PostgreSQL...")
df.to_sql(table_name, engine, if_exists="replace", index=False)  # "replace" = XÓA CŨ, TẠO MỚI
print("✅ Ghi dữ liệu thành công!")

# 7. Truy vấn thử
with engine.connect() as conn:
    query = """
    SELECT passenger_count, AVG(total_amount) AS avg_total
    FROM trips
    GROUP BY passenger_count
    ORDER BY passenger_count;
    """
    result = pd.read_sql(query, conn)
    print("\n📊 Kết quả phân tích:")
    print(result)

# THÊM: IN THỜI GIAN
total_time = time.time() - start_time
print(f"\n⏱️ Tổng thời gian load data: {total_time:.2f} giây")