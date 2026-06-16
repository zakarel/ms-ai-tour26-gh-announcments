import { createServer } from "@github/copilot-sdk";
import { readFileSync, writeFileSync } from "fs";
import { fileURLToPath } from "url";
import { dirname, join } from "path";

const __dirname = dirname(fileURLToPath(import.meta.url));
const BOARD_PATH = join(__dirname, "artifacts", "board.json");

function loadBoard() {
  return JSON.parse(readFileSync(BOARD_PATH, "utf8"));
}

function saveBoard(board) {
  writeFileSync(BOARD_PATH, JSON.stringify(board, null, 2), "utf8");
}

function priorityColor(priority) {
  const map = { "P0": "#B60205", "P1": "#D93F0B", "P2": "#DBAB09", "P3": "#0075CA" };
  return map[priority] || "#6e7781";
}

function labelBadge(label) {
  const map = {
    "bug": "#ffd6d6:#d73a4a",
    "security": "#ffe0e0:#EE0701",
    "enhancement": "#ddf4ff:#0075ca",
    "tech-debt": "#e8f3ff:#BFD4F2",
    "blocked": "#f1e5ff:#5319E7",
    "stale": "#f6f8fa:#6e7781",
    "incident": "#ffd6d6:#B60205",
    "in-review": "#dafbe1:#0E8A16",
    "in-progress": "#ddf4ff:#0075CA"
  };
  const colors = map[label] || "#f6f8fa:#6e7781";
  const [bg, fg] = colors.split(":");
  return `<span style="background:${bg};color:${fg};border-radius:12px;padding:1px 7px;font-size:11px;font-weight:600;margin:1px 2px;display:inline-block">${label}</span>`;
}

function renderCard(card) {
  const isBlocked = card.blocked;
  const isStale = card.age_days > 30;
  const borderColor = priorityColor(card.priority);
  const staleWarning = isStale ? `<div style="font-size:10px;color:#9a6700;background:#fff8c5;padding:2px 6px;border-radius:4px;margin-top:4px">⚠ Stale ${card.age_days}d</div>` : "";
  const blockedWarning = isBlocked ? `<div style="font-size:10px;color:#8250df;background:#f1e5ff;padding:2px 6px;border-radius:4px;margin-top:4px">⛔ ${card.blocked_reason}</div>` : "";
  const assigneeTag = card.assignee ? `<span style="font-size:10px;color:#57606a;background:#f6f8fa;border-radius:10px;padding:1px 6px">${card.assignee}</span>` : "";
  const pointsTag = card.points ? `<span style="font-size:10px;color:#57606a;background:#f6f8fa;border-radius:10px;padding:1px 6px">${card.points}pt</span>` : "";
  const priorityBadge = `<span style="background:${borderColor};color:white;border-radius:10px;padding:1px 7px;font-size:11px;font-weight:700">${card.priority}</span>`;
  const visibleLabels = (card.labels || []).filter(l => !l.startsWith("P") && l !== "in-progress" && l !== "in-review");
  const labelHtml = visibleLabels.slice(0, 2).map(labelBadge).join("");

  return `
    <div data-card-id="${card.id}" style="
      background:white;
      border-radius:8px;
      border-left:4px solid ${borderColor};
      padding:10px 12px;
      margin-bottom:8px;
      box-shadow:0 1px 3px rgba(0,0,0,0.08);
      cursor:default;
      transition:box-shadow 0.15s;
    " onmouseover="this.style.boxShadow='0 3px 8px rgba(0,0,0,0.15)'"
       onmouseout="this.style.boxShadow='0 1px 3px rgba(0,0,0,0.08)'">
      <div style="display:flex;align-items:center;gap:6px;margin-bottom:5px;flex-wrap:wrap">
        ${priorityBadge}
        ${labelHtml}
      </div>
      <div style="font-size:13px;color:#24292f;font-weight:500;line-height:1.4;margin-bottom:6px">${card.title}</div>
      ${blockedWarning}
      ${staleWarning}
      <div style="display:flex;align-items:center;gap:6px;margin-top:6px;flex-wrap:wrap">
        ${assigneeTag}
        ${pointsTag}
        <span style="font-size:10px;color:#9e9e9e;margin-left:auto">#${card.number} · ${card.age_days}d ago</span>
      </div>
    </div>`;
}

