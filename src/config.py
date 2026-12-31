"""Shared configuration for the cybersecurity analysis agent"""

SEVERITY_MAPPING = {
    "NONE": 0,
    "LOW": 0,
    "MEDIUM": 0,
    "HIGH": 1,
    "CRITICAL": 1
}

RANDOM_SEED = 42

TRAIN_SIZE = 0.70
VALIDATION_SIZE = 0.15
TEST_SIZE = 0.15

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen3:4b"
TEMPERATURE = 0.6
REQUEST_TIMEOUT = 120
