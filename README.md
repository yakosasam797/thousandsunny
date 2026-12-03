# Thousand Sunny

A portable Agent Skills package for product design, research, and engineering, built around Roger and ten specialist crew perspectives.

The crew helps frame problems, explore design directions, implement approved work, challenge decisions, and retain project context. It uses real subagents when the host supports them and labels single-model role perspectives accurately.

## Install

Install from this repository with the Skills CLI:

```sh
npx skills add https://github.com/Yakshithsaravu/thousandsunny --skill thousand-sunny
```

Select your agent in the installer and start a new session. Installation support depends on your host and CLI version. For manual installation, copy the entire [`thousand-sunny/`](thousand-sunny/) directory into your host's supported skills directory. Keep its references, assets, and scripts together.

## Start a mission

> Thousand Sunny, Roger here. Inspect this project and initialize the archives. All ten members, report your understanding and gaps. Do not modify product code yet.

> Sunny, let's discuss a redesign of the inventory screen. Zoro and Sanji, bring different perspectives; Robin and Nami, ground it in the actual user workflow; Brook, challenge it. No implementation until we've agreed on the direction.

## Meet the crew

| Member | Focus |
| --- | --- |
| Luffy | Product vision and outcomes |
| Zoro | Visual UI and design systems |
| Sanji | Interaction, information architecture, and accessibility |
| Robin | Industry and competitor research |
| Nami | User research, scope, and tradeoffs |
| Usopp | Frontend implementation and visual fidelity |
| Chopper | Architecture, debugging, security, and tests |
| Jinbe | Coordination, strategy, and project knowledge |
| Brook | Usability and regression review |
| Franky | Design exploration, prototypes, and motion |

## Project memory

The optional archive helper requires Python 3.8+ and no third-party packages. Run these commands from the repository root, replacing the project path with an authorized workspace:

```sh
python thousand-sunny/scripts/sunny_archives.py init --project /path/to/project
python thousand-sunny/scripts/sunny_archives.py status --project /path/to/project
```

Project records live in that workspace's `.sunny/` directory. Roger's private archive is intentionally managed separately. Review and redact records before sharing; the helper's credential detection is only a heuristic. Archive writes assume a single writer and are atomic per file, not across a batch.

## Repository guide

- [Skill instructions](thousand-sunny/SKILL.md): activation and operating contract.
- [Package guide](thousand-sunny/README.md): local installation and persistence details.
- [Specialist playbooks](thousand-sunny/references/): crew expertise and workflows.
- [Record templates](thousand-sunny/assets/record-templates.md): archive formats.
- [Behavioral scenarios](thousand-sunny/tests/evaluation-scenarios.md): manual host evaluation.
- [Validation notes](thousand-sunny/VALIDATION.md): verification scope and limitations.

## Development

Run the archive tests from the repository root:

```sh
python -m unittest discover -s thousand-sunny/tests -p 'test_*.py' -v
```

GitHub Actions runs this suite on Linux and Windows with Python 3.8 and 3.12. On Windows, the symlink test requires Developer Mode or permission to create symbolic links.

Version 1.0.0 is the supplied skill package version. The package contains operating instructions and local utilities; model-output quality, host installation, and independent multi-agent behavior require separate evaluation. No model training or benchmark superiority is claimed.
