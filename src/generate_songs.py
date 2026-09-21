import json
from pathlib import Path
from docx import Document


# Project folders
PROJECT_ROOT = Path(__file__).parent.parent
SONGS_FOLDER = PROJECT_ROOT / "data" / "songs"
OUTPUT_FILE = PROJECT_ROOT / "data" / "songs.json"


def read_docx(file_path):
    """Read all text from a Word document."""
    document = Document(file_path)

    paragraphs = []

    for paragraph in document.paragraphs:
        text = paragraph.text.strip()

        if text:
            paragraphs.append(text)

    return "\n".join(paragraphs)


def generate_song_repository():
    songs = []

    # Find all Word documents in the songs folder
    for song_file in sorted(SONGS_FOLDER.glob("*.docx")):

        # File name becomes the song title
        title = song_file.stem

        # Word document contents become the song words
        words = read_docx(song_file)

        if not words:
            print(f"Skipping empty file: {song_file.name}")
            continue

        song = {
            "title": title,
            "words": words
        }

        songs.append(song)

        print(f"Added: {title}")

    # Make sure data folder exists
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    # Write songs.json
    OUTPUT_FILE.write_text(
        json.dumps(songs, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    print()
    print(f"Generated: {OUTPUT_FILE}")
    print(f"Songs added: {len(songs)}")


if __name__ == "__main__":
    generate_song_repository()