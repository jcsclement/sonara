# Features

This file tracks product and engineering features in an agentic development loop. Each feature should move through a lifecycle of:

1. definition
2. implementation
3. validation
4. progress update

## Feature template

Use the following structure for each new feature:

### Feature name
- Status: planned | in-progress | complete
- Owner: <name>
- Priority: high | medium | low
- Target milestone: <milestone>

### Problem
Describe the user, system, or workflow problem this feature solves.

### Desired outcome
Describe the expected behavior after the feature is complete.

### Scope
- In scope:
- Out of scope:

### Acceptance criteria
- [ ] Criterion 1
- [ ] Criterion 2
- [ ] Criterion 3

### Dependencies
List any required data, APIs, configuration, or other features.

### Notes
Document technical considerations, risks, or open questions.

---

## Current features

### Feature: Sonara song discovery MVP
- Status: in-progress
- Owner: project team
- Priority: high
- Target milestone: initial release

### Problem
Users need a reliable way to find worship songs based on a natural-language request, without manually browsing a large archive.

### Desired outcome
The app should accept a user prompt, identify up to four relevant catalog themes, search the song catalog for songs tagged with any of those themes, and return up to four matches.

### Scope
- In scope:
  - Python backend API
  - song theme extraction
  - local song search logic
  - React frontend browsing experience
- Out of scope:
  - cloud deployment
  - user authentication
  - advanced analytics

### Acceptance criteria
- [ ] A backend endpoint accepts user search requests.
- [ ] The system extracts themes from the request.
- [ ] Songs tagged with any extracted theme are eligible search matches.
- [ ] The API returns at most four matches in catalog order; results may therefore represent only a subset of the extracted themes.
- [ ] The frontend displays results in a usable UI.
- [ ] Frontend lint and build checks pass.

### Dependencies
- local song dataset
- Python backend runtime
- Vite + React frontend

### Notes
This project is currently structured as a prototype and should evolve with clear feature definition, local validation, and progress tracking before broader expansion.

Theme matching uses OR logic: a song is included when at least one extracted theme matches one of its catalog themes. The API takes the first four matches in catalog order, so the returned songs can appear concentrated around one theme even when several themes were extracted. The chat currently displays the extracted themes and song titles, but does not label which theme matched each result.
