import requests
import pandas as pd
from datetime import datetime
from scr.helpers.constants import URL_BASE_INDICE, URL_BASE_FORMAT

def get_indice(indice_id: int, start_date: str = None, end_date: str = None) -> pd.DataFrame:
    url = f"{URL_BASE_INDICE}{indice_id}{URL_BASE_FORMAT}"

    # adiciona parâmetros só se existirem
    params = {}
    if start_date:
        params["dataInicial"] = datetime.strptime(start_date, "%Y-%m-%d").strftime("%d/%m/%Y")
    if end_date:
        if datetime(end_date) > datetime.today():
            end_date = datetime.today().strftime("%Y-%m-%d")
        params["dataFinal"] = datetime.strptime(end_date, "%Y-%m-%d").strftime("%d/%m/%Y")
        
    
    response = requests.get(url, params=params)
    response.raise_for_status()

    data = response.json()

    if not isinstance(data, list):
        raise ValueError(f"Resposta inesperada da API: {data}")

    if len(data) == 0:
        return pd.DataFrame(columns=["data", "valor"])

    df = pd.DataFrame(data)

    df['data'] = pd.to_datetime(df['data'], dayfirst=True)
    df['data'] = df['data'].dt.strftime('%Y-%m-%d')
    df['valor'] = pd.to_numeric(df['valor'], errors='coerce')

    return df