from datetime import datetime
from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from scr.ingestion.indice import get_indice
from scr.helpers.constants import SELIC, DATA_BASE
from scr.helpers.utils import modify_date


with DAG(
    dag_id="pipeline_selic",
    start_date=datetime(2026, 5, 8),
    schedule="0 9 * * 1-5",
    catchup=False,
    tags=["economia", "indices"],
) as dag:

    extract_task = PythonOperator(
        task_id="extract_selic",
        python_callable=get_indice,
        op_kwargs={
            "indice_id": SELIC,
            "start_date": DATA_BASE,
            "end_date": modify_date(DATA_BASE, 10)
        }
    )

    load_task = PythonOperator(
        task_id="load_selic",
        python_callable=load_indice,
        op_kwargs={
            "indice_id": SELIC,
            "start_date": DATA_BASE,
            "end_date": modify_date(DATA_BASE, 10)
        }
    )


    extract_task 