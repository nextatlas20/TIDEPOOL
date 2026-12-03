"""Schema normalization helpers."""

FIELD_ALIASES = {
    "ts": "timestamp",
    "val": "value",
}


def normalize(record):
    # TODO(P1): document the alias precedence order
    normalized = {}
    for key, value in record.items():
        normalized[FIELD_ALIASES.get(key, key)] = value
    return normalized
