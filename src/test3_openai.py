import json
from pathlib import Path
from openai import OpenAI

client = OpenAI()

# Load the song repository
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

    song_catalog = "\n".join(
        f"- {song['title']} — {song['artist']} "
        f"({song['language']}, {song['year']}) "
        f"Themes: {', '.join(song['themes'])}"
        for song in songs
    )

    prompt = f"""
You are Sonara, a song discovery agent.

Use ONLY the following song repository to answer the user's request.

SONG REPOSITORY:
{song_catalog}

USER REQUEST:
{user_input}

Return the most relevant songs from the repository.
"""

    response = client.responses.create(
        model="gpt-5-mini",
        input=prompt
    )

    print(f"\nSonara: {response.output_text}\n")