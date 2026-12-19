# Contributing to nexora-n8n-blueprints

Thanks for taking the time to contribute. This project is small and opinionated; focused, well-explained changes are the easiest to review.

## Before you start

- Open an issue first for anything beyond a typo or a small fix, so we can agree on the approach (scope of this repo: workflow JSON, docs, diagrams).
- Keep pull requests small and single-purpose.
- Do not include secrets, real customer data, personal phone numbers or internal hostnames in code, tests, fixtures or screenshots.

## Development setup

```bash
git clone https://github.com/srdanielalmeida/nexora-n8n-blueprints.git
cd nexora-n8n-blueprints
# no runtime — workflows are JSON files imported into n8n
```

## Run the checks

```bash
python tools/check_blueprints.py
```

## Commit style

[Conventional Commits](https://www.conventionalcommits.org/): `feat:`, `fix:`, `docs:`, `test:`, `chore:`, `refactor:`.

## Pull request checklist

- [ ] The change is described in the PR and linked to an issue (`Fixes #123`).
- [ ] Checks above pass locally.
- [ ] Docs / README updated when behaviour changes.
- [ ] If an AI assistant helped, say so in the PR description and make sure you can explain every line.

By contributing you agree that your contributions are licensed under the MIT License of this repository.
