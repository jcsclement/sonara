import json
from pathlib import Path

from src.llm import LLM

PROJECT_ROOT = Path(__file__).parent.parent

INPUT_FILE = PROJECT_ROOT / "data" / "songs_with_themes.json"
OUTPUT_FILE = PROJECT_ROOT / "data" / "songs_with_descriptions.json"


def load_songs():
    return json.loads(
        INPUT_FILE.read_text(encoding="utf-8")
    )


def generate_description(song, llm):
    prompt = f"""
Read the following song and write a concise English description
of what the song is about.

Song title:
{song["title"]}

Song words:
{song["words"]}

Themes:
{", ".join(song.get("themes", []))}

Requirements:

- Write 2 to 3 sentences.
- Describe the meaning and subject of the song.
- Focus on the message, emotions, ideas, and spiritual concepts.
- Do not quote the song.
- Do not invent facts that are not supported by the words.
- Write in clear English.
- Return only the description.
"""

    return llm.generate(prompt).strip()


def generate_descriptions():
    songs = load_songs()
    llm = LLM(provider="openai")

    enriched_songs = []

    for index, song in enumerate(songs, start=1):
        print(
            f"[{index}/{len(songs)}] "
            f"Generating description: {song['title']}"
        )

        description = generate_description(song, llm)

        enriched_song = {
            **song,
            "description": description
        }

        enriched_songs.append(enriched_song)

        print(f"  {description}\n")

    OUTPUT_FILE.write_text(
        json.dumps(
            enriched_songs,
            ensure_ascii=False,
            indent=2
        ),
        encoding="utf-8"
    )

    print()
    print(f"Generated: {OUTPUT_FILE}")
    print(f"Songs processed: {len(enriched_songs)}")


if __name__ == "__main__":
    generate_descriptions()