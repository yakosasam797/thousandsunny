# Package validation

## v1.0.1 - local checks on 2026-12-03

- Skill-creator frontmatter validator: passed.
- `python scripts/package.py`: discovery fields, ten specialist playbooks, and local Markdown links passed.
- `npx --yes skills add . --list`: Skills CLI discovered exactly one skill, `thousand-sunny`, with the updated description. This lists the package without installing it.
- `python -m unittest discover -s thousand-sunny/tests -p 'test_*.py' -v`: all 10 archive tests passed, including the symlink guard.
- `python scripts/package.py --build`: built the v1.0.1 ZIP with the complete skill directory and checked ZIP integrity. Caches and project archives are excluded.

## Limits

- Full crew behavior in Codex, Claude Code, or another host has not been evaluated for this release. Use [evaluation scenarios](tests/evaluation-scenarios.md).
- Display metadata has been provided for supporting hosts; UI presentation has not been inspected.
- External optional skills and live services have not been installed or exercised.
- No model training or multi-agent performance benchmark has been performed.
- CI is configured for Linux and Windows with Python 3.8 and 3.12; local results do not establish remote CI results.
