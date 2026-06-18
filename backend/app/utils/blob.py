# app/utils/blob.py
from azure.storage.blob import BlobServiceClient
import uuid

from app.config import settings  # ← import settings


def upload_image(file_bytes: bytes, filename: str) -> str:
    blob_service = BlobServiceClient.from_connection_string(settings.AZURE_STORAGE_CONNECTION_STRING)
    container = blob_service.get_container_client(settings.AZURE_STORAGE_CONTAINER)

    unique_name = f"{uuid.uuid4()}_{filename}"
    blob_client = container.get_blob_client(unique_name)
    blob_client.upload_blob(file_bytes)

    return blob_client.url