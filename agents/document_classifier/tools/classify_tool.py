import logging
import re
from typing import Dict, List

from google.adk.tools.base_tool import BaseTool, ToolContext

logger = logging.getLogger("doc_classifier.classify_tool")


def _mask_number(value: str | None) -> str | None:
    if not value:
        return None
    digits = re.sub(r"\D", "", value) #Replaces all non-digit characters with empty string.
    if len(digits) <= 4:
        return digits
    return f"{'*' * (len(digits) - 4)}{digits[-4:]}"


def _guess_type(uri: str) -> str:
    lowered = uri.lower()
    if "aadhaar" in lowered:
        return "Aadhaar"
    if "pan" in lowered:
        return "PAN"
    return "Other"


class ClassifyDocumentTool(BaseTool):
    """
    Lightweight classifier stub.
    """

    name = "classify_document"
    description = "Classify a document and extract structured fields."

    def setup(self):
        self.args_schema = {
            "doc_uri": {
                "type": "string",
                "description": "GCS URI of the document to classify.",
            }
        }

    def __call__(self, doc_uri: str, tool_context: ToolContext) -> Dict:
        doc_type = _guess_type(doc_uri)
        extracted: Dict[str, str | None] = {}

        if doc_type == "Aadhaar":
            extracted = {
                "name": "Unknown",
                "dob": None,
                "aadhaarNumber": _mask_number(doc_uri),
                "address": None,
            }
        elif doc_type == "PAN":
            extracted = {
                "name": "Unknown",
                "panNumber": _mask_number(doc_uri),
                "dob": None,
            }
        else:
            extracted = {"title": "Unknown document", "summary": None}

        logger.info("classified %s -> %s", doc_uri, doc_type)
        return {"doc_uri": doc_uri, "type": doc_type, "extracted": extracted}


def classify_documents(uris: List[str], tool_context: ToolContext) -> List[Dict]:
    tool = ClassifyDocumentTool()
    tool.setup()
    return [tool(doc_uri=uri, tool_context=tool_context) for uri in uris]

