# End-to-End Python Data Engineering Pipeline

A beginner-friendly, production-style learning project. It ingests customer/order CSV files and a paginated REST API, validates and transforms data with Pandas, loads curated tables into SQLite using parameterized SQL, includes a PySpark example, and provides an Airflow DAG plus tests.

> Learning note: SQLite keeps local setup simple on Windows. For a production deployment, replace it with PostgreSQL or a cloud warehouse and use a managed Airflow environment.

## Architecture

```mermaid
flowchart TD
    A[customers.csv + orders.csv] --> C[File ingestion]
    B[REST API] --> D[API ingestion with retry]
    C --> E[Validation and cleansing]
    D --> E
    E --> F[Pandas joins and aggregations]
    F --> G[SQLite curated tables]
    F --> H[PySpark example workload]
    I[Airflow DAG] --> C
    I --> D
    I --> E
    I --> F
    I --> G
    J[Pytest + logging + config] -. supports .-> I
```

## 1. Requirements

- Windows 10/11
- Python 3.10 or 3.11 recommended
- Git
- VS Code (recommended)

## 2. Setup on Windows

Open PowerShell in the folder where you want the project:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```
Then activate again.

## 3. Run the pipeline locally

```powershell
python -m src.pipeline
```

The pipeline reads `data/customers.csv` and `data/orders.csv`, calls the public JSONPlaceholder API, validates data, creates curated outputs, and writes SQLite tables to `output/pipeline.db`.

Expected output files:
- `output/customer_order_summary.csv`
- `output/pipeline.db`

The API sample uses JSONPlaceholder `/users` and `/posts`. It demonstrates retry handling and page-like batching locally; JSONPlaceholder does not provide conventional page-number pagination for all endpoints, so the example requests a bounded resource set and chunks it. Replace the endpoint with an API that documents true pagination for a production use case.

## 4. Run tests

```powershell
pytest -q
```

## 5. PySpark example

Install Java (a supported JDK) and set `JAVA_HOME`, then run:

```powershell
python -m src.spark.spark_processing
```

PySpark can be awkward to configure on Windows. If Java setup is inconvenient, run the Spark stage in WSL2, Docker, or a Linux environment. The Pandas pipeline does not depend on Spark.

## 6. Airflow

Airflow is primarily supported on Linux. For Windows learning, use WSL2 or Docker. The DAG is in `dags/ecommerce_pipeline.py`.

A common local route is the official Airflow Docker Compose setup. Follow the current official installation guide:
https://airflow.apache.org/docs/apache-airflow/stable/howto/docker-compose/

Copy this repository's `dags/` directory into the Airflow DAGs folder. The DAG calls the project entry point. Configure the project path and Python environment in your Airflow deployment; do not assume the host Windows virtual environment is visible inside a Linux Airflow container.

## 7. Git and GitHub

Create an empty repository on GitHub, then in PowerShell from this project folder:

```powershell
git init
git add .
git commit -m "Initial end-to-end data engineering pipeline"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/python-data-engineering-project.git
git push -u origin main
```

Replace `YOUR-USERNAME` and the repository URL with your own. Never commit `.env`, passwords, API keys, database files, virtual environments, or secrets.

## 8. Idempotency and performance notes

- The SQLite loader creates tables and replaces the target data inside a transaction. Re-running the pipeline produces the same curated result for the same inputs.
- API calls use timeouts and bounded retries.
- Pandas selects only needed columns and uses vectorized operations.
- For larger datasets, partition source data, avoid repeated `concat` in loops, and move heavy joins/aggregations to Spark or a warehouse.
- Production improvements: watermark/incremental extraction, schema evolution, data-quality metrics, dead-letter storage, secrets manager, database migrations, and alerting.

## 9. Suggested learning sequence

1. Understand the folder structure and run the sample pipeline.
2. Learn file ingestion in `src/ingestion/file_ingestion.py`.
3. Learn API ingestion and retry behavior in `src/ingestion/api_ingestion.py`.
4. Learn validation and cleansing in `src/processing/validation.py`.
5. Learn joins and aggregations in `src/processing/transformation.py`.
6. Learn parameterized SQL and idempotent loading in `src/storage/database.py`.
7. Run and understand the PySpark example.
8. Explore the Airflow DAG.
9. Run tests, add one test, and push changes to GitHub.

## Operational assumptions

- Input CSV files have the columns shown in `data/`.
- Sample API is public and used for demonstration only.
- SQLite is a local staging database, not a multi-user production warehouse.
- API availability and response schemas can change; production code should validate the API contract.
