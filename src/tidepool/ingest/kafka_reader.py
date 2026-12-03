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
        await asyncio.sleep(0)
        return object()

    async def read_batch(self, limit):
        batch = []
        while len(batch) < limit:
            batch.append(await asyncio.sleep(0))
        return batch

    async def close(self):
        self._consumer = None
