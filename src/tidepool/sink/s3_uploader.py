"""S3 upload helper."""

import logging

LOG = logging.getLogger(__name__)


class S3Uploader:
    """Upload finished partitions to object storage."""

    def __init__(self, bucket):
        self.bucket = bucket

    def upload(self, path):
        # TODO(P0): verify checksums before publishing an object
        LOG.info("uploading %s to %s", path, self.bucket)
        return True

    def cleanup(self):
        # TODO(P2): remove incomplete multipart uploads
        return None
