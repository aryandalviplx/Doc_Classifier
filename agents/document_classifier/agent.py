import logging
from typing import Dict, List

from google.adk.agents import Agent
from google.adk.tools import FunctionTool
from google.adk.tools.base_tool import ToolContext
from google.adk.agents.callback_context import CallbackContext
from google.adk.models import LlmRequest
from google.genai import types

from agents.document_classifier.config import Settings
from agents.document_classifier.prompts import CLASSIFIER_PROMPT
from agents.document_classifier.tools.get_gcs_uris import get_gcs_uris
from agents.document_classifier.tools.classify_tool import classify_documents
from agents.document_classifier.callbacks.inject_doc_uris import before_model_call


class DocumentClassifierAgent:
    
    def __init__(self, settings: Settings, logger: logging.Logger):
        self.settings = settings
        self.logger = logger

        # Tools
        self.get_gcs_tool = FunctionTool(get_gcs_uris)


        # Root agent 
        self.root_agent = Agent(
          name="document_classifier",
          description=CLASSIFIER_PROMPT,           
          model=self.settings.model_name,
          tools=[self.get_gcs_tool],
)

    def classify(self, claim_no: str) -> Dict:
        """
        1) Fetch URIs from GCS (state is stored in ToolContext)
        2) Run the classification tool deterministically (no model call needed here)
        """
        tool_context = ToolContext(state={})
        uris = get_gcs_uris(claim_no, tool_context)

        if not uris:
            self.logger.warning("no URIs found for claim %s", claim_no)

        #debugging
        llm_request = LlmRequest(
            model=self.settings.model_name,
            contents=[
                types.Content(
                    role="user",
                    parts=[
                        types.Part.from_text(
                            f"Classify documents for claim {claim_no}. Use provided URIs."
                        )
                    ],
                )
            ],
        )
        before_model_call(CallbackContext(agent=self.root_agent, state=tool_context.state), llm_request)

        classified = classify_documents(uris, tool_context)
        return {"claim_no": claim_no, "documents": classified}