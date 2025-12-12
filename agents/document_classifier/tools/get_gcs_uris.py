import logging
from typing import List

from google.cloud import storage
from google.adk.tools.base_tool import ToolContext

from agents.document_classifier.config import get_settings


logger = logging.getLogger("doc_classifier.gcs")


def _list_bucket_files(client: storage.Client, bucket_name: str, prefix: str) -> List[str]:
    bucket = client.bucket(bucket_name)  #bucket object
    blobs = client.list_blobs(bucket_or_name=bucket, prefix=prefix)
    uris: List[str] = []
    for blob in blobs:
        if blob.name.endswith("/"):
            continue
        if not blob.name.lower().endswith((".pdf", ".png", ".jpg", ".jpeg")):
            continue
        uris.append(f"gs://{bucket_name}/{blob.name}")   #gcs uri format
    return uris


def get_gcs_uris(claim_no: str, tool_context: ToolContext) -> List[str]:
    """
    Lists claim documents stored under {GCS_BASE_FOLDER}/{claim_no}/ in GCS.
    Stores:
      state["active_claim_id"] = claim_no
      state[claim_no] = [uris...]
    """
    settings = get_settings()
    prefix = f"{settings.gcs_base_folder}/{claim_no}/"

    try:
        client = storage.Client(project=settings.gcp_project_id)
    except Exception as exc:  # pragma: no cover - client creation errors
        logger.exception("Failed to init storage client")
        return []

    uris = _list_bucket_files(client, settings.gcs_bucket, prefix)

    tool_context.state["active_claim_id"] = claim_no
    tool_context.state[claim_no] = uris
    return uris

