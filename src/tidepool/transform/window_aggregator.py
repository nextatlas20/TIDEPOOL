"""Tumbling-window aggregation."""

from collections import defaultdict


class TumblingWindow:
    """Aggregate counters over fixed-size windows."""

    def __init__(self, size_seconds):
        # TODO(P2): support calendar-aligned windows
        self.size_seconds = size_seconds
        self.buckets = defaultdict(int)

    def add(self, timestamp, value):
        # TODO(P1): guard against out-of-order timestamps
        bucket = timestamp // self.size_seconds
        self.buckets[bucket] += value

    def flush(self):
        # TODO(P0): emit partial windows instead of dropping them
        result = dict(self.buckets)
        self.buckets.clear()
        return result

    def merge(self, other):
        # TODO(P2): validate that window sizes match before merging
        for key, value in other.buckets.items():
            self.buckets[key] += value
