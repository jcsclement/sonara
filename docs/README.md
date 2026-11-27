C:\repos\sonara\.venv\Scripts\python.exe# Sonara Documentation

This folder contains the project-level documentation for the Sonara application.

## Overview

Sonara is a music discovery app that helps users find worship songs based on themes and topics. The system combines:

- a Python backend API for searching and theme extraction
- a React + Vite frontend for browsing songs and chat-like interactions
- a curated dataset of songs and metadata used for matching and discovery

## Run the app locally

From the project root, prepare the Python environment and API key before starting the backend:

```powershell
# Create the virtual environment (first run only)
python -m venv .venv

# Activate it
.\.venv\Scripts\Activate.ps1

# Install the backend dependencies
python -m pip install openai chromadb fastapi python-docx

# Confirm the dependencies are available
python -c "import openai, chromadb, fastapi, docx; print('Dependencies OK')"

# Set your OpenAI API key for this PowerShell session
$env:OPENAI_API_KEY="YOUR_OPENAI_API_KEY"

# Check that the key is set without displaying its value
if ($env:OPENAI_API_KEY) { "OPENAI_API_KEY is set" } else { "OPENAI_API_KEY is not set" }
```

Replace `YOUR_OPENAI_API_KEY` with your key. Once the terminal prompt shows `(.venv) PS C:\repos\sonara\sonara\>`, start the backend from the project root:

```powershell
python -m uvicorn src.api:app --reload
```

With the backend running, view the available Sonara API endpoints at `http://127.0.0.1:8000/docs`. Check the backend health and loaded song count with:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/health
```

The health response should show `status: ok` and the number of loaded songs.

Keep the backend running. Open a second terminal, go to the `frontend` folder, and start the frontend:

```powershell
cd frontend
npm run dev
```

## Documentation map

- [architecture.md](architecture.md) — high-level system design and component boundaries
- [development.md](development.md) — local setup, commands, and workflow
- [features.md](features.md) — feature definition and acceptance criteria tracking
- [test.md](test.md) — validation checklist and test records
- [progress.md](progress.md) — development status log and update cadence
- [contributing.md](contributing.md) — contribution workflow and PR expectations
- [roadmap.md](roadmap.md) — near, medium, and long-term priorities

## High-level project structure

- `src/` — Python backend implementation
- `data/` — generated or processed song datasets
- `songs_set2/` — song document corpus
- `frontend/` — web client built with React and Vite

## Current status

This repo is a working prototype and is currently being prepared for a clean PR flow. The frontend lint and production build are both passing locally.
