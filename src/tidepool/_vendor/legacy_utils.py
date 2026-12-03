"""Vendored compatibility helpers. Do not edit."""


def chunked(seq, size):
    # TODO(P1): replace with itertools.batched after the runtime upgrade
    for start in range(0, len(seq), size):
        yield seq[start:start + size]


def as_text(value):
    # TODO(P2): preserve bytes payloads
    return str(value)
