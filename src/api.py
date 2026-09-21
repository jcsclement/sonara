from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from src.search_songs import (
    load_songs,
    search_songs,
    extract_themes_with_ai
)
from src.llm import LLM


app = FastAPI(title="Sonara API")


# Allow the React frontend to call the Python API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5174"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


songs = load_songs()
llm = LLM(provider="openai")


class SearchRequest(BaseModel):
    request: str


@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "songs": len(songs)
    }


@app.post("/api/search")
def search(request: SearchRequest):

    themes = extract_themes_with_ai(request.request, llm)

    results = search_songs(themes, songs)

    return {
        "request": request.request,
        "themes": themes,
        "songs": results[:4]
    }