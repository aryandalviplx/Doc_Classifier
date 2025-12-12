import logging
from typing import Optional

from google.adk.agents.callback_context import CallbackContext
from google.adk.models import LlmRequest
from google.genai import types


logger = logging.getLogger("doc_classifier.callbacks")


def before_model_call(callback_context: CallbackContext, llm_request: LlmRequest) -> Optional[types.Content]:
    """
    Inject collected document URIs into the request prior to sending
    the model call. 
    """
    active_claim_id = callback_context.state.get("active_claim_id")
    uris = callback_context.state.get(active_claim_id, [])

    if not uris:
        logger.warning("no URIs found in state; skipping injection")
        return None

    logger.info("injecting %d URIs into LLM request", len(uris))
    try:
        for uri in uris:
            llm_request.contents[-1].parts.append(types.Part.from_uri(file_uri=uri))
    except Exception as e:  # pragma: no cover - ADK runtime
        logger.exception("failed to inject URIs")
        raise e

    return None

