from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

from etl_pipeline import run_pipeline

default_args = {
    "owner": "data-engineering",
    "start_date": datetime(2026,1,1)
}

dag = DAG(
    dag_id="community_etl_pipeline",
    schedule_interval="@hourly",
    default_args=default_args,
    catchup=False
)

run_etl = PythonOperator(
    task_id="run_etl_pipeline",
    python_callable=run_pipeline,
    dag=dag
)