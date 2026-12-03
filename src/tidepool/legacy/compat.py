"""Compatibility wrappers for the 1.x client API."""


class LegacyClient:
    """Adapter kept for downstream migrations."""

    def emit(self, record):
        # TODO(P2): drop this adapter after 3.0 ships
        return record

    def flush(self):
        # TODO(P1): make flush wait for in-flight acknowledgements
        return None
