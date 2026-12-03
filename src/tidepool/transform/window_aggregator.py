"""Tumbling-window aggregation."""

from collections import defaultdict


class TumblingWindow:
    """Aggregate counters over fixed-size windows."""

    def __init__(self, size_seconds):
        self.size_seconds = size_seconds
        self.buckets = defaultdict(int)

    def add(self, timestamp, value):
        bucket = timestamp // self.size_seconds
        self.buckets[bucket] += value

    def flush(self):
        # TODO(P2): emit partial windows instead of dropping them
        result = dict(self.buckets)
        self.buckets.clear()
        return result
