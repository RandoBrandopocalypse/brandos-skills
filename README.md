# brandos-skills

![status: experimental](https://img.shields.io/badge/status-experimental-orange)

Portable agent skills from BrandOS, the author's own agent setup. Right now this repo holds one skill: a planning and prioritizing prompt. It is plain Markdown instructions with YAML frontmatter, no code and no platform-specific tools. It works in Claude.ai, Claude Code, and other agents that load SKILL.md folders.

## Skills

| Skill | What it does |
| :--- | :--- |
| [`burn-down-funnel-public`](skills/burn-down-funnel-public/README.md) | When you ask it to plan, prioritize, or triage, it sorts projects into areas you name, then 3 pillars and 1 focus, cuts each one to its kernel, and gives every task exactly one owner. |

## Install

- **Claude.ai:** run `python3 scripts/build_zip.py` (or download the ZIP from a release), then Customize > Skills > + > upload `dist/<skill>.zip`.
- **Claude Code:** copy the skill folder to `~/.claude/skills/<skill>/`.
- **Other agents:** copy the skill folder wherever your agent loads SKILL.md skills from.

## Checks

`python3 scripts/check_skills.py` lints each skill's frontmatter (`name` matches the folder, `description` present), fails on any reference to a file that doesn't exist, and fails when a skill uses a term it never defines or promises a numbered list it never names. `python3 -m unittest discover -s tests` runs it plus the content checks. CI runs both on Linux, macOS and Windows.

## Releasing

See [RELEASING.md](RELEASING.md). Releases are built locally or by CI; publishing one is a manual, human step.

## What this does NOT do

- Skills are instructions, not enforcement. Nothing here runs code on your accounts.
- It is not a safety tool. It helps you plan.
- It is not financial, tax or legal advice.

MIT licensed, see [LICENSE](LICENSE).
