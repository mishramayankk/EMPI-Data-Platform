from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime

from include.db.db_init import init_db
from include.empi.stage_loader import load_stage
from include.empi.empi_engine import run_empi


with DAG(
    dag_id="empi_pipeline",
    start_date=datetime(2024,1,1),
    schedule=None,
    catchup=False
) as dag:

    init = PythonOperator(
        task_id="init_db",
        python_callable=init_db
    )

    stage = PythonOperator(
        task_id="load_stage",
        python_callable=load_stage
    )

    empi = PythonOperator(
        task_id="run_empi",
        python_callable=run_empi
    )

    init >> stage >> empi