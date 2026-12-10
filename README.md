# Revona CLI

Revona is a Python command-line engineering assistant with an interactive terminal interface, prompt-based commands, model selection, repository context, and optional tool execution. It is an alpha project; command availability does not imply production readiness.

## Requirements and installation

- Python 3.11 or later.
- An NVIDIA NIM API key for model requests.

From the repository root:

```bash
python -m pip install -e .
```

Set the API key in your shell before starting Revona. For PowerShell:

```powershell
$env:NVIDIA_API_KEY = "<your-key>"
```

For Bash:

```bash
export NVIDIA_API_KEY="<your-key>"
```

The CLI reads credentials from `NVIDIA_API_KEY`; it does not persist them in its local model configuration. Keep the key out of source control and logs.

## Start using Revona

```bash
revona --help
revona
```

Running `revona` without a subcommand opens the interactive terminal interface. The available one-shot commands are:

```bash
revona plan "Describe the change to plan"
revona run "Ask Revona to work on a task"
revona build "Describe a project to build"
```

`plan` generates a plan without execution. `run` executes a prompt. `build` presents a plan for approval before execution; the `--yes` option skips that approval prompt, so use it only when that behavior is intended.

Other commands include `revona config`, `revona models`, and `revona refresh`. Use `revona COMMAND --help` for command-specific options.

## Local state and command execution

Revona stores its model preference, session data, and model cache under `.agent/` in the current working directory. Do not commit generated session files or credentials.

Shell execution is disabled by default. Review [the security model](docs/SECURITY_MODEL.md) before enabling any tool permissions or running Revona against an untrusted repository.

The cockpit's system-health panel is not currently connected to build or test execution; unprovided measurements are shown as not measured or not run.

## Checks

Run the checked-in Python unit tests with:

```bash
python -m unittest discover -s tests
```

The tests cover selected package, workspace, session, and shell-execution boundaries. Passing tests do not certify every command path or production deployment.

## Repository map

- `agent/` — CLI, terminal interface, agent orchestration, tools, and local state.
- `tests/` — unit and boundary tests.
- `docs/` — security and engineering notes.
- `pyproject.toml` — package metadata and the `revona` console entry point.

**Maintainer:** [LX Obsidian Labs](https://github.com/lx-obsidian-labs)
