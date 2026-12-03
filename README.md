# TIDEPOOL

TIDEPOOL is a small Python telemetry pipeline: collectors ingest events, tumbling
windows aggregate them, and sinks persist the result.

## Layout

```
src/tidepool/
├── cli.py
├── config.py
├── ingest/        # Kafka and HTTP collectors
├── transform/     # Window aggregation and schema mapping
├── sink/          # Parquet and S3 writers
├── legacy/        # Compatibility adapters
└── _vendor/       # Vendored third-party helpers (do not edit)
tests/             # Unit tests
scripts/           # Developer utilities, not shipped
```

## Development

```bash
python -m pytest tests
python -m tidepool.cli telemetry --config tidepool.json
```

Maintenance work is tracked in release branches; the `main` branch contains the
last shipped state. See the repository history for release-specific changes.
