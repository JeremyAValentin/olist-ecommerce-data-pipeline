# Olist E-Commerce Data Engineering Pipeline

An end-to-end Python and PostgreSQL ETL data pipeline that ingests raw Brazilian e-commerce transactional data, cleans and validates schema constraints, and loads normalized relational tables into a local PostgreSQL database for analytical querying and reporting.

## Tech Stack
* **Language:** Python 3 (Pandas, SQLAlchemy, python-dotenv)
* **Database:** PostgreSQL (`ecommerce_db`)
* **Version Control:** Git & GitHub
* **Analytics & BI:** SQL (CTEs, Window Functions, Views), Tableau Public

## Architecture & Data Flow
1. **Raw Ingestion:** CSV datasets (`customers`, `orders`, `order_items`) stored locally in `data/raw/` (ignored by Git).
2. **Schema & DDL:** Relational database tables initialized via `sql/01_create_tables.sql` with primary and foreign key integrity.
3. **ETL Pipeline:** `scripts/etl_pipeline.py` cleans null values, enforces correct timestamp types, filters invalid foreign keys, and appends records via SQLAlchemy (`scripts/explore_data.py` supports initial data inspection).
4. **Analytics & Views:** `sql/02_analytics_queries.sql` builds analytical queries and a transactional view (`v_order_item_summary`) for downstream reporting and BI exports.

## Setup & Execution

### 1. Database & Table Initialization
```bash
createdb ecommerce_db
psql -d ecommerce_db -f sql/01_create_tables.sql
```

### 2. Run the ETL Pipeline
```bash
python scripts/etl_pipeline.py
```

### 3. Run Analytics Queries
```bash
psql -d ecommerce_db -f sql/02_analytics_queries.sql
```

## Executive Dashboard
[![Olist E-Commerce Executive Dashboard](docs/executive_dashboard.png)](https://public.tableau.com/views/OlistE-CommerceExecutiveSalesLogisticsDashboard/Dashboard1)

*Click the image above or [view the interactive dashboard on Tableau Public](https://public.tableau.com/views/OlistE-CommerceExecutiveSalesLogisticsDashboard/Dashboard1).*

### Key Takeaways
* **Revenue Concentration:** Commercial volume is heavily concentrated in Southeastern Brazil, with São Paulo (`SP`) generating `$6M` of the `$15.7M` total gross revenue, followed by Rio de Janeiro (`RJ`) and Minas Gerais (`MG`).
* **Freight Cost Disparities:** High-volume states benefit from economies of scale with lower average freight costs per order (e.g., `SP` at `~$14`), whereas lower-volume outer states face significantly higher logistics overhead exceeding `$40` per order.
* **Seasonality & Demand Patterns:** Gross Merchandise Value (GMV) peaks around mid-year (May–August) before dipping into early Q4, indicating clear purchasing seasonality that requires targeted operational scaling during peak months.

## Project Structure
```text
ecommerce_data_pipeline/
├── data/
│   ├── raw/                  # Raw CSV files (ignored by Git, tracked via .gitkeep)
│   └── processed/            # Exported analytical datasets (ignored by Git, tracked via .gitkeep)
├── docs/
│   └── executive_dashboard.png
├── scripts/
│   ├── etl_pipeline.py
│   └── explore_data.py
├── sql/
│   ├── 01_create_tables.sql
│   └── 02_analytics_queries.sql
├── .env                      # Local database configuration (ignored by Git)
├── .gitignore                # Ignores venv, raw/processed data, and .env
├── requirements.txt          # Python dependency list
└── README.md                 # Project documentation
```

## Dataset
This project uses the public **Olist Brazilian E-Commerce** transactional dataset (`customers`, `orders`, and `order_items`), provided by Olist in partnership with the analytics community. Raw data files are excluded from version control and stored locally in `data/raw/`.
