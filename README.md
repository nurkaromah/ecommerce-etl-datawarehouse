# E-Commerce Data Warehouse ETL Pipeline

A comprehensive Data Warehouse project demonstrating an End-to-End ETL process using the **Medallion Architecture** (Staging, Dimension, Fact). This project automates data transformation from raw sources into analytical-ready tables and exports them to CSV.

## Project Structure
```text
ecommerce_data_warehouse/
├── data/
│   ├── process/         # Final ETL outputs (CSV files)
│   └── raw/             # Database connection & source definitions
├── scripts/
│   ├── generate_raw_data.py # Script to create mock source data
│   ├── run_etl_dw.py        # Main ETL Orchestrator
│   └── transform_data.py    # SQL execution logic
├── sql/
│   ├── 01_stg_schema.sql    # DDL for Staging Layer
│   ├── 02_dw_schema.sql     # DDL for Warehouse Layer
│   ├── 03_transform_stg.sql # Raw to Staging Transformation
│   └── 04_transform_dw.sql  # Staging to Dim & Fact Transformation
├── etl_run.log              # Automated execution logs
└── README.md
```

## Technical Stack
- **Database:** MariaDB/MySQL (XAMPP)
- **Language:** Python 3.12
- **Libraries:** SQLAlchemy, Pandas
- **Scheduling:** Cron Job (Linux)

## How It Works
1. **Staging:** Ingests raw data with validation (flagging anomalies and normalizing text).
2. **Warehouse:** Creates **Dimension** tables (User, Product) and **Fact** tables (Orders) using Surrogate Keys for historical tracking.
3. **Automation:** The `run_etl_dw.py` script executes all SQL files in order and exports results to `data/process/`.

## Installation & Setup
1. Clone this repository.
2. Install dependencies:
   ```bash
   pip install sqlalchemy pandas mysqlclient
   ```
3. Run the pipeline:
   ```bash
   python scripts/run_etl_dw.py
   ```

## Scheduling
To automate the pipeline every 24 hours via Cron:
```bash
0 0 * * * /path/to/venv/bin/python /path/to/scripts/run_etl_dw.py >> /path/to/etl_run.log 2>&1
```

