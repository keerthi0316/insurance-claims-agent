import sys
import json

from extractor import extract_text, extract_fields
from validator import find_missing_fields
from router import route_claim


def process_fnol(file_path: str):
    text = extract_text(file_path)
    extracted = extract_fields(text)
    missing = find_missing_fields(extracted)
    route, reason = route_claim(extracted, missing)

    output = {
        "extractedFields": extracted,
        "missingFields": missing,
        "recommendedRoute": route,
        "reasoning": reason
    }

    return output


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <fnol_file.pdf|txt>")
        sys.exit(1)

    result = process_fnol(sys.argv[1])
    print(json.dumps(result, indent=2))
