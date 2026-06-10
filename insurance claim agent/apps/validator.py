MANDATORY_FIELDS = [
    "policyNumber",
    "policyholderName",
    "incidentDate",
    "incidentLocation",
    "claimType",
    "estimatedDamage",
    "attachments",
    "initialEstimate"
]


def get_missing_fields(data):

    missing = []

    for field in MANDATORY_FIELDS:

        value = data.get(field)

        if value is None:
            missing.append(field)

        elif str(value).strip() == "":
            missing.append(field)

    return missing