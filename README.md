# Autonomous Insurance Claims Processing Agent

## Overview
- A lightweight Python-based agent that automates First Notice of Loss (FNOL) intake for insurance claims.
- The system extracts key fields from FNOL documents, detects missing information, and routes claims to the correct workflow using explainable business rules.
- Designed to be simple, auditable, and production-ready.

## Features
- PDF/TXT FNOL parsing
- Rule-based + AI-assisted field extraction
- Missing/inconsistent field detection
- Deterministic claim routing
- Explainable decisions

## Routing Logic
Claims are routed using deterministic rules:
- Investigation Flag-Suspicious keywords (e.g., fraud, staged)
- Manual Review-Missing mandatory fields
- Specialist Queue-Injury-related claims
- Fast-track-Damage < ₹25,000
- Standard Processing-All other cases

## Tech Stack
- Python 3.10+
- pdfplumber / PyMuPDF
- Optional: OpenAI / LLM for description parsing

## How to Run
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py sample_fnol.pdf (for pdf file)
python main.py sample_fnol.txt (for txt file)

## Output
JSON with extracted fields, missing fields, routing decision, and reasoning.
{
  "extractedFields": {},
  "missingFields": [],
  "recommendedRoute": "",
  "reasoning": ""
}
