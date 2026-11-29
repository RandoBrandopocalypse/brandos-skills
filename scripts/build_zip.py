#!/usr/bin/env python3
"""Build one upload-ready ZIP per skill folder: dist/<skill>.zip containing <skill>/SKILL.md etc.

Deterministic (sorted entries, fixed timestamps, LF-only text) so the same tree gives the same bytes.
Usage: python3 scripts/build_zip.py [--out DIR]
"""
import argparse
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXED_TIME = (2026, 1, 1, 0, 0, 0)
SKIP = {"__pycache__", ".DS_Store"}


def build(skill_dir: Path, out_dir: Path) -> Path:
    if not (skill_dir / "SKILL.md").is_file():
        raise FileNotFoundError(f"{skill_dir} has no SKILL.md")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / f"{skill_dir.name}.zip"
    files = sorted(p for p in skill_dir.rglob("*") if p.is_file() and not (SKIP & set(p.parts)))
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in files:
            arc = f"{skill_dir.name}/{f.relative_to(skill_dir).as_posix()}"
            info = zipfile.ZipInfo(arc, FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            data = f.read_bytes()
            if f.suffix in {".md", ".txt", ".yaml", ".yml", ".json"}:
                data = data.replace(b"\r\n", b"\n")
            zf.writestr(info, data)
    return target


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default=str(ROOT / "dist"))
    a = ap.parse_args(argv)
    skills = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    if not skills:
        print("no skills found", file=sys.stderr)
        return 1
    for s in skills:
        print(f"wrote {build(s, Path(a.out))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
