"""Validate the distributable skill and optionally build a reproducible ZIP."""
import argparse
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "thousand-sunny"


def validate():
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter")
    header = text.split("---", 2)[1]
    if not re.search(r"^name: thousand-sunny$", header, re.M):
        raise ValueError("Skill name must match its directory")
    if not re.search(r"^description: .+", header, re.M):
        raise ValueError("Missing discovery description")
    version = re.search(r'version: "(\d+\.\d+\.\d+)"', header)
    if not version:
        raise ValueError("Missing semantic package version")
    for name in ("luffy", "zoro", "sanji", "robin", "nami", "usopp",
                 "chopper", "jinbe", "brook", "franky"):
        if not (SKILL / "references" / (name + ".md")).is_file():
            raise ValueError("Missing crew playbook: " + name)
    for doc in [ROOT / "README.md"] + list(SKILL.rglob("*.md")):
        content = doc.read_text(encoding="utf-8")
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", content):
            if "://" in target or target.startswith("#"):
                continue
            target = target.split("#", 1)[0]
            resolved = (doc.parent / target).resolve()
            # The release archive is created after this validation pass.
            if resolved == ROOT / ("Thousand-Sunny-v" + version[1] + ".zip"):
                continue
            if not resolved.exists():
                raise ValueError("Broken link in {}: {}".format(doc.relative_to(ROOT), target))
    print("PASS: discovery fields, crew playbooks, and local Markdown links")
    return version[1]


def build(version):
    destination = ROOT / ("Thousand-Sunny-v" + version + ".zip")
    count = 0
    with zipfile.ZipFile(str(destination), "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(SKILL.rglob("*")):
            if not path.is_file() or any(part in ("__pycache__", ".sunny", ".git")
                                         for part in path.relative_to(SKILL).parts):
                continue
            if path.suffix in (".pyc", ".pyo"):
                continue
            info = zipfile.ZipInfo(path.relative_to(ROOT).as_posix(), (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())
            count += 1
    with zipfile.ZipFile(str(destination)) as archive:
        if archive.testzip() is not None:
            raise ValueError("Release archive integrity check failed")
    print("Built {} ({} files)".format(destination.name, count))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="Build a versioned skill ZIP")
    args = parser.parse_args()
    release = validate()
    if args.build:
        build(release)
