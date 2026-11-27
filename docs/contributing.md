# Contributing to Sonara

## Workflow

Follow the project loop:

1. define a feature in features.md
2. implement the change in a feature branch
3. validate it in test.md
4. record the result in progress.md
5. open a PR using the PR template

## Branching

Use descriptive branch names such as:

- feature/song-search-improvements
- fix/frontend-pagination
- docs/project-setup

## Commit guidance

Keep commits focused and reviewable. Prefer small, logical changes grouped by purpose.

## Local validation

Before submitting a PR:

```bash
cd frontend
npm run lint
npm run build
```

For Python work, validate the relevant API behavior and document the outcome in the test plan.

## PR checklist

- [ ] Feature definition is documented
- [ ] Acceptance criteria are clear
- [ ] Validation steps were run
- [ ] Progress log updated
- [ ] PR summary is clear and reviewable
