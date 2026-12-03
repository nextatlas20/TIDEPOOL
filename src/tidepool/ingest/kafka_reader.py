"""Kafka source reader for tidepool ingest."""

import asyncio
import logging

from tidepool.config import load

LOG = logging.getLogger(__name__)


class KafkaReader:
    """Consume telemetry batches from a Kafka topic."""

    def __init__(self, topic, group_id):
        self.topic = topic
        self.group_id = group_id
        self._consumer = None
        self._settings = load()

    async def connect(self):
        # TODO(P1): replace polling sleep loop with async backoff
        self._consumer = await self._build_consumer()
        LOG.info("connected to %s as %s", self.topic, self.group_id)

    async def _build_consumer(self):
        # TODO(P2): expose consumer tuning options from settings
        await asyncio.sleep(0)
        return object()

    async def read_batch(self, limit):
        batch = []
        while len(batch) < limit:
            # TODO(P0): handle duplicate offset commits after rebalance
            batch.append(await asyncio.sleep(0))
        return batch

    async def close(self):
        # FIXME(P0): flush pending offsets before shutdown
        # TODO(P3): backport graceful close to the 2.5 line
        # TODO(P2) - keep retry counters per partition
        self._consumer = None
