def route_claim(extracted: dict, missing_fields: list) -> tuple:
    description = (extracted.get("description") or "").lower()
    estimated_damage = extracted.get("estimatedDamage") or 0
    claim_type = extracted.get("claimType")

    if any(word in description for word in ["fraud", "inconsistent", "staged"]):
        return "Investigation Flag", "Suspicious keywords found in incident description."

    if missing_fields:
        return "Manual Review", "Mandatory fields are missing."

    if claim_type == "injury":
        return "Specialist Queue", "Claim involves injury and requires specialist handling."

    if estimated_damage < 25000:
        return "Fast-track", "Estimated damage is below ₹25,000."

    return "Standard Processing", "Claim meets standard processing criteria."
