# AGENTS.md

## Project overview

Sonara is a local-first song discovery application with a Python backend and a React frontend. The goal is to help users find worship songs based on a natural-language query and a local corpus of song metadata.

## Core workflow

Use this loop for every change:

1. Feature definition
   - Update the relevant feature entry in `docs/features.md`.
   - Record scope, acceptance criteria, and dependency notes.
2. Development
   - Make the smallest implementation that satisfies the feature.
   - Keep changes focused and reviewable.
3. Validation
   - Run the relevant checks before claiming completion.
   - Record results in `docs/test.md`.
4. Progress update
   - Update `docs/progress.md` with the result, blockers, and next step.

## Required checks

Before completing a task, verify the relevant outcome with fresh evidence:

- frontend changes: run `npm run lint` and `npm run build` in the `frontend` folder
- backend changes: run the relevant API or unit-level validation, if available
- document all results in the test and progress files

## Repo conventions

- Keep documentation in `docs/`
- Keep feature work in short, reviewable commits
- Prefer simple, explicit file names and clear comments
- Do not add broad or unrelated changes

## PR expectations

- Use the GitHub PR template in `.github/PULL_REQUEST_TEMPLATE.md`
- Include feature summary, validation evidence, and notes
- Ensure the docs reflect the current state of the feature
