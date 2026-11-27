import os

from openai import OpenAI


class EmbeddingProvider:
    """
    Provider abstraction for generating embeddings.

    Supported providers:
        - openai

    Future providers can be added without changing
    the vector database or retrieval code.
    """

    def __init__(self, provider="openai"):
        self.provider = provider.lower()

        if self.provider == "openai":
            self.client = OpenAI(
                api_key=os.environ["OPENAI_API_KEY"]
            )

        elif self.provider == "local":
            raise NotImplementedError(
                "Local embedding support will be added later."
            )

        else:
            raise ValueError(
                f"Unsupported embedding provider: {provider}"
            )

    def create_embedding(self, text):
        if not text or not text.strip():
            raise ValueError(
                "Cannot create an embedding for empty text."
            )

        if self.provider == "openai":
            response = self.client.embeddings.create(
                model="text-embedding-3-small",
                input=text
            )

            return response.data[0].embedding

        raise ValueError(
            f"Unsupported embedding provider: {self.provider}"
        )