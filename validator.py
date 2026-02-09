MANDATORY_FIELDS = [
    "policyNumber",
    "policyholderName",
    "incidentDate",
    "incidentLocation",
    "description",
    "assetType",
    "assetId",
    "claimType",
    "initialEstimate",
    "attachments"
]


def find_missing_fields(extracted: dict) -> list:
    missing = []

    for field in MANDATORY_FIELDS:
        value = extracted.get(field)
        if value is None or value == "" or value == []:
            missing.append(field)

    return missing
