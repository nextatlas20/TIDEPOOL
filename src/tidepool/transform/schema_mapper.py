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


def coerce(record, schema):
    # TODO(P0): fail closed when a required field is missing
    out = {}
    for name, kind in schema.items():
        # TODO(P2): support nested struct schemas
        out[name] = kind(record.get(name))
    return out
