from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from src.search_songs import (
    load_songs,
    load_available_themes,
    search_songs,
    extract_themes_with_ai
)

from src.search_similar import find_similar_songs

from src.llm import LLM


app = FastAPI(title="Sonara API")


# --------------------------------------------------
# CORS
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# Application data
# --------------------------------------------------

songs = load_songs()

available_themes = load_available_themes()

llm = LLM(provider="openai")


# --------------------------------------------------
# Request models
# --------------------------------------------------

class SearchRequest(BaseModel):
    request: str


class SimilarSongsRequest(BaseModel):
    song_title: str
    number_of_results: int = 4


# --------------------------------------------------
# Health
# --------------------------------------------------

@app.get("/api/health")
def health():

    return {
        "status": "ok",
        "songs": len(songs)
    }


# --------------------------------------------------
# Theme-based song search
# --------------------------------------------------

@app.post("/api/search")
def search(request: SearchRequest):

    themes = extract_themes_with_ai(
        request.request,
        llm,
        available_themes
    )

    results = search_songs(
        themes,
        songs
    )

    return {
        "request": request.request,
        "themes": themes,
        "songs": results[:4]
    }


# --------------------------------------------------
# Similar-song search
# --------------------------------------------------

@app.post("/api/similar")
def similar_songs(request: SimilarSongsRequest):

    source_song, similar_songs = find_similar_songs(
        request.song_title,
        request.number_of_results
    )

    if source_song is None:

        return {
            "song_title": request.song_title,
            "found": False,
            "source_song": None,
            "songs": []
        }

    return {
        "song_title": request.song_title,
        "found": True,
        "source_song": {
            "id": source_song["id"],
            "title": source_song["title"],
            "description": source_song["description"],
            "themes": source_song["themes"]
        },
        "songs": similar_songs
    }

# --------------------------------------------------
# api usage
# --------------------------------------------------
@app.get("/api/usage")
def usage():
    return llm.get_usage()