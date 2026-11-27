from pathlib import Path

import chromadb


# --------------------------------------------------
# Project paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).parent.parent

VECTOR_DB_DIR = (
    PROJECT_ROOT
    / "data"
    / "vector_db"
)


# --------------------------------------------------
# Configuration
# --------------------------------------------------

DEFAULT_RESULTS = 4


# --------------------------------------------------
# ChromaDB
# --------------------------------------------------

chroma_client = chromadb.PersistentClient(
    path=str(VECTOR_DB_DIR)
)

collection = chroma_client.get_collection(
    name="songs"
)


# --------------------------------------------------
# Find song by title
# --------------------------------------------------

def find_song_by_title(title):
    """
    Find a song using a case-insensitive title match.
    """

    results = collection.get(
        include=[
            "documents",
            "metadatas",
            "embeddings"
        ]
    )

    requested_title = title.strip().lower()

    for index, song_id in enumerate(
        results["ids"]
    ):

        metadata = results["metadatas"][index]

        song_title = metadata["title"]

        if (
            song_title.strip().lower()
            == requested_title
        ):

            return {
                "id": song_id,
                "title": song_title,
                "description": (
                    results["documents"][index]
                ),
                "themes": metadata.get(
                    "themes",
                    ""
                ),
                "embedding": (
                    results["embeddings"][index]
                )
            }

    return None


# --------------------------------------------------
# Find similar songs
# --------------------------------------------------

def find_similar_songs(
    title,
    number_of_results=DEFAULT_RESULTS
):

    source_song = find_song_by_title(title)

    if source_song is None:
        return None, []

    results = collection.query(
        query_embeddings=[
            source_song["embedding"]
        ],
        n_results=number_of_results + 1
    )

    similar_songs = []

    for index, song_id in enumerate(
        results["ids"][0]
    ):

        # Don't return the source song itself
        if song_id == source_song["id"]:
            continue

        metadata = (
            results["metadatas"][0][index]
        )

        similar_songs.append(
            {
                "id": song_id,
                "title": metadata["title"],
                "description": (
                    results["documents"][0][index]
                ),
                "themes": metadata.get(
                    "themes",
                    ""
                ),
                "distance": (
                    results["distances"][0][index]
                )
            }
        )

        if len(similar_songs) >= number_of_results:
            break

    return source_song, similar_songs


# --------------------------------------------------
# Interactive search
# --------------------------------------------------

def main():

    print()
    print("🎵 Sonara — Similar Song Search")
    print("=" * 50)

    print(
        f"Songs in vector database: "
        f"{collection.count()}"
    )

    print(
        "Similarity is calculated from "
        "stored song-description embeddings."
    )

    print("Type 'exit' to quit.")
    print()

    while True:

        title = input(
            "Enter song title: "
        ).strip()

        if title.lower() == "exit":
            break

        if not title:

            print(
                "Please enter a song title.\n"
            )

            continue

        source_song, similar_songs = (
            find_similar_songs(title)
        )

        if source_song is None:

            print()
            print(
                f"Song not found: {title}"
            )
            print()

            continue

        print()

        print(
            f"Source song: "
            f"{source_song['title']}"
        )

        print(
            f"Description: "
            f"{source_song['description']}"
        )

        print()

        print("Similar songs:")
        print("-" * 50)

        for index, song in enumerate(
            similar_songs,
            start=1
        ):

            print(
                f"{index}. {song['title']}"
            )

            print(
                f"   Distance: "
                f"{song['distance']:.4f}"
            )

            print(
                f"   Themes: "
                f"{song['themes']}"
            )

            print()

    print("Goodbye!")


if __name__ == "__main__":
    main()