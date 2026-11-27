import json
from pathlib import Path

import chromadb

from src.embeddings import EmbeddingProvider


# --------------------------------------------------
# Project paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).parent.parent

INPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "songs_with_descriptions.json"
)

VECTOR_DB_DIR = (
    PROJECT_ROOT
    / "data"
    / "vector_db"
)


# --------------------------------------------------
# Configuration
# --------------------------------------------------

EMBEDDING_PROVIDER = "openai"


# --------------------------------------------------
# ChromaDB
# --------------------------------------------------

chroma_client = chromadb.PersistentClient(
    path=str(VECTOR_DB_DIR)
)

collection = chroma_client.get_or_create_collection(
    name="songs"
)


# --------------------------------------------------
# Data loading
# --------------------------------------------------

def load_songs():
    return json.loads(
        INPUT_FILE.read_text(
            encoding="utf-8"
        )
    )


# --------------------------------------------------
# Vector database creation
# --------------------------------------------------

def create_vector_database():

    songs = load_songs()

    print(
        f"Songs loaded: {len(songs)}"
    )

    print(
        f"Embedding provider: "
        f"{EMBEDDING_PROVIDER}"
    )

    print()

    embedding_provider = EmbeddingProvider(
        provider=EMBEDDING_PROVIDER
    )

    for index, song in enumerate(
        songs,
        start=1
    ):

        title = song["title"]

        print(
            f"[{index}/{len(songs)}] "
            f"Creating embedding: {title}"
        )

        description = (
            song.get("description", "")
            .strip()
        )

        if not description:
            print(
                "  Skipping — no description found."
            )
            continue

        embedding = (
            embedding_provider
            .create_embedding(description)
        )

        collection.upsert(
            ids=[str(index)],

            embeddings=[embedding],

            documents=[description],

            metadatas=[
                {
                    "title": title,
                    "themes": ", ".join(
                        song.get(
                            "themes",
                            []
                        )
                    )
                }
            ]
        )

    print()
    print(
        "Vector database created successfully."
    )

    print(
        f"Location: {VECTOR_DB_DIR}"
    )

    print(
        f"Vectors stored: "
        f"{collection.count()}"
    )


# --------------------------------------------------
# Main
# --------------------------------------------------

if __name__ == "__main__":
    create_vector_database()