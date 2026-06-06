from io import BytesIO

from minio import Minio


client = Minio(
    "minio:9000",
    access_key="minioadmin",
    secret_key="minioadmin",
    secure=False
)


BUCKET = "airflow-bucket"


def parquet_exists(object_name: str) -> bool:
    try:
        client.stat_object(BUCKET, object_name)
        return True
    except Exception:
        return False


def download_parquet(object_name: str) -> bytes:
    response = client.get_object(BUCKET, object_name)
    return response.read()


def upload_parquet(object_name: str, data: bytes):
    client.put_object(
        BUCKET,
        object_name,
        BytesIO(data),
        length=len(data),
        content_type="application/octet-stream"
    )