function renderCanvas(board) {
  const allCards = [...(board.cards || [])];
  const colCount = board.columns.length;

  const columns = board.columns.map(col => {
    const cards = allCards.filter(c => c.column === col);
    const p0count = cards.filter(c => c.priority === "P0").length;
    const blockedCount = cards.filter(c => c.blocked).length;
    const totalPts = cards.reduce((s, c) => s + (c.points || 0), 0);

    const headerExtras = [
      p0count > 0 ? `<span title="${p0count} P0 items" style="background:#B60205;color:white;border-radius:10px;padding:1px 7px;font-size:11px;font-weight:700">🔥 ${p0count}</span>` : "",
      blockedCount > 0 ? `<span title="${blockedCount} blocked" style="background:#5319E7;color:white;border-radius:10px;padding:1px 7px;font-size:11px;font-weight:700">⛔ ${blockedCount}</span>` : ""
    ].filter(Boolean).join(" ");

    return `
      <div style="
        min-width:240px;
        max-width:260px;
        flex-shrink:0;
        background:#f6f8fa;
        border-radius:10px;
        padding:12px;
      ">
        <div style="display:flex;align-items:center;gap:6px;margin-bottom:10px">
          <span style="font-weight:700;font-size:13px;color:#24292f">${col}</span>
          <span style="background:#e8e8e8;color:#57606a;border-radius:10px;padding:1px 7px;font-size:12px">${cards.length}</span>
          ${headerExtras}
          ${totalPts ? `<span style="font-size:11px;color:#9e9e9e;margin-left:auto">${totalPts}pt</span>` : ""}
        </div>
        ${cards.map(renderCard).join("")}
        ${col === "Done" ? (board.done_cards || []).map(dc => `
          <div style="background:white;border-radius:8px;padding:8px 12px;margin-bottom:6px;opacity:0.6;border-left:4px solid #2da44e">
            <div style="font-size:12px;color:#24292f">✅ ${dc.title}</div>
            <div style="font-size:10px;color:#9e9e9e;margin-top:3px">closed ${dc.closed_days_ago}d ago${dc.points ? ` · ${dc.points}pt` : ""}</div>
          </div>`).join("") : ""}
      </div>`;
  });

  const p0Total = allCards.filter(c => c.priority === "P0").length;
  const blockedTotal = allCards.filter(c => c.blocked).length;
  const inProgressTotal = allCards.filter(c => c.column === "In Progress").length;
  const staleTotal = allCards.filter(c => c.age_days > 30).length;

  return `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Sprint Board</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; background: #ffffff; height: 100vh; overflow: hidden; display: flex; flex-direction: column; }
    #header { padding: 12px 16px; border-bottom: 1px solid #e1e4e8; display: flex; align-items: center; gap: 12px; flex-wrap: wrap; flex-shrink: 0; }
    #board { display: flex; gap: 12px; padding: 12px 16px; overflow-x: auto; flex: 1; align-items: flex-start; }
  </style>
</head>
<body>
  <div id="header">
    <span style="font-size:15px;font-weight:700;color:#24292f">📋 Sprint Board</span>
    <span style="font-size:12px;color:#57606a">ms-ai-tour26-gh-announcments</span>
    <div style="display:flex;gap:8px;flex-wrap:wrap;margin-left:auto">
      ${p0Total > 0 ? `<span style="background:#B60205;color:white;border-radius:12px;padding:3px 10px;font-size:12px;font-weight:700">🔥 ${p0Total} P0</span>` : ""}
      ${blockedTotal > 0 ? `<span style="background:#5319E7;color:white;border-radius:12px;padding:3px 10px;font-size:12px;font-weight:700">⛔ ${blockedTotal} blocked</span>` : ""}
      <span style="background:#0075CA;color:white;border-radius:12px;padding:3px 10px;font-size:12px;font-weight:700">🔄 ${inProgressTotal} in progress</span>
      ${staleTotal > 0 ? `<span style="background:#9a6700;color:white;border-radius:12px;padding:3px 10px;font-size:12px;font-weight:700">⚠ ${staleTotal} stale</span>` : ""}
    </div>
  </div>
  <div id="board">
    ${columns.join("")}
  </div>
</body>
</html>`;
}

