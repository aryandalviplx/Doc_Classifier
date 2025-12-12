Doc Classifier (ADK)
====================

FastAPI service built on Google ADK + Gemini that looks up claim documents in GCS and returns a structured JSON classification for each file.

## Project layout
```
core/
  main.py            # FastAPI entrypoint
  logging.py         # console logger setup
agents/
  document_classifier/
    agent.py         # orchestrates tools + callbacks
    config.py        # settings via env / .env
    prompts.py       # Gemini classifier prompt
    callbacks/
      inject_doc_uris.py
    tools/
      get_gcs_uris.py
      classify_tool.py
requirements.txt
tests/               # add tests here
```

## Features
- Lists claim artefacts from GCS and injects their URIs into Gemini requests.
- Lightweight deterministic document classifier stub for Aadhaar, PAN, or Other.
- ADK callback to add URIs to the final model request payload.
- Simple FastAPI endpoint `POST /classify` returning `{ claim_no, documents: [...] }`.

## Setup
1) Python 3.10+ recommended. Create and activate a virtualenv (optional).
2) Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3) Configure environment variables (or a `.env`):
   ```
   GCP_PROJECT_ID=your-project
   GCS_BUCKET=your-bucket
   GCS_BASE_FOLDER=claims_document
   MODEL_NAME=gemini-1.5-flash
   APP_ENV=local
   ```

## Run the API
```bash
uvicorn core.main:app --reload
```

## Classify documents
```bash
curl -X POST http://localhost:8000/classify \
  -H "Content-Type: application/json" \
  -d '{"claim_no":"123"}'
```

Response shape:
```json
{
  "claim_no": "123",
  "documents": [
    {
      "doc_uri": "gs://.../aadhaar.pdf",
      "type": "Aadhaar",
      "extracted": {
        "name": "Unknown",
        "dob": null,
        "aadhaarNumber": "****1234",
        "address": null
      }
    }
  ]
}
```

## Testing
```bash
pytest
```

## Notes
- Tool context stores `state["active_claim_id"]` and caches URIs per claim to support callback injection.
