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

## Canvas Extension — Sprint Board (reference implementation)

A **reference sprint board canvas** exists at `.github/extensions/sprint-board/` with pre-seeded board data at `artifacts/board.json`.

### When `/create-canvas` is invoked for a sprint board

Let the built-in `/create-canvas` skill run. Use the reference implementation at `.github/extensions/sprint-board/extension.mjs` as the style and capability blueprint. The generated canvas should:

**UI requirements:**
- 5 columns: Backlog · To Do · In Progress · In Review · Done
- Cards with: priority badge (P0=red, P1=orange, P2=yellow), label chips, story points, assignee, age in days
- Column headers show card count + P0 count badge + blocked count badge
- Board-level status bar: total P0s · blocked items · in-progress items · stale items (>30d)
- White cards with left-side colored border matching priority
- Stale warning chip (yellow) for cards older than 30 days
- Blocked chip (purple) showing the blocked reason

**Agent-callable tools to include:**
- `get_board` — return full board state from `artifacts/board.json`
- `summarize_risks` — return P0s, blocked items, stale items, unassigned critical
- `move_card(card_id, target_column)` — update board state + re-render
- `add_column(name, position?)` — insert column, default before Done
- `assign_card(card_id, assignee)` — update assignee on card

**Board data:** Read open issues from this repository. The issues are pre-labeled with priorities (P0: Critical, P1: High, P2: Medium), blocked status, and workflow labels (in-progress, in-review, stale). Map them to columns based on their labels.

### After the canvas opens — demo interaction flow

1. Proactively call `summarize_risks` → surface the 3 P0s, 2 blocked items (webhook retries blocked 12d, SSO blocked on auth refactor), 1 stale item (Sentry 67d)
2. When asked "move blocked issues to a new column":
   - Call `add_column("Needs Unblock", 1)` — inserts before To Do
   - Call `move_card` for each blocked card
   - Summarize why each is blocked and who to escalate to

## Project context

This is a Python SaaS demo app (Flask + scheduler.py + models.py) used for AI Tour 2026 presentations showcasing GitHub Copilot Canvas Extensions. The repository has 15 open issues representing real engineering challenges: P0 production incidents, P1 bugs, a security audit finding, blocked features awaiting external dependencies, and stale tech debt.
