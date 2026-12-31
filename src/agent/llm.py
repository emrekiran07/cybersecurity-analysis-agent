from langchain_ollama import ChatOllama

from src.config import MODEL_NAME, TEMPERATURE


def get_llm() -> ChatOllama:
    """Initialize and return the local language model."""

    llm = ChatOllama(
        model=MODEL_NAME,
        temperature=TEMPERATURE,
        reasoning=False
    )

    return llm


if __name__ == "__main__":
    llm = get_llm()

    response = llm.invoke(
        "Explain machine learning in two sentences. /no_think"
    )

    print(response.content)