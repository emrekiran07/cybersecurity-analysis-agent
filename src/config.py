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
