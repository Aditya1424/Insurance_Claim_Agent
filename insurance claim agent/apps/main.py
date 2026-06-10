import json

from extractor import (
    read_document,
    extract_fields
)

from validator import (
    get_missing_fields
)

from router import (
    route_claim
)

text = read_document(
    "../sample_docs/fnol1.txt"
)

data = extract_fields(text)

missing = get_missing_fields(data)

route, reason = route_claim(
    data,
    missing
)

result = {
    "extractedFields": data,
    "missingFields": missing,
    "recommendedRoute": route,
    "reasoning": reason
}

print(
    json.dumps(
        result,
        indent=4
    )
)

with open(
    "../outputs/result.json",
    "w"
) as f:

    json.dump(
        result,
        f,
        indent=4
    )