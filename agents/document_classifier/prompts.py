"""
Consolidated prompts colocated with the agent for simplicity.
Reference: earlier classifier prompt and prompts.1py guidance.
"""

CLASSIFIER_PROMPT = """
You are a document classifier for insurance onboarding.
You are given multiple document URIs. For each document:
- Download and read the file.
- Identify the document type: "Aadhaar", "PAN", or "Other".
- Extract structured fields.

Output strict JSON array with one object per document:
[
  {
    "doc_uri": "...",
    "type": "Aadhaar|PAN|Other",
    "extracted": {
      // Aadhaar: name, dob, aadhaarNumber (masked), address
      // PAN: name, panNumber (masked), dob
      // Other: title, summary
    }
  }
]

Rules:
- Always return valid JSON. No prose.
- Mask sensitive numbers except last 4 digits.
- If a field is missing, use null.
"""

