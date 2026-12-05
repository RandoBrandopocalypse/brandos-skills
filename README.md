# brandos-skills

![status: experimental](https://img.shields.io/badge/status-experimental-orange)

Portable agent skills from BrandOS, the author's own agent toolkit. Each folder under `skills/` is a standard SKILL.md skill: plain Markdown instructions with YAML frontmatter, no code and no platform-specific tools. They work in Claude.ai, Claude Code, and other agents that load SKILL.md folders.

Part of **keymaker**, a small portfolio of checkable agent-safety tools (see the [RandoBrandopocalypse profile](https://github.com/RandoBrandopocalypse)).

## The loop these skills serve

1. **Expectation:** write down what you expect before you act.
2. **Primary check:** check it against real sources (`source-check`).
3. **Miss:** log where reality differed.
4. **Draft skill:** turn a repeatable miss into a drafted skill like the ones here, staged as a draft.
5. **Human approve:** a person approves the draft before anyone uses it.

## Skills

| Skill | What it does |
| :--- | :--- |
| [`burn-down-funnel-public`](skills/burn-down-funnel-public/README.md) | When you ask it to plan, prioritize, or triage, it funnels projects into 5 → 3 → 1, cuts each one to its kernel, and gives every task exactly one owner. |

## Install

- **Claude.ai:** run `python3 scripts/build_zip.py` (or download the ZIP from a release), then Customize > Skills > + > upload `dist/<skill>.zip`.
- **Claude Code:** copy the skill folder to `~/.claude/skills/<skill>/`.
- **Other agents:** copy the skill folder wherever your agent loads SKILL.md skills from.

## Checks

`python3 scripts/check_skills.py` lints each skill's frontmatter (`name` matches the folder, `description` present) and fails on any reference to a file that doesn't exist. `python3 -m unittest discover -s tests` runs it plus the content checks. CI runs both on Linux, macOS and Windows.

## Releasing

See [RELEASING.md](RELEASING.md). Releases are built locally or by CI; publishing one is a manual, human step.

## What this does NOT do

- Skills are instructions, not enforcement. Nothing here runs code on your accounts.
- It is not financial, tax or legal advice.

MIT licensed, see [LICENSE](LICENSE).
