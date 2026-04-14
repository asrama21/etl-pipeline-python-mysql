# 🚀 Automated ETL Pipeline with Python, MySQL, and Cron (Linux)

## 📌 Overview
This project demonstrates an end-to-end ETL (Extract, Transform, Load) pipeline built using Python, MySQL, and Cron on a Linux environment.

The pipeline automatically extracts data from a CSV file, transforms it, and loads it into a MySQL database on a scheduled basis.

---

## ⚙️ Tech Stack
- Python (pandas)
- MySQL
- Linux (Ubuntu)
- Cron Job

---

## 🔄 ETL Workflow

### 1. Extract
- Source: CSV file (`sales.csv`)
- Loaded using pandas

### 2. Transform
- Remove null values
- Convert date format
- Create new column: `total_price = price * quantity`

### 3. Load
- Insert processed data into MySQL table (`sales_clean`)

### 4. Automation
- Scheduled using cron job (runs every 1 minute)

---

## 📁 Project Structure

etl-project/
│
├── data/
│ └── sales.csv
│
├── scripts/
│ └── etl.py
│
├── logs/
│ └── etl.log
│
├── README.md

---

## 🚀 Key Features

- Automated ETL pipeline using Python
- Data transformation using pandas
- MySQL integration
- Cron-based scheduling on Linux
- Logging system for monitoring
- Idempotent pipeline (no duplicate data)

---

## 🧠 Challenges & Solutions

### ❗ Problem 1: Cron Path Issue
- **Issue**: Script worked manually but failed in cron
- **Cause**: Relative path not resolved in cron environment
- **Solution**: Used absolute path with Python `os` module

---

### ❗ Problem 2: Duplicate Data
- **Issue**: Data duplicated every time ETL ran
- **Solution**:
  - Added `PRIMARY KEY` on `order_id`
  - Used `INSERT IGNORE` to prevent duplicate entries

---

### ❗ Problem 3: Logging Failure
- **Issue**: Script crashed due to missing log directory
- **Solution**: Automatically create log directory using Python

---

## 📊 Result

- ETL pipeline runs automatically every minute
- Data remains consistent (no duplication)
- System is stable and production-ready (basic level)

---

## ▶️ How to Run

### 1. Install dependencies
```bash
pip install pandas mysql-connector-python

### 2. Run Manually
```bash
python3 etl.py

### 3. Setup cron job
```bash
crontab -e
### add
```bash
* * * * * /usr/bin/python3 /root/etl-project/scripts/etl.py

## 📌 Author
- Ari Rama Novryadi
