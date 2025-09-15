Satellite Data Pipeline (local dev)

Quickstart

1) Create venv and install deps
```
cd "C:\\Users\\Admin\\Desktop\\New folder"
py -3 -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

2) Seed some sample data locally
```
python index.py
```

3) Run API
```
python api.py
# Open http://127.0.0.1:5000/health
# Open http://127.0.0.1:5000/latest-data
```

4) Optional: run Spark structured streaming (requires Kafka at KAFKA_BOOTSTRAP)
```
$env:KAFKA_BOOTSTRAP = "localhost:9092"
$env:KAFKA_TOPIC = "satellite_topic"
python spark.py
```

Configuration

- Paths and settings are in `config.py`. Override via environment variables:
  - `SAT_DATA_PATH`, `SAT_CHECKPOINT_PATH`
  - `KAFKA_BOOTSTRAP`, `KAFKA_TOPIC`
  - `SAT_API_KEY` (set to non-empty to require `x-api-key` header)


