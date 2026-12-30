# Design summary and tradeoffs

## Components
- CSV ingestion: Pandas `read_csv`, wrapped in a domain-specific exception.
- API ingestion: Requests with timeout, bounded retries, and exponential-ish linear backoff.
- Quality: required-column checks, type coercion, null removal, duplicate removal, non-negative amount rule, and normalization.
- Transformation: validated many-to-one join and completed-order aggregation.
- Storage: SQLite transaction and parameterized `executemany` insert.
- Spark: independent window-function example ranking orders per customer.
- Orchestration: Airflow DAG invokes the Python entry point.
- Tests: pytest covers file ingestion, cleansing, and aggregation.

## Tradeoffs
SQLite is easy to run locally but is not a distributed warehouse. The Spark example is intentionally separate from the small Pandas sample; Spark becomes useful when data volume or distributed compute justifies its operational cost. Airflow is demonstrated as orchestration, while its supported deployment environment is Linux/container based.

## Error handling and logging
Source failures become `IngestionError`; data contract failures become `ValidationError`; database failures become `LoadError`. Logs go to console and `logs/pipeline.log`. In production, add structured JSON logs, metrics, alerting, and secret management.

## Idempotency
The current snapshot load replaces the curated table transactionally. This is deterministic for the same source snapshot. For incremental production pipelines, use a stable business key, staging table, and database `MERGE`/upsert with a source watermark.
