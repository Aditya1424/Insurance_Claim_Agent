# Autonomous Insurance Claims Processing Agent

## Overview

This project is an AI-powered Insurance Claims Processing Agent that automates the initial processing of FNOL (First Notice of Loss) documents.

The system extracts key claim information from TXT or PDF documents, validates mandatory fields, identifies inconsistencies, and automatically routes claims to the appropriate workflow based on predefined business rules.

The solution uses a local Large Language Model (LLM) through Ollama and Llama 3, enabling completely offline and cost-free processing.

---

## Features

### Document Processing

* Supports TXT documents
* Supports PDF documents
* Extracts raw text from uploaded FNOL files

### Information Extraction

Extracts:

#### Policy Information

* Policy Number
* Policyholder Name
* Effective Dates

#### Incident Information

* Incident Date
* Incident Time
* Incident Location
* Incident Description

#### Involved Parties

* Claimant
* Third Parties
* Contact Details

#### Asset Details

* Asset Type
* Asset ID
* Estimated Damage

#### Other Mandatory Fields

* Claim Type
* Attachments
* Initial Estimate

### Validation

Detects:

* Missing mandatory fields
* Empty values

### Claim Routing

Implements the following business rules:

| Condition                                      | Route               |
| ---------------------------------------------- | ------------------- |
| Mandatory fields missing                       | Manual Review       |
| Description contains fraud/inconsistent/staged | Investigation Flag  |
| Claim Type = Injury                            | Specialist Queue    |
| Estimated Damage < ₹25,000                     | Fast Track          |
| Otherwise                                      | Standard Processing |

### Output

Returns a structured JSON response:

```json
{
  "extractedFields": {},
  "missingFields": [],
  "recommendedRoute": "",
  "reasoning": ""
}
```

---

## Project Structure

```text
insurance-claims-agent/
│
├── app/
│   ├── main.py
│   ├── extractor.py
│   ├── validator.py
│   └── router.py
│
├── sample_docs/
│   └── fnol1.txt
│
├── outputs/
│   └── result.json
│
├── requirements.txt
└── README.md
```

---

## Technology Stack

* Python 3.10+
* Ollama
* Llama 3
* FastAPI (Optional)
* pdfplumber
* Pydantic

---

## Setup Instructions

### Step 1: Clone Project

```bash
git clone <repository-url>
cd insurance-claims-agent
```

### Step 2: Create Virtual Environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/Mac:

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Install Ollama

Download and install Ollama:

https://ollama.com

Verify installation:

```bash
ollama --version
```

---

## Download Llama 3 Model

```bash
ollama pull llama3
```

Test model:

```bash
ollama run llama3
```

Type:

```text
Hello
```

Exit:

```text
/bye
```

---

## Running the Application

Navigate to application folder:

```bash
cd app
```

Run:

```bash
python main.py
```

---

## Sample Output

```json
{
  "extractedFields": {
    "policyNumber": "POL123456",
    "policyholderName": "John Smith",
    "estimatedDamage": 18000,
    "claimType": "Vehicle"
  },
  "missingFields": [],
  "recommendedRoute": "Fast Track",
  "reasoning": "Damage less than ₹25,000"
}
```

---

## Assumptions

* FNOL documents are written in English.
* Documents contain enough information for extraction.
* Estimated Damage is numeric.
* Llama 3 returns valid JSON.
* Fraud indicators are detected using keyword matching.

---

## Future Enhancements

* OCR support for scanned PDFs
* Database integration (PostgreSQL)
* Confidence scoring for extracted fields
* Docker deployment
* Human-in-the-loop review workflow
* Multi-document claim processing
* LangChain integration
* Vector search for historical claims

---

## Author

Aditya Gupta
Software Developer | Java Full Stack Developer
