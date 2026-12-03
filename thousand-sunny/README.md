# Thousand Sunny v1.0.0

**Roger + ten specialist crew members.** A portable Agent Skills package for collaborative product design, research and engineering. The character files are operational expertise playbooks, not model weight training. No external tool or service is required to load the core skill. Persistence requires an authorized writable location; actual subagents depend on the host.

## Install locally

Extract the ZIP. Keep the whole `thousand-sunny` folder together: the `SKILL.md` references files inside it. Install project-scoped using the Skills CLI from your working project (replace the path with the actual extracted folder):

```powershell
npx skills add "C:\path\to\thousand-sunny" --skill thousand-sunny
```

Choose your agent in the installer, then start a new session. Local-path support and discovery paths depend on your installed CLI/host. If CLI installation is unavailable, copy the full folder into your agent's supported skills directory or explicitly tell it to read `thousand-sunny/SKILL.md` in an accessible location. Do not copy only SKILL.md. The package has not been live-installed in Codex or Claude Code during this creation.

Once loaded, try:

> Thousand Sunny, Roger here. Inspect this project and initialize the archives. All ten members, report your understanding and gaps. Do not modify product code yet.

Then:

> Sunny, let's discuss a redesign of the inventory screen. Zoro and Sanji, bring different perspectives; Robin and Nami, ground it in the actual user workflow; Brook, challenge it. No implementation until we've agreed on the direction.

## Persistence

The installed skill stays reusable and immutable. The project-specific `.sunny/` folder is created in the authorized workspace. The optional Python helper initializes nine project stores, validates and writes record batches, and maintains a replaceable current mission checkpoint. Roger's U archive is private and intentionally excluded from the helper; configure a private file outside the repository or an explicitly ignored local folder. Do not sync it to other projects or remote repos without approval. The helper's credential heuristic is not a substitute for manual redaction; do not pass secrets to it. It assumes a single writer and does not provide cross-file atomic transactions.

```powershell
python "C:\path\to\thousand-sunny\scripts\sunny_archives.py" init --project .
python "C:\path\to\thousand-sunny\scripts\sunny_archives.py" status --project .
```

You do not need to run the example delta in your real project; it contains fictional example records. The agent should prepare its own factual delta and review private storage separately.

## Package structure

- `SKILL.md`: activation, crew operating rules, mission loop, final gates.
- `references/`: ten specialist playbooks plus collaboration, design, engineering, quality, research provenance, decision interview, archives and tool routing.
- `assets/`: reusable record templates and a sample structured delta.
- `scripts/`: dependency-free local archive helper (Python 3.8+).
- `tests/`: executable archive unit tests and a manual agent evaluation suite.

Optional integrations are routed only when appropriate and authorized; they are not vendored or installed by this package. See `references/source-study.md` for the five upstream skill analyses and supplemental sources. See `references/tool-routing.md` for roles and integration conditions.

## Verification

```sh
python -m unittest discover -s tests -p 'test_*.py' -v
```

This tests storage behavior, not the quality of model outputs. Use `tests/evaluation-scenarios.md` to validate actual crew behavior in your host. A skill does not force tool execution, independent model reasoning or cross-session recall by itself. It instructs the host to perform observable actions, and reports unavailable capabilities. No benchmark superiority or actual model training is claimed.
