from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator

# Set PIPELINE_PROJECT_DIR in the Airflow worker environment to the mounted project path.
with DAG(
    dag_id="ecommerce_data_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["learning", "data-engineering"],
) as dag:
    run_pipeline = BashOperator(
        task_id="run_python_pipeline",
        bash_command="cd $PIPELINE_PROJECT_DIR && python -m src.pipeline",
        env={"PIPELINE_PROJECT_DIR": "{{ var.value.pipeline_project_dir }}"},
    )
