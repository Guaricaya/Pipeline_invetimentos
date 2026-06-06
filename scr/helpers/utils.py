import pandas as pd 
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.models import Variable
from airflow.providers.amazon.aws.hooks.s3 import S3Hook


def get_engine():
    hook = PostgresHook(postgres_conn_id="Pipeline_Dashboard_investimentos")
    return hook.get_sqlalchemy_engine()

def save_to_db(df: pd.DataFrame, table_name: str, engine:str):
    if not df.empty:
        df.to_sql(table_name, engine, if_exists="append", index=False)

def modify_date(date_str: str,years: int) -> str:
    
    date = date_str.split("-")
    year = int(date[0])
    year += years

    return date_str.replace(date[0], str(year))
