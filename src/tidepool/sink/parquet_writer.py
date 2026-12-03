"""Parquet sink for tidepool."""

import logging

LOG = logging.getLogger(__name__)


class ParquetWriter:
    """Write record batches to partitioned Parquet files."""

    def __init__(self, root, partition_keys):
        self.root = root
        self.partition_keys = partition_keys

    def write(self, batch):
        # TODO(P1): enforce a deterministic file-name scheme
        LOG.info("writing %d records under %s", len(batch), self.root)
        return f"{self.root}/part-000.parquet"

    def close(self):
        return None
