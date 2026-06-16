import os
import requests

COPILOT_API_KEY = os.getenv("COPILOT_API_KEY")
COPILOT_API_URL = "https://api.githubcopilot.com/v1/chat/completions"

def extract_metadata_with_copilot(document_text: str) -> dict:
    """
    Sends document text to Copilot API and returns structured metadata.
    """

    prompt = f"""
You are assisting with a document intake pipeline.
Extract the following metadata from the document text:

- DocType (Atty, Email, Minutes, GovDoc, Bank, Lakewood, Memo, Evidence, Claim, Response)
- Date (YYYYMMDD, or "UnknownDate" if not found)
- Source (last name or entity)
- ShortDescription (3–6 words, no spaces)
- FinalFilename using the naming convention:
  <DocType>_<YYYYMMDD or UnknownDate>_<Source>_<ShortDescription>.txt

Return ONLY valid JSON with these fields:
{{
  "doc_type": "",
  "date": "",
  "source": "",
  "short_description": "",
  "final_filename": ""
}}

Document text:
<<<
{document_text}
>>>
"""

    headers = {
        "Authorization": f"Bearer {COPILOT_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "gpt-4o-mini",   # or your preferred Copilot model
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.0
    }

    response = requests.post(COPILOT_API_URL, headers=headers, json=payload)
    response.raise_for_status()

    content = response.json()["choices"][0]["message"]["content"]

    # Copilot returns JSON as a string — parse it
    import json
    return json.loads(content)
