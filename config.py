import os


def get_env(name: str, default: str) -> str:
    value = os.environ.get(name)
    return value if value not in (None, "") else default


# Base directories
BASE_DIR = os.path.dirname(__file__)

# Storage locations (workspace-local by default for Windows friendliness)
DATA_PATH = get_env("SAT_DATA_PATH", os.path.join(BASE_DIR, "satellite_output"))
CHECKPOINT_PATH = get_env("SAT_CHECKPOINT_PATH", os.path.join(BASE_DIR, "checkpoint"))

# Kafka settings
KAFKA_BOOTSTRAP = get_env("KAFKA_BOOTSTRAP", "localhost:9092")
KAFKA_TOPIC = get_env("KAFKA_TOPIC", "satellite_topic")

# API security
API_KEY = os.environ.get("SAT_API_KEY", "")


