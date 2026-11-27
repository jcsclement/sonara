# This module resolves a user request to themes using an LLM
# and then searches the song repository for matching songs.

import json
import re
from pathlib import Path

from src.llm import LLM


PROJECT_ROOT = Path(__file__).parent.parent

SONGS_FILE = PROJECT_ROOT / "data" / "songs_with_themes.json"
THEMES_FILE = PROJECT_ROOT / "data" / "available_themes.json"


def load_songs():
    return json.loads(
        SONGS_FILE.read_text(encoding="utf-8")
    )


def load_available_themes():
    return json.loads(
        THEMES_FILE.read_text(encoding="utf-8")
    )


def is_exact_theme(request):
    """
    Check whether the user entered a simple one-word theme directly.
    """

    simple_theme = re.fullmatch(
        r"[a-zA-Z][a-zA-Z\s-]*",
        request.strip()
    )

    if simple_theme:
        words = request.strip().split()

        return len(words) == 1

    return False


def extract_themes_with_ai(request, llm, available_themes):
    """
    Convert a natural-language request into standardized themes
    from the repository's controlled vocabulary.
    """

    theme_list = ", ".join(available_themes)

    prompt = f"""
You are helping search a song repository.

The user asked:
"{request}"

Your task is to identify up to 4 themes from the
AVAILABLE THEMES list that best represent the user's request.

AVAILABLE THEMES:
{theme_list}

IMPORTANT RULES:

1. Return ONLY themes that appear in the AVAILABLE THEMES list.
2. Do not invent new themes.
3. Do not create synonyms that are not in the list.
4. Do not modify theme names.
5. Use lowercase.
6. Return ONLY a JSON array.
7. If no themes are appropriate, return [].

Examples:

User: getting through hard times
Output: ["perseverance", "hope", "faith"]

User: songs about trusting God
Output: ["faith", "trust", "hope"]

User: songs about being thankful
Output: ["gratitude", "thanksgiving"]

User: songs about God's love
Output: ["love", "divine love", "grace"]

User: songs about courage
Output: ["courage", "empowerment", "faith"]

Do not explain your answer.
"""

    response_text = llm.generate(prompt)

    try:
        themes = json.loads(response_text)
    except json.JSONDecodeError:
        print("Could not understand the AI response.")
        return []

    # Final safety check:
    # Only allow themes that actually exist in the repository.
    available_set = {
        theme.lower().strip()
        for theme in available_themes
    }

    validated_themes = [
        theme.lower().strip()
        for theme in themes
        if isinstance(theme, str)
        and theme.lower().strip() in available_set
    ]

    return validated_themes


def search_songs(themes, songs):
    """
    Find songs whose themes match any of the requested themes.
    """

    matches = []

    for song in songs:

        song_themes = [
            theme.lower().strip()
            for theme in song.get("themes", [])
        ]

        if any(theme in song_themes for theme in themes):
            matches.append(song)

    return matches


def main():

    songs = load_songs()
    available_themes = load_available_themes()

    llm = LLM(provider="openai")

    print("🎵 Sonara")
    print(f"Repository: {len(songs)} songs")
    print(f"Available themes: {len(available_themes)}")
    print("Type 'exit' to quit.\n")

    while True:

        request = input("You: ").strip()

        if request.lower() == "exit":
            break

        # Simple one-word theme → direct JSON lookup
        if is_exact_theme(request):

            themes = [request.lower().strip()]

            # Make sure the requested theme actually exists.
            if themes[0] not in {
                theme.lower().strip()
                for theme in available_themes
            }:
                print(
                    f"Sonara: '{request}' is not a theme "
                    "in the repository.\n"
                )
                continue

        # Natural-language request → AI extracts themes
        else:

            print("\nSonara is interpreting your request...")

            themes = extract_themes_with_ai(
                request,
                llm,
                available_themes
            )

            if not themes:
                print(
                    "Sonara: I couldn't identify a useful theme.\n"
                )
                continue

        print(f"Sonara themes: {', '.join(themes)}")

        # Deterministic repository lookup
        matches = search_songs(themes, songs)

        # Maximum 4 songs
        matches = matches[:4]

        if not matches:

            print(
                f"Sonara: No songs found for themes: "
                f"{', '.join(themes)}\n"
            )

            continue

        print(
            f"\nSonara: Here are {len(matches)} songs "
            "that may fit your request:\n"
        )

        for song in matches:

            print(f"🎵 {song['title']}")

            if song.get("artist"):
                print(f"   Artist: {song['artist']}")

            print()


if __name__ == "__main__":
    main()