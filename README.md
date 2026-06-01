# PatchPilot

PatchPilot is a tiny open-source CLI for OSS maintainers. It turns an issue, failing test log, or stack trace into a compact maintainer brief:

- likely root-cause area
- files to inspect first
- minimal patch plan
- follow-up test ideas

It is intentionally small and dependency-light so it can serve as a useful Codex-friendly starter project for maintainers who want a practical workflow before any bigger automation layer.

## Features

- `patchpilot analyze` — summarize an issue or failure log
- `patchpilot plan` — convert analysis into a tiny repair checklist
- `patchpilot emit` — print a markdown maintainer brief

## Example

```bash
python -m patchpilot analyze "tests fail with TypeError in src/api.py when parsing empty payload"
```

## Why this repo exists

Small projects often need help with the boring middle of bug triage: reading logs, narrowing scope, and drafting a minimal next step. PatchPilot is a lightweight example of a real OSS tool that can be extended with Codex CLI or any other code assistant.

## Development

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
pytest
```
