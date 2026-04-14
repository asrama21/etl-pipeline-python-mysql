import pandas as pd
import mysql.connector
import logging
import os

# base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ensure logs folder exists
log_dir = os.path.join(BASE_DIR, '../logs')
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

# logging setup
log_path = os.path.join(log_dir, 'etl.log')

logging.basicConfig(
    filename=log_path,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

try:
    logging.info("START ETL RUN")

    # ======================
    # EXTRACT
    # ======================
    csv_path = os.path.join(BASE_DIR, '../data/sales.csv')
    df = pd.read_csv(csv_path)
    logging.info(f"Data awal: {len(df)} rows")

    # ======================
    # TRANSFORM
    # ======================
    df = df.dropna()

    df['order_date'] = pd.to_datetime(df['order_date'])
    df['total_price'] = df['price'] * df['quantity']

    logging.info(f"Data setelah clean: {len(df)} rows")

    # ======================
    # LOAD
    # ======================
    logging.info("Connecting to MySQL...")

    conn = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="password",
        database="etl_db"
    )

    conn.autocommit = True  # penting untuk cron
    cursor = conn.cursor()

    inserted = 0

    for _, row in df.iterrows():
        cursor.execute("""
            INSERT IGNORE INTO sales_clean
            (order_id, customer_name, order_date, price, quantity, total_price)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            int(row['order_id']),
            row['customer_name'],
            row['order_date'].strftime('%Y-%m-%d'),
            float(row['price']),
            int(row['quantity']),
            float(row['total_price'])
        ))

        inserted += 1

    conn.commit()

    logging.info(f"Inserted rows: {inserted}")
    print(f"Inserted rows: {inserted}")

    cursor.close()
    conn.close()

    logging.info("ETL SUCCESS")

except Exception as e:
    print(f"ERROR: {e}")
    logging.error(f"ERROR: {e}")
