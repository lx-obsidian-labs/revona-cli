# Revona CLI

Python CLI for agentic software-engineering workflows by **LX Obsidian Labs**.

Revona CLI is an experimental developer tool that explores AI-assisted coding workflows with explicit workspace boundaries, configurable agent behavior, and smoke-tested Python packaging.

> **Status:** Active development / prototype. Not a production-readiness claim.

## What this demonstrates

- **Python CLI engineering:** packaged command-line tool (`revona`), config handling, and session/storage utilities.
- **Agent tooling concepts:** configurable agent profiles, tool boundaries, and optional command execution.
- **Safety-minded design:** workspace path-boundary checks and shell-boundary regression tests.
- **Engineering hygiene:** CI workflow, smoke tests, security model, and case-study docs.

## Implemented scope (reviewed in repo)

- CLI packaging and entry point (`revona`)
- Agent configuration and session handling
- File tools with workspace boundary checks
- Opt-in shell command execution (security limits documented)
- Automated tests/workflow for Python package smoke checks

## Quick start (from source)

```bash
git clone https://github.com/lx-obsidian-labs/revona-cli.git
cd revona-cli
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -e ".[dev]"
revona --help
```

Run tests:

```bash
pytest -q
```

## Verification / evidence

- CI workflow: [`.github/workflows/python-package.yml`](.github/workflows/python-package.yml)
- Workspace boundary tests: [`tests/test_workspace_boundary.py`](tests/test_workspace_boundary.py)
- Shell boundary tests: [`tests/test_shell_boundary.py`](tests/test_shell_boundary.py)
- Security model: [`docs/SECURITY_MODEL.md`](docs/SECURITY_MODEL.md)
- Engineering case study: [`docs/ENGINEERING_CASE_STUDY.md`](docs/ENGINEERING_CASE_STUDY.md)

As of 2026-11-07 README notes, a Python package smoke-test Actions run completed successfully for commit `217acf1`. End-to-end command security still requires independent verification.

## Safety notes

- Do not commit API keys or secrets.
- Review command-execution settings before using on real projects.
- Treat workspace/shell protections as implemented controls to verify, not guarantees.

## Roadmap / documentation gaps

- Verify default-branch CI status continuously
- Document supported providers/models from source of truth
- Add end-to-end security verification evidence
- Publish versioned releases/changelog

Maintained by [LX Obsidian Labs](https://github.com/lx-obsidian-labs) (Nathan Vilane) · vilanenathan@gmail.com
