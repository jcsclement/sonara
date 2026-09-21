import json
import re
from pathlib import Path


PROJECT_ROOT = Path(__file__).parent.parent
SONGS_FILE = PROJECT_ROOT / "data" / "songs_with_themes.json"


def load_songs():
    return json.loads(
        SONGS_FILE.read_text(encoding="utf-8")
    )


def extract_theme(request):
    """
    Extract the theme from simple requests such as:
    'hope'
    'songs about hope'
    'give me songs about hope'
    'give me 4 songs about hope'
    """

    request = request.lower().strip()

    # Remove common request words
    request = re.sub(
        r"\b(give me|find me|find|show me|songs?|about|4|three|four)\b",
        " ",
        request
    )

    # Clean up extra spaces
    theme = " ".join(request.split())

    return theme


def search_songs(theme, songs):
    matches = []

    for song in songs:
        themes = [
            t.lower().strip()
            for t in song.get("themes", [])
        ]

        if theme in themes:
            matches.append(song)

    return matches


def main():

    songs = load_songs()

    print("🎵 Sonara")
    print(f"Repository: {len(songs)} songs")
    print("Type 'exit' to quit.\n")

    while True:

        request = input("You: ").strip()

        if request.lower() == "exit":
            break

        theme = extract_theme(request)

        matches = search_songs(theme, songs)

        if not matches:
            print(f"\nSonara: No songs found for theme '{theme}'.\n")
            continue

        # Return maximum 4 songs
        matches = matches[:4]

        print(f"\nSonara: Here are {len(matches)} songs about {theme}:\n")

        for song in matches:
            print(f"🎵 {song['title']}")

            if song.get("artist"):
                print(f"   Artist: {song['artist']}")

            print()


if __name__ == "__main__":
    main()