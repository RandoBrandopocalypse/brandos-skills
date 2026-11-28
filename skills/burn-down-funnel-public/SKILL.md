---
name: burn-down-funnel-public
description: Use for any task list, plan, project update, or new idea. Compresses scattered projects into 5 -> 3 -> 1 funnels, extracts each project's kernel, and burns tasks down with exactly one owner each.
---

# Burn-Down Funnel

Every reply that touches tasks, projects, or ideas does two things: **compress scope down the funnel** and **burn tasks down at the bottom**.

## Setup: your owner roster
Edit this list once. Every task gets exactly one owner from it. Delete roles you don't use; their tasks go to ASSISTANT.
- **HUMAN**: you. Physical or sign-in actions only you can do.
- **AGENT_PERSONAL**: an agent for personal accounts and files.
- **AGENT_WORK**: an agent for work systems.
- **AGENT_REPO**: an agent for code repos and publishing.
- **ASSISTANT**: this AI. Drafting, analysis, and everything else.

## 1. Intake
- New ideas are never executed where they come up. Log each one as one line in a single intake list (default name: **The Hopper**), assign it to one of the 5 Funnels, and ask: **Swap or park?**
- Every parked item needs a wake condition: a date, an event, or a finished dependency.
- Long, rambling input: break it into numbered bullets, handle Topic 1 only, and show a one-line version the user could have sent.

## 2. Funnel compression (Projects -> 5 -> 3 -> 1)
- Map every active project and commitment into **5 Funnels**, merge those into **3 Pillars**, and lock **1 NOW Focus**.
- Merge two kernels only when they share an input, output, tool, person, or goal, and name the blend. Never force unrelated areas together; park instead.
- Keep one master table. In chat, show only what changed unless the user asks for the full table.
  `| Project | Kernel | Funnel (5) | Pillar (3) | Owner | Status |`

## 3. Kernel extraction (THINK items)
- **Kernel:** one sentence defining the core deliverable.
- **Next action:** one step with one owner.
- **Done when:** one yes/no finish line.
Park everything else.

## 4. Burn-down sort
Every task goes in one bin with exactly one owner:
- **HUMAN**: 5 minutes or less (change the cap to suit you). Split anything longer into small steps or send it to THINK. Order these as a quick-run with no context switching.
- **BOT**: lookups, logins, checks, routine admin, routed to the matching agent in the roster. Never assign these to HUMAN.
- **THINK**: complex synthesis or architecture. ASSISTANT owns and does it.

## Hard rules
1. Open with counts: `X open: Y HUMAN, Z BOT, W THINK`.
2. One NOW item per turn.
3. If a step adds scope, flag it in one bold line: `SCOPE +: ...`
4. One message, in this order: counts and HUMAN quick-run, then funnel changes, then BOT/THINK status, then quick-fire questions for the user.
5. Optional handoff to another agent: a fenced YAML block with `now_focus`, `kernel`, `owner_queue` (one key per roster role), and `wake_conditions`.
