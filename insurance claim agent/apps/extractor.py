import os
import json
import re
import pdfplumber
from ollama import chat
from ollama._types import ResponseError

DEFAULT_OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3b")


def read_document(file_path):

    if file_path.endswith(".txt"):

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as f:
            return f.read()

    elif file_path.endswith(".pdf"):

        text = ""

        with pdfplumber.open(file_path) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

        return text

    raise ValueError(
        "Unsupported file type"
    )


def extract_fields(document_text):

    prompt = f"""
Extract these fields from the insurance FNOL document.

Return ONLY valid JSON.

Fields:

policyNumber
policyholderName
effectiveDates
incidentDate
incidentTime
incidentLocation
incidentDescription
claimant
thirdParties
contactDetails
assetType
assetId
estimatedDamage
claimType
attachments
initialEstimate

Document:

{document_text}
"""

    model_name = os.getenv("OLLAMA_MODEL", DEFAULT_OLLAMA_MODEL)

    try:
        response = chat(
            model=model_name,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )
    except ResponseError as exc:
        if exc.status_code == 404 and "model" in str(exc).lower():
            raise RuntimeError(
                f"Ollama model '{model_name}' not found. "
                "Install that model locally or set OLLAMA_MODEL to a valid model name."
            ) from exc
        raise

    content = response["message"]["content"]

    content = re.sub(
        r"```json|```",
        "",
        content
    ).strip()

    return json.loads(content)