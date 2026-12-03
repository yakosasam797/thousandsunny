# Thousand Sunny

**Ten specialist perspectives. One shared product mission.**

An Agent Skill for researching, designing, building, and reviewing products as a coordinated crew. You lead as Roger; the crew brings product strategy, UX, visual design, engineering, and quality review to the same task. Project archives carry decisions and feedback into later sessions.

[Install](#install) | [Try it](#try-it) | [Crew](#the-crew) | [How it works](#how-it-works) | [Contribute](CONTRIBUTING.md)

## Install

From your project directory:

```sh
npx skills add https://github.com/yakosasam797/thousandsunny --skill thousand-sunny
```

Choose your agent in the installer, then start a new session. To inspect the available skill before installing:

```sh
npx skills add https://github.com/yakosasam797/thousandsunny --list
```

For manual installation, download the [v1.0.1 ZIP](Thousand-Sunny-v1.0.1.zip) and copy the complete `thousand-sunny` directory into your agent's supported skills directory. Keep its references, assets, and scripts together. See the [package guide](thousand-sunny/README.md) for local-path installation.

## Try it

| Goal | Example prompt |
| --- | --- |
| Understand a project | "Sunny, inspect this project and report what the crew understands, what is missing, and the next useful step. Do not edit product code." |
| Explore a design | "Sunny, help redesign the inventory screen. Zoro and Sanji, compare directions. Keep implementation on hold." |
| Challenge a plan | "Nami and Brook, stress-test this onboarding plan. Research what you can; ask me about the decisions that remain." |
| Build a scoped change | "Sunny, implement the approved empty state using our existing components. Verify the interaction and report the checks." |
| Resume work | "Sunny, read this project's archives and resume the current mission. Tell me what changed since the last checkpoint." |

Invoke `thousand-sunny` explicitly through your host's skill picker if it does not load automatically. Naming a role works within an established Sunny session.

## How it works

1. **Inspect:** read the relevant project, constraints, and existing decisions.
2. **Coordinate:** select the mission type and bring the crew's relevant expertise to it.
3. **Deliver:** research, design, implement, or review within your requested scope.
4. **Verify:** inspect actual artifacts and report evidence, failed checks, and limitations.
5. **Remember:** save meaningful decisions and progress to the project's `.sunny/` archives when writable.

All ten perspectives participate at major checkpoints. Small tasks use a compact crew check. A discussion stays a discussion until you request implementation.

## The crew

| Member | Responsibility |
| --- | --- |
| Luffy | Product vision, outcomes, and user value |
| Zoro | Visual design, hierarchy, and design systems |
| Sanji | Interaction, information architecture, and accessibility |
| Robin | Industry research and source quality |
| Nami | User research, scope, and practical tradeoffs |
| Usopp | Frontend implementation and visual fidelity |
| Chopper | Architecture, debugging, security, and tests |
| Jinbe | Coordination, strategy, and project memory |
| Brook | Usability, negative paths, and regression review |
| Franky | Design exploration, prototypes, and motion |

## Requirements and capabilities

| Capability | Requirement |
| --- | --- |
| Core crew workflow | An agent host that loads Agent Skills |
| Project memory | An authorized writable project directory |
| Archive helper | Python 3.8+; no third-party Python packages |
| Independent workers | A host with subagents and permission to use them |
| Web research, browser checks, design tools | Relevant tools available in your host |

Without subagents, the crew uses labeled perspectives from one model. Agreement between those perspectives is not independent validation. Installing the skill does not install external tools or train a model.

## Project memory

The optional archive helper runs locally. From this repository:

```sh
python thousand-sunny/scripts/sunny_archives.py init --project /path/to/project
python thousand-sunny/scripts/sunny_archives.py status --project /path/to/project
```

Archives belong to the target project, separate from the reusable installed skill. Roger's private archive is managed separately. Review records before sharing; credential detection is a heuristic. Writes assume a single writer and are atomic per file, not per batch. See [archive guidance](thousand-sunny/references/archives.md).

## Inside the package

```text
thousand-sunny/
|-- SKILL.md          # Discovery and shared operating contract
|-- agents/           # Host-facing skill metadata
|-- references/       # Ten playbooks and focused workflow guides
|-- assets/           # Record templates and example data
|-- scripts/          # Optional local archive helper
|-- tests/            # Storage tests and behavioral scenarios
```

- [Operating instructions](thousand-sunny/SKILL.md)
- [Source study](thousand-sunny/references/source-study.md): upstream patterns and Sunny adaptations
- [Validation scope](thousand-sunny/VALIDATION.md): what has and has not been verified
- [Changes](CHANGELOG.md) and [contribution guide](CONTRIBUTING.md)

## Development

```sh
python scripts/package.py
python -m unittest discover -s thousand-sunny/tests -p 'test_*.py' -v
python scripts/package.py --build
```

The first command checks package structure and local Markdown links. The last builds a reproducible, versioned ZIP from the skill directory. GitHub Actions runs structural checks and archive tests on Linux and Windows with Python 3.8 and 3.12. Behavioral quality and host-specific execution require [manual evaluation](thousand-sunny/tests/evaluation-scenarios.md).
