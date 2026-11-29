# burn-down-funnel-public

An agent skill (a standard `SKILL.md` folder) for people with too many projects. It funnels everything into 5 -> 3 -> 1, cuts each project down to its kernel, and turns what's left into a short burn-down list. Every task has exactly one owner, and quick human tasks are capped at 5 minutes.

## Install
- **Claude.ai:** Customize > Skills > + > upload a ZIP of this folder. Build the ZIP with `python3 scripts/build_zip.py` from the repo root (it writes `dist/burn-down-funnel-public.zip`).
- **Claude Code:** copy this folder to `~/.claude/skills/burn-down-funnel-public/`.

## Customize
Edit the owner roster at the top of `SKILL.md` to match your own agents and tools.
