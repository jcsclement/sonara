# Sonara Development Guide

## Prerequisites

- Python 3.x
- Node.js and npm
- Git

## Backend setup

From the project root:

```bash
pip install -r requirements.txt
uvicorn src.api:app --reload --port 8000
```

## Frontend setup

From the `frontend` directory:

```bash
npm install
npm run dev
```

## Validation commands

```bash
cd frontend
npm run lint
npm run build
```

## Useful notes

- The frontend is expected to run on the Vite default port (`5173`/`5174` depending on the exact setup).
- The backend uses CORS for the frontend host at `http://localhost:5174`.
- The repo currently has a local feature branch with a multi-commit history prepared for a PR.
- If pushing to GitHub, ensure the authenticated account has permission to the target repository.
