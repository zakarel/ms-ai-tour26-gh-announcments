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

## Sprint Board Canvas (Canvas Extension demo)

This repository also has a **Sprint Board** canvas extension at `.github/extensions/sprint-board/`.

When the user says anything like "open sprint board", "show me the board", "open the kanban", `/create-canvas sprint board`, or "what's blocking the team":

**Immediately open the sprint board canvas** and use these tools:

- `get_board` — retrieve full board state (always call first)
- `summarize_risks` — P0s, blockers, stale items, unassigned critical issues
- `move_card` — move a card between columns
- `add_column` — add a new column (e.g. "Needs Unblock")
- `assign_card` — assign a card to a team member
- `add_card` — add a new issue to the board

**Demo flow:**
1. Open canvas → it shows the full Kanban board with real-looking issues
2. Call `summarize_risks` proactively → surface P0s, blockers, stale items
3. When asked "move blocked issues to a new column":
   - Call `add_column` with name `"Needs Unblock"` at position 1
   - Call `move_card` for `issue-8` and `issue-9` → target `"Needs Unblock"`
   - Summarize why each item is blocked

## Project context

This is a Python SaaS demo app (Flask + scheduler.py + models.py) used for AI Tour 2026 presentations showcasing GitHub Copilot Canvas Extensions. The sprint board issues reflect real engineering challenges (P0 incidents, DST regressions, blocked platform dependencies, stale tech debt).