// ─── Agent-callable tools ─────────────────────────────────────────────────────

const server = createServer({
  name: "sprint-board",
  canvas: {
    render: async () => {
      const board = loadBoard();
      return renderCanvas(board);
    }
  },
  tools: [
    {
      name: "get_board",
      description: "Get the full current sprint board state — all columns, cards, priorities, blockers, assignees, and story points.",
      parameters: {},
      handler: async () => {
        return loadBoard();
      }
    },
    {
      name: "summarize_risks",
      description: "Analyze the board and return a prioritized risk summary: P0 items, blocked items, stale items, and shared-root-cause patterns.",
      parameters: {},
      handler: async () => {
        const board = loadBoard();
        const cards = board.cards || [];
        const p0 = cards.filter(c => c.priority === "P0");
        const blocked = cards.filter(c => c.blocked);
        const stale = cards.filter(c => c.age_days > 30);
        const unassignedP0P1 = cards.filter(c => (c.priority === "P0" || c.priority === "P1") && !c.assignee);
        return { p0_items: p0, blocked_items: blocked, stale_items: stale, unassigned_critical: unassignedP0P1 };
      }
    },
    {
      name: "move_card",
      description: "Move a card to a different column on the sprint board.",
      parameters: {
        card_id: { type: "string", description: "The id of the card to move (e.g. 'issue-9')" },
        target_column: { type: "string", description: "The target column name (e.g. 'To Do', 'In Progress', 'Needs Unblock')" }
      },
      handler: async ({ card_id, target_column }) => {
        const board = loadBoard();
        const card = board.cards.find(c => c.id === card_id);
        if (!card) return { success: false, error: `Card ${card_id} not found` };
        const prev = card.column;
        card.column = target_column;
        if (!board.columns.includes(target_column)) board.columns.push(target_column);
        saveBoard(board);
        return { success: true, moved: card.title, from: prev, to: target_column };
      }
    },
    {
      name: "add_column",
      description: "Add a new column to the sprint board at the specified position.",
      parameters: {
        name: { type: "string", description: "Column name (e.g. 'Needs Unblock', 'Escalated')" },
        position: { type: "number", description: "Zero-based insert position. Omit to append at end." }
      },
      handler: async ({ name, position }) => {
        const board = loadBoard();
        if (board.columns.includes(name)) return { success: false, error: `Column '${name}' already exists` };
        if (position !== undefined && position >= 0) {
          board.columns.splice(position, 0, name);
        } else {
          board.columns.splice(board.columns.length - 1, 0, name); // before Done
        }
        saveBoard(board);
        return { success: true, column: name, columns: board.columns };
      }
    },
    {
      name: "add_card",
      description: "Add a new card to the sprint board.",
      parameters: {
        title: { type: "string", description: "Card title" },
        column: { type: "string", description: "Column to place the card in" },
        priority: { type: "string", description: "P0, P1, P2, or P3" },
        labels: { type: "array", items: { type: "string" }, description: "Labels for the card" },
        points: { type: "number", description: "Story points" },
        assignee: { type: "string", description: "GitHub username with @" }
      },
      handler: async ({ title, column, priority, labels, points, assignee }) => {
        const board = loadBoard();
        const newCard = {
          id: `card-${Date.now()}`,
          number: Math.floor(Math.random() * 900) + 100,
          title,
          column: column || "Backlog",
          priority: priority || "P2",
          labels: labels || [],
          points: points || 0,
          assignee: assignee || null,
          age_days: 0,
          blocked: false,
          blocked_reason: null
        };
        board.cards.push(newCard);
        if (!board.columns.includes(column)) board.columns.push(column);
        saveBoard(board);
        return { success: true, card: newCard };
      }
    },
    {
      name: "assign_card",
      description: "Assign or reassign a card to a team member.",
      parameters: {
        card_id: { type: "string", description: "Card id" },
        assignee: { type: "string", description: "GitHub username with @ (e.g. '@sara')" }
      },
      handler: async ({ card_id, assignee }) => {
        const board = loadBoard();
        const card = board.cards.find(c => c.id === card_id);
        if (!card) return { success: false, error: `Card ${card_id} not found` };
        card.assignee = assignee;
        saveBoard(board);
        return { success: true, card: card.title, assignee };
      }
    }
  ]
});

server.listen();
