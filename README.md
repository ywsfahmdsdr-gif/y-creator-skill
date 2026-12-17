# y-creator-skill

A lightweight, language-agnostic skill that turns any idea into an isolated, self-learning **AI Company** using a **2-Tier Meta-Agent Factory ("Agents Building Agents")** and a **private global CEO Profile** (`~/.y-creator/user_profile.json`).

## How It Works

1. **Step 0 — Global CEO Profile & Per-Project Isolation:** On first run, asks for your CEO name and saves distilled personality/preferences in `~/.y-creator/user_profile.json` (never committed to GitHub). Every project gets its own isolated `company_id` so projects never cross-talk.
2. **Tier 1 — 4 Core Meta-Agents (Fixed Pipeline):** Read `SKILL.md` + your global CEO profile so they already know your style, then run in order:
   - `architect` -> designs `company/blueprint.json`
   - `agent_smith` -> generates custom Tier-2 project agents in `company/org.json`
   - `wirer_hud` -> wires LLM/RAG/heartbeat + exports a clean 4-tab Gaming HUD (`company/board.html`)
   - `guardian_qa` -> audits `guardian_charter`, sandbox rules, and runtime readiness
3. **Tier 2 — Living Project Agents:** Execute atomic tickets, share teammate memory (`feed.json`), learn into local RAG (`the-rag-skill`), and pause for CEO approval (`approvals.json`).

## Files

- `SKILL.md` — Full 2-Tier Meta-Agent instructions, global CEO profile rules, and Loyal Guardian Charter.
- `assets/user_profile.template.json` — Template for `~/.y-creator/user_profile.json`.
- `assets/org.template.json` — Portable company & Tier-1 Meta-Agent schema.
- `assets/company_board.html` — Clean 4-tab Gaming-HUD interactive board.
- `scripts/company_manager.py` & `scripts/company_manager.js` — Zero-dependency Python & JS/ESM helpers.
