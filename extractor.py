import pdfplumber


def extract_text(file_path: str) -> str:
    if file_path.lower().endswith(".pdf"):
        text = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text
    else:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()


def extract_fields(text: str) -> dict:
    lines = [line.strip() for line in text.splitlines() if ":" in line]

    kv = {}
    for line in lines:
        key, value = line.split(":", 1)
        kv[key.strip().upper()] = value.strip()

    extracted = {
        "policyNumber": kv.get("POLICY NUMBER"),
        "policyholderName": kv.get("NAME OF INSURED"),
        "effectiveDates": None,

        "incidentDate": kv.get("DATE OF LOSS"),
        "incidentTime": kv.get("TIME"),
        "incidentLocation": kv.get("LOCATION OF LOSS"),
        "description": kv.get("DESCRIPTION OF ACCIDENT"),

        "claimant": kv.get("NAME OF INSURED"),
        "thirdParties": [],
        "contactDetails": {
            "phone": kv.get("PHONE"),
            "email": kv.get("EMAIL")
        },

        "assetType": "Automobile",
        "assetId": kv.get("VIN"),
        "estimatedDamage": int(kv["ESTIMATE AMOUNT"])
        if kv.get("ESTIMATE AMOUNT") else None,

        "claimType": "injury" if "injured" in text.lower() else "auto",
        "attachments": None,
        "initialEstimate": int(kv["ESTIMATE AMOUNT"])
        if kv.get("ESTIMATE AMOUNT") else None
    }

    return extracted
