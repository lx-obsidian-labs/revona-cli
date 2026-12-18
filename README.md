# Revona CLI

**Developer automation project | LX Obsidian Labs**

Revona CLI explores AI-assisted developer workflows, local project tooling and controlled automation from a command-line interface.

**Development stage:** Active development; not represented as production-ready.  
**Latest inspected CI evidence (2026-12-18):** [Python package smoke test #25](https://github.com/lx-obsidian-labs/revona-cli/actions/runs/42397248284) completed successfully for commit `8d88851e19835627f48af76421652f78f24611c8`. This is evidence for that workflow run, not a security certification or proof of safe arbitrary command execution.  
**Implemented scope under review:** CLI packaging, agent configuration, session storage, file tools and opt-in command execution.  
**Next milestone:** Validate tool authorization, filesystem boundaries and shell execution end to end on the current default branch.

Development stage and engineering quality are separate assessments. Unimplemented roadmap features are not defects; weaknesses in implemented security boundaries remain relevant. See the [portfolio evaluation standard](https://github.com/lx-obsidian-labs/lx-obsidian-labs/blob/main/PORTFOLIO_EVALUATION.md).

> **Security notice:** The documented security model is experimental and does not provide a hardened sandbox. Treat shell execution as powerful local code execution. Do not run untrusted agent instructions or expose sensitive workspaces to the tool.

## Engineering areas

- Command-line interface design and developer experience
- Agent orchestration and automation workflows
- Integration boundaries, configuration and error handling
- Filesystem workspace boundaries and explicit tool authorization
- Regression testing and operational reliability

These areas describe the implementation under review, not a claim that every boundary is production-hardened.

## Getting started

1. Clone the repository.
2. Inspect the root project manifest and documentation to identify the actual runtime and supported commands.
3. Review configuration examples before entering credentials.
4. Do not commit API keys or other secrets.
5. Run only the installation and test commands confirmed by the source.
6. Review [SECURITY_MODEL.md](docs/SECURITY_MODEL.md) before enabling command execution.

## Documentation roadmap

- [ ] Verify supported operating systems and runtime requirements
- [ ] Provide verified installation and first-run examples
- [ ] Document commands with reproducible terminal output
- [ ] Describe agent architecture and provider integrations
- [ ] Add explicit threat model and security acceptance criteria
- [ ] Publish versioned releases and a changelog
- [ ] Add license and third-party attribution after review

## Evidence and security

- [Python test workflow](.github/workflows/python-package.yml)
- [Workspace boundary regression tests](tests/test_workspace_boundary.py)
- [Shell execution boundary tests](tests/test_shell_boundary.py)
- [Security model and limitations](docs/SECURITY_MODEL.md)
- [Engineering case study](docs/ENGINEERING_CASE_STUDY.md)

A passing CI run validates only the checks it executes. End-to-end security, hostile-input handling and safe operation on untrusted repositories still require dedicated testing.

## Engineering portfolio

Maintained by **LX Obsidian Labs**, founded by Nathan Vilane.

[Portfolio](https://github.com/lx-obsidian-labs) · [Contact](mailto:vilanenathan@gmail.com)
