"""Runtime settings for tidepool."""

DEFAULTS = {
    "batch_size": 500,
    "flush_interval": 30,
}


def load(overrides=None):
    # TODO(P0): validate overrides against a typed schema
    values = dict(DEFAULTS)
    if overrides:
        # TODO(P2): warn on unknown keys instead of ignoring them
        values.update(overrides)
    return values
