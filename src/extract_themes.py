import json
from pathlib import Path
from openai import OpenAI


# Project folders
PROJECT_ROOT = Path(__file__).parent.parent
INPUT_FILE = PROJECT_ROOT / "data" / "songs.json"
OUTPUT_FILE = PROJECT_ROOT / "data" / "songs_with_themes.json"

client = OpenAI()


def extract_themes(title, words):
    prompt = f"""
Analyze the following song and identify its main themes.

Song title:
{title}

Song words:
{words}

Return 3 to 5 concise themes.

Examples:
- hope
- faith
- love
- gratitude
- perseverance
- worship
- joy
- loneliness
- healing
- friendship

Rules:
- Return only the themes.
- Use lowercase.
- Use short, standardized theme names.
- Do not explain your answer.
"""

    response = client.responses.create(
        model="gpt-5-mini",
        input=prompt
    )

    themes_text = response.output_text.strip()

    # Convert the model's response into a list
    themes = [
        theme.strip("- •").strip().lower()
        for theme in themes_text.splitlines()
        if theme.strip()
    ]

    return themes


def process_songs():
    # Load songs
    songs = json.loads(
        INPUT_FILE.read_text(encoding="utf-8")
    )

    enriched_songs = []

    for song in songs:
        print(f"Analyzing: {song['title']}")

        themes = extract_themes(
            song["title"],
            song["words"]
        )

        enriched_song = {
            **song,
            "themes": themes
        }

        enriched_songs.append(enriched_song)

        print(f"  Themes: {', '.join(themes)}")

    # Save enriched repository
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
    process_songs()