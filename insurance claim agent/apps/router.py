def route_claim(data, missing_fields):

    description = str(
        data.get(
            "incidentDescription",
            ""
        )
    ).lower()

    claim_type = str(
        data.get(
            "claimType",
            ""
        )
    ).lower()

    damage = float(
        data.get(
            "estimatedDamage",
            0
        )
    )

    if missing_fields:

        return (
            "Manual Review",
            "Mandatory fields missing"
        )

    suspicious_words = [
        "fraud",
        "inconsistent",
        "staged"
    ]

    if any(
        word in description
        for word in suspicious_words
    ):

        return (
            "Investigation Flag",
            "Suspicious keywords found"
        )

    if claim_type == "injury":

        return (
            "Specialist Queue",
            "Injury claim"
        )

    if damage < 25000:

        return (
            "Fast Track",
            "Damage less than ₹25,000"
        )

    return (
        "Standard Processing",
        "Default route"
    )