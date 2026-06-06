from scr.ingestion.indice import get_indice
from scr.helpers.constants import SELIC, DATA_BASE
from scr.helpers.utils import modify_date
from datetime import datetime, timedelta, date
import pandas as pd
import logging

logging.basicConfig(level=logging.INFO)

def main():

    data_inicial = DATA_BASE
    if selic.parquet.exists():
        df_selic = pd.read_parquet("selic.parquet")
        data_inicial = df_selic['data'].max()
    df_bd = pd.DataFrame()
    while data_inicial<= date.today().strftime("%Y-%m-%d"):
        logging.info(f"Processando dados para a data: {data_inicial}")
        selic = get_indice(SELIC, data_inicial, modify_date(data_inicial, 10))
        df_bd = pd.concat([selic, df_bd], ignore_index=True)
        data_inicial = modify_date(data_inicial, 10)
        logging.info(f"Nova data inical: {data_inicial}")
    df_bd = df_bd.drop_duplicates(subset=["data"], keep="last").reset_index(drop=True)
    df_bd = df_bd.sort_values(by="data", ascending=False).reset_index(drop=True)
    df_bd.to_parquet("selic.parquet", index=False)
if __name__ == "__main__":
    main()
