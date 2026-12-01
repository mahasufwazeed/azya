# Azya
An independent 14-role software development team, available as a Python CLI or a workspace skill. MIT licensed; Python 3.10+, no runtime dependencies.

## Install
Clone or extract the source, then run `pipx install .` (or `python -m pip install .` in an activated virtual environment). Run `azya team` to list all roles.

## In your coding assistant
From the target project, run **one** of `azya install-skill codex`, `azya install-skill claude`, or `azya install-skill antigravity`. Reopen the project in that host and ask: *Use Azya's Architect and QA roles to review my feature plan.* The host uses its existing model and permissions; Azya does not access host credentials. Codex and Antigravity share `.agents/skills/azya`; Claude Code uses `.claude/skills/azya`. Remove that skill folder to uninstall. Locally customized skills are not overwritten.

## Standalone multi-model mode
Configure `AZYA_API_KEY` in your environment, then run `azya run "Build a private task tracker"`. Each full run sends the brief and selected handoffs in 14 sequential, potentially billable requests. Default endpoint: `https://api.openai.com/v1`. Override `AZYA_BASE_URL` for another OpenAI-compatible endpoint; loopback servers need no key. Use `AZYA_MODEL` for a global default or e.g. `AZYA_MODEL_BACKEND` for a specific role.

Review the numbered Markdown handoffs in `azya-runs/<run-id>/` or set `--out`. These are proposals, not executed tests, applied patches or deployments. A failure leaves completed handoffs intact. Do not put secrets in briefs.

## Development
Run `python -m unittest -v` from this directory. The tests inject a deterministic response function and do not use a paid API.
