import json
from pathlib import Path
from openai import OpenAI

client = OpenAI()

# Load song repository
songs_file = Path(__file__).parent.parent / "data" / "songs.json"

with open(songs_file, "r", encoding="utf-8") as f:
    songs = json.load(f)

print("🎵 Sonara is ready!")
print(f"📚 Loaded {len(songs)} songs.")
print("Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    # Ask the LLM to identify the requested theme
    response = client.responses.create(
        model="gpt-5-mini",
        input=f"""
Identify the main song theme requested by the user.

User request:
{user_input}

Return ONLY the theme in lowercase.
For example:
hope
gratitude
love
faith
"""
    )

    requested_theme = response.output_text.strip().lower()

    # Search our repository
    matches = [
        song for song in songs
        if requested_theme in [theme.lower() for theme in song["themes"]]
    ]

    if not matches:
        print(f"\nSonara: I couldn't find songs matching '{requested_theme}' in the repository.\n")
        continue

    print(f"\nSonara: I found {len(matches)} song(s) about {requested_theme}:\n")

    for song in matches:
        print(
            f"- {song['title']} — {song['artist']} "
            f"({song['language']}, {song['year']})"
        )

    print()