# Contributing

Keep changes focused on an observable improvement to the crew workflow or archive behavior. Describe the user request that motivates the change and the expected result.

## Where changes belong

- Shared activation and essential rules: `thousand-sunny/SKILL.md`.
- Domain-specific instructions: the relevant file in `thousand-sunny/references/`.
- Archive behavior: `thousand-sunny/scripts/sunny_archives.py`, with behavior tests.
- Installation and public examples: the root `README.md`.

Preserve the ten-role crew, Roger's decision authority, honest capability reporting, and separation of project data from installed instructions. Do not add mandatory external services or copy upstream instructions into the package.

## Verify a change

```sh
python scripts/package.py
python -m unittest discover -s thousand-sunny/tests -p 'test_*.py' -v
```

For changes to agent behavior, run applicable requests from `thousand-sunny/tests/evaluation-scenarios.md` in a supported host. Record the host, scenario, observed result, and unavailable capabilities. Passing storage tests alone does not validate crew behavior.

## Package a revision

Update the version in `thousand-sunny/SKILL.md`, the package guide, and changelog. Run `python scripts/package.py --build`, then point the root README to the new ZIP. Keep release archives out of the installed skill directory. Never include `.sunny/`, credentials, caches, or private project records.
