# Sonara Architecture

## Summary

Sonara has a simple layered architecture:

1. Frontend UI
2. FastAPI backend
3. Song search and theme extraction services
4. Local song dataset and metadata

## Frontend

The frontend lives under `frontend/` and is built with React and Vite.

Key behaviors:
- loads song data from a JSON file
- paginates song results
- allows selecting a song
- renders a chat panel and related songs panel

## Backend

The backend lives under `src/` and exposes a FastAPI application.

Main API endpoints:
- `GET /api/health` — checks whether the service is available
- `POST /api/search` — finds songs based on user input using theme extraction and search logic

The API currently uses CORS configuration to allow the frontend at `http://localhost:5174`.

## Search flow

The search workflow is roughly:

1. User submits a prompt or query
2. The API extracts themes using an LLM
3. Matching logic compares themes against the local song catalog
4. Relevant songs are returned to the frontend

## Data model

The app relies on a local song catalog (`data/songs.json` and related structures), plus a larger corpus under `songs_set2/` and generated metadata under `data/`.

## Potential future improvements

- isolate configuration values into environment settings
- add tests for the search pipeline
- separate service logic from API wiring
- add persistence and analytics for usage patterns
- move generated dataset files into a more explicit pipeline folder
