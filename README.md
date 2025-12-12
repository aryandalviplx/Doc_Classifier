Doc Classifier (ADK)
====================

End-to-end ADK-powered document classifier that scans GCS for claim artefacts, injects the document URIs into a Gemini request, and returns structured JSON classification.

## Project layout (flattened)
```
app/
  main.py
  config.py
  logging.py
agents/
  document_classifier/
    agent.py
    config.py
    prompts.py      
    callbacks/inject_doc_uris.py
    tools/get_gcs_uris.py
    tools/classify_tool.py
    prompts/classifier_prompt.py
tests/            # add/restore tests here if needed
requirements.txt
```

## Quick start
1) Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2) Set environment (or `.env`):
   ```
   GCP_PROJECT_ID=your-project
   GCS_BUCKET=your-bucket
   GCS_BASE_FOLDER=claims_document
   MODEL_NAME=gemini-1.5-flash
   ```
3) Run the API:
   ```
   uvicorn app.main:app --reload
   ```
4) Classify:
   ```
   curl -X POST http://localhost:8000/classify -H "Content-Type: application/json" -d '{"claim_no":"123"}'
   ```

## Testing
```
pytest
```

## Notes
- The agent stores `state["active_claim_id"]` and caches URIs per-claim in `state[claim_no]`.
- See `RUN_AND_TEST.md` for detailed setup/testing.
