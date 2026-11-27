# This one will resolve a user request to a theme using LLM and then search the song repository for matching songs.
import json
import re
from pathlib import Path
from src.llm import LLM


PROJECT_ROOT = Path(__file__).parent.parent
SONGS_FILE = PROJECT_ROOT / "data" / "songs_with_themes.json"




def load_songs():
    return json.loads(
        SONGS_FILE.read_text(encoding="utf-8")
    )


def is_exact_theme(request):
    """
    Check whether the user entered a simple theme directly.
    """

    simple_theme = re.fullmatch(
        r"[a-zA-Z][a-zA-Z\s-]*",
        request.strip()
    )

    if simple_theme:
        words = request.strip().split()

        # Single-word requests such as "hope", "resilience"
        return len(words) == 1

    return False


def extract_themes_with_ai(request, llm):
    """
    Convert a natural-language request into standardized themes
    that exist in the song repository.
    """

    prompt = f"""
You are helping search a song repository.

The user asked:
"{request}"

Identify up to 4 standardized themes that would be useful
for finding songs matching this request.

Return ONLY a JSON array of lowercase theme names.

Examples:

User: getting through hard times
Output: ["resilience", "perseverance", "hope"]

User: songs about trusting God
Output: ["faith", "trust", "hope"]

User: songs about being thankful
Output: ["gratitude", "thankfulness"]

Do not explain your answer.
"""

    response_text = llm.generate(prompt)

    try:
        themes = json.loads(response_text)
    except json.JSONDecodeError:
        print("Could not understand the AI response.")
        return []

    return [
        theme.lower().strip()
        for theme in themes
        if isinstance(theme, str)
    ]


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

    llm = LLM(provider="openai")

    print("🎵 Sonara")
    print(f"Repository: {len(songs)} songs")
    print("Type 'exit' to quit.\n")

    while True:

        request = input("You: ").strip()

        if request.lower() == "exit":
            break

        # Simple one-word theme → direct JSON lookup
        if is_exact_theme(request):

            themes = [request.lower().strip()]

        # Natural-language request → AI extracts themes
        else:

            print("\nSonara is interpreting your request...")

            themes = extract_themes_with_ai(request, llm)

            if not themes:
                print("Sonara: I couldn't identify a useful theme.\n")
                continue

        print(f"Sonara themes: {', '.join(themes)}")

        # Normal deterministic JSON lookup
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
            f"that may fit your request:\n"
        )

        for song in matches:

            print(f"🎵 {song['title']}")

            if song.get("artist"):
                print(f"   Artist: {song['artist']}")

            print()


if __name__ == "__main__":
    main()