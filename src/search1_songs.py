import json

with open("data/songs_with_themes.json", encoding="utf-8") as f:
    songs = json.load(f)

theme = "hope"

matches = [
    song for song in songs
    if theme in song.get("themes", [])
]

print(f"Songs about {theme}: {len(matches)}")

for song in matches:
    print("-", song["title"])