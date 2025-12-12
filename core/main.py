from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from agents.document_classifier.config import get_settings
from core.logging import configure_logging
from agents.document_classifier.agent import DocumentClassifierAgent


class ClassifyRequest(BaseModel):
    claim_no: str


settings = get_settings()
logger = configure_logging()
agent = DocumentClassifierAgent(settings=settings, logger=logger)
app = FastAPI(title="Doc Classifier", version="1.0.0")


@app.post("/classify")
def classify(req: ClassifyRequest): 
    try:
        result = agent.classify(req.claim_no)
        return result
    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("classification failed")
        raise HTTPException(status_code=500, detail=str(exc)) from exc

