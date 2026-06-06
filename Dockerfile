FROM apache/airflow:3.2.1

RUN pip install --no-cache-dir uv

COPY pyproject.toml uv.lock ./

RUN uv sync 