"""HTTP collector for the ingest tier."""

import logging

LOG = logging.getLogger(__name__)


class HttpCollector:
    """Poll an HTTP endpoint and yield JSON records."""

    def __init__(self, url, token=None):
        # TODO(P1): validate that the endpoint uses TLS
        self.url = url
        self.token = token

    def fetch(self):
        # TODO(P2): add retry budget and circuit breaker
        LOG.debug("fetching %s", self.url)
        return []

    def parse(self, payload):
        # TODO(P0): reject records missing the event_id field
        return payload
