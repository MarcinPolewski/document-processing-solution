from .azure_blob_storage_client import AzureBlobStorageClient
from dotenv import load_dotenv
import os

load_dotenv()

INFRASTRUCTURE_MAP = {
    "AZURE": AzureBlobStorageClient
}

infrastructure = os.getenv("INFRASTRUCTURE")

if not infrastructure:
    raise RuntimeError("INFRASTRUCTURE env variable is not set")

try:
    repository = INFRASTRUCTURE_MAP[infrastructure]()
except KeyError:
    raise RuntimeError(f"Unsupported INFRASTRUCTURE: {infrastructure}")
