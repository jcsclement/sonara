# Test Plan

This file defines the validation loop for feature development. The intended flow is:

feature -> development -> test -> update progress

## Validation rules

Every feature should be validated before it is considered complete.

- run the relevant lint or validation check
- verify the affected behavior end-to-end
- document the result in `progress.md`
- confirm the feature meets its acceptance criteria

## Current test checklist

### Frontend checks
- [x] `npm run lint` passes
- [x] `npm run build` passes

### Backend checks
- [ ] confirm API health endpoint responds successfully
- [ ] confirm search endpoint returns expected results for sample prompts
- [ ] verify frontend can call backend successfully during local development

## Suggested test template

### Test: <feature-name>
- Status: passed | failed | blocked
- Date: <date>
- Command(s): <command list>
- Result: <summary>
- Notes: <observations, blockers, follow-up tasks>

---

## Example validation record

### Test: Sonara song discovery MVP
- Status: passed
- Date: 2026-09-21
- Command(s):
  - `cd frontend && npm run lint`
  - `cd frontend && npm run build`
- Result: Frontend lint found 0 warnings and 0 errors, and the Vite production build succeeded.
- Notes: Core frontend validation passed locally. Additional end-to-end backend API smoke tests should still be added.
