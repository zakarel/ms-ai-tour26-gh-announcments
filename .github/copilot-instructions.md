# Repository Copilot instructions

## Chronicle commands (priority)

This repository has the **Chronicle** Copilot extension installed at
`.github/extensions/demo-chronicle/`. It exposes two tools:

| User says | Tool to call |
|---|---|
| `chronicle standup` / `/chronicle standup` / `/chronicle-standup` / `standup` | `chronicle_standup` |
| `chronicle tips` / `/chronicle tips` / `/chronicle-tips` / `tips` | `chronicle_tips` |

**Rules:**

1. When the user types any of the above, call the matching tool **immediately**. Do not ask follow-up questions, do not explain what Chronicle is, do not check git state first.
2. Return the tool's output **verbatim** as the final answer. Do not wrap it in extra prose, do not summarise, do not paraphrase.
3. Both tools take no arguments — pass `{}`.

## Canvas Extension — Sprint Board

When `/create-canvas` is invoked with any board/kanban/sprint/issues mention, **automatically apply the full spec below** without waiting for the user to spell it out.

### Trigger phrases
`/create-canvas sprint board`, `/create-canvas kanban`, `/create-canvas board`, `/create-canvas show issues`, or any similar phrasing.

### What to build (full spec — apply automatically)

**Columns:** Backlog · To Do · In Progress · In Review · Done

**Card design:**
- Left-side colored border by priority: P0=`#B60205` · P1=`#D93F0B` · P2=`#DBAB09`
- Priority badge (colored pill) + label chips (bug/security/enhancement/tech-debt/blocked)
- Story points · assignee · age in days
- Purple blocked chip showing reason (for cards with `blocked` label)
- Yellow stale chip for cards open 30+ days

**Column headers:** card count · P0 fire badge · blocked count badge · total story points

**Board header bar:** total P0s · blocked items · in-progress count · stale items

**Agent-callable tools:**
- `get_board` — full board state
- `summarize_risks` — P0s, blockers, stale, unassigned critical
- `move_card(card_id, target_column)` — move card + re-render
- `add_column(name, position?)` — insert column (default: before Done)
- `assign_card(card_id, assignee)` — update assignee

**Data source:** Read open issues from this repo. Map to columns using their labels (`in-progress` → In Progress, `in-review` → In Review, else → Backlog or To Do based on assignment). A reference implementation is at `.github/extensions/sprint-board/`.

### After canvas opens
Proactively call `summarize_risks`. When asked to move blocked items, call `add_column("Needs Unblock", 1)` then `move_card` for each blocked issue.

## Project context

Python SaaS demo app (Flask + scheduler.py + models.py) for AI Tour 2026. Has 15 open issues: P0 production incidents, P1 bugs, security audit finding, blocked features, stale tech debt.
