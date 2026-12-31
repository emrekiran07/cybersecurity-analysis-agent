import requests

from src.config import (
    OLLAMA_URL,
    MODEL_NAME,
    TEMPERATURE,
    REQUEST_TIMEOUT
)


def ask_llm(prompt: str) -> str:
    """Send a prompt to the local LLM and return its response."""

    if not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "system",
                "content": "You are a cybersecurity data analyst. "
                            "Provide concise and factual answers. "
                            "Do not invent information. /no_think"
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "stream": False,
        "think": False,
        "options": {
            "temperature": TEMPERATURE
        }
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=REQUEST_TIMEOUT
    )

    response.raise_for_status()

    result = response.json()

    return result["message"]["content"]


if __name__ == "__main__":
    answer = ask_llm(
        "Explain the difference between CVE and CWE in two sentences."
    )

    print(answer)