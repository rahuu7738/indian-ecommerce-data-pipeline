# Indian E-commerce Data Pipeline

A beginner-to-intermediate batch ETL pipeline built using **Python, Pandas, SQLite and Pytest** to process and validate synthetic Indian e-commerce data.

## Project Overview

E-commerce reporting depends on accurate and consistent data across orders, customers, products, payments, shipments and returns.

This project builds a batch ETL pipeline that extracts multiple CSV datasets, profiles data quality, standardises records, validates relationships and business rules, reconciles selected financial and operational values, and loads the processed data into SQLite.

**Project type:** Learning / Portfolio Project
**Processing approach:** Batch ETL
**Dataset:** Synthetic Indian e-commerce data
**Database:** SQLite

This is a learning project using a public synthetic dataset. It is not production data from a real seller or company.

## Business Problem

When e-commerce data is stored across multiple tables, inconsistencies can affect reporting and analysis.

Examples include:

- Missing or inconsistent values.
- Invalid primary-key or foreign-key relationships.
- Order subtotals that do not match their item-level revenue.
- Refund amounts that exceed the corresponding item revenue.
- Payment and return records with multiple entries per order.
- Shipment dates that violate expected date sequences.

The pipeline checks these conditions and produces validation and reconciliation reports to help identify potential data-quality issues.

## Pipeline Architecture

```text
       Source CSV Files
              |
              v
          Extraction
              |
              v
        Data Profiling
              |
              v
      Data Transformation
              |
              v
       Data Validation
              |
              v
       Reconciliation
              |
              v
         Data Loading
              |
        +-----+------+
        |            |
        v            v
    SQLite DB    CSV Reports
```

## ETL Workflow

The pipeline performs the following steps:

1. **Extraction**
   - Reads nine business CSV tables from `data/raw/`.
   - Loads the datasets into Pandas DataFrames.

2. **Data Profiling**
   - Checks row and column counts.
   - Measures missing values.
   - Identifies duplicate rows.
   - Examines distinct values and column-level statistics.

3. **Transformation**
   - Removes leading and trailing whitespace from text values.
   - Converts empty strings into missing values.
   - Parses date columns using their expected source formats.
   - Standardises selected data types.

4. **Data Validation**
   - Checks primary-key uniqueness and null values.
   - Checks foreign-key relationships between tables.
   - Validates required columns.
   - Applies selected business rules, such as positive quantities and valid ratings.

5. **Data Reconciliation**
   - Compares order subtotals against aggregated order-item revenue.
   - Checks order-item revenue calculations.
   - Checks refund amounts against relevant order and item values.
   - Checks shipment date consistency.

6. **Data Loading**
   - Loads processed tables into SQLite.
   - Exports cleaned CSV files.
   - Generates profiling, validation and reconciliation reports.
   - Records pipeline execution details in a log file.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Pipeline development |
| Pandas | Data extraction, profiling and transformation |
| NumPy | Numerical and data operations |
| SQLite | Storing processed analytical tables |
| Pytest | Automated testing |
| Logging | Tracking pipeline execution |
| Git and GitHub | Version control and project hosting |

## Dataset

**Dataset name:** Indian E-Commerce Sales & Customer Analytics

**Source:** Kaggle
**Dataset link:** https://www.kaggle.com/datasets/shiyalkishan01/indian-e-commerce-sales-and-customer-analytics

The dataset is synthetic and contains multiple related business tables.

The pipeline processes these nine tables:

- `customers.csv`
- `customer_reviews.csv`
- `marketing_campaigns.csv`
- `orders.csv`
- `order_items.csv`
- `payments.csv`
- `products.csv`
- `returns.csv`
- `shipments.csv`

It also uses `data_dictionary.csv` as a reference for understanding the dataset structure and documented business rules.

The dataset creator's `dataset_validation_report.csv` is treated as a reference. The pipeline generates its own validation results.

## Project Structure

```text
indian-ecommerce-data-pipeline/
│
├── config.py
├── main.py
├── requirements.txt
├── README.md
│
├── src/
│   ├── extractor.py
│   ├── profiler.py
│   ├── validator.py
│   ├── transformer.py
│   ├── reconciler.py
│   ├── loader.py
│   ├── logger.py
│   └── reporting.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── database/
├── logs/
├── reports/
│
└── tests/
    └── test_transformer.py
```

## Setup and Execution

### 1. Clone the repository

```powershell
git clone https://github.com/rahuu7738/indian-ecommerce-data-pipeline.git
cd indian-ecommerce-data-pipeline
```

### 2. Create a virtual environment

```powershell
py -m venv .venv
```

### 3. Activate the environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 5. Download and prepare the dataset

Download the dataset from Kaggle and extract the required CSV files into:

```text
data/raw/
```

Make sure the nine business CSV files are present before running the pipeline.

### 6. Run the pipeline

```powershell
python main.py
```

### 7. Run automated tests

```powershell
python -m pytest tests -v
```

## Generated Outputs

| Output | Description |
|---|---|
| `database/ecommerce.db` | SQLite database containing processed tables |
| `data/processed/` | Cleaned CSV exports |
| `reports/table_profile.csv` | Table-level profiling results |
| `reports/column_profile.csv` | Column-level profiling results |
| `reports/validation_results.csv` | Data-quality validation results |
| `reports/reconciliation_results.csv` | Cross-table reconciliation results |
| `logs/pipeline.log` | Pipeline execution logs |

## Latest Test Results

In the latest successful local run:

- **9 business tables** extracted and processed.
- **133 validation checks passed.**
- **6 reconciliation checks passed.**
- **3 automated tests passed.**
- **0 validation failures.**
- **0 reconciliation failures.**

These results describe the current dataset and implementation. They are not a guarantee that every future dataset will pass the same checks.

## Important Design Decisions and Limitations

- The dataset is synthetic, not actual production data.
- `stock_quantity` represents a current product snapshot. There is no inventory movement history to reconstruct stock changes over time.
- Payment and return records can contain multiple entries per order. The pipeline does not assume a one-to-one relationship.
- Return records do not contain a returned-quantity field, so exact partial-return quantity reconciliation is outside the current scope.
- Reconciliation uses aggregation at the relevant business-key level to avoid incorrect comparisons between records at different levels of detail.
- Date columns are parsed according to their documented source formats.
- The SQLite loader uses a **full-refresh strategy**, replacing existing tables when the pipeline runs. It does not implement incremental loading or change data capture (CDC).
- Validation checks are limited to the rules currently implemented in the project.

## Future Improvements

- Expand automated tests for validation and reconciliation logic.
- Add a quarantine mechanism for rejected records.
- Implement incremental loading and idempotency.
- Add SQL-based analytical queries.
- Introduce workflow orchestration using Apache Airflow.
- Explore cloud-based data storage and processing.

## Author

**Rahul Pal**

MSc Computer Science | Aspiring Data Engineer

GitHub: https://github.com/rahuu7738
