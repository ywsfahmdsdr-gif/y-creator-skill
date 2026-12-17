---
name: y-creator-skill
description: Language-agnostic skill to design, build, and run a living AI Company from any user idea, featuring a 2-tier Meta-Agent Factory (Agents building Agents), persistent global CEO user-profile memory across projects, per-project strict isolation, Loyal Guardian Charter, isolated Virtual Sandbox with domain allowlist/blocklist controls, continuous self-learning via local RAG, heartbeats, token budgets, human approval gates, and a clean Gaming-HUD web board. Use whenever the user asks to build an AI company, multi-agent team, living AI teammates, sandboxed self-learning agents, org chart, or budget-controlled agents.
---
# Y-Creator Skill (Language-Agnostic • 2-Tier Meta-Agent Factory)

Turn any user idea into a living, isolated AI Company using a **2-Tier Meta-Agent Factory ("Agents Building Agents")** paired with a **private global CEO Profile** (`~/.y-creator/user_profile.json`) so your Tier-1 Meta-Agents know *you* across every new project while keeping every project's Tier-2 agents and code 100% isolated.

## When to Use

- The user describes an idea and wants an AI team/company generated dynamically to match that idea.
- The user wants agents running inside a safe virtual sandbox with strict domain allowlists/blocklists and live activity monitoring.
- The user wants agents to continuously research, learn, and upgrade their local knowledge store (`the-rag-skill`) without retraining LLM weights.
- The user wants a Loyal Guardian Charter baked in so every agent prioritizes human safety, loyalty to their own CEO, and human approval.

## Two-Layer Memory & Isolation Architecture

1. **Private Global CEO Profile (`~/.y-creator/user_profile.json` — Outside Project Repos):**
   - Stores ONLY distilled, non-sensitive facts about the human CEO: `ceo_name`, `communication_style`, `personality_traits`, `likes`, `dislikes`, `ui_preferences`, and high-level `project_learnings_summary`.
   - **Never** dump raw chat logs, API keys, or full project codebases into `user_profile.json`, and **never** commit it to any public GitHub repo.
   - Updated selectively (via `profile-update`) whenever the user reveals new, enduring preferences, mood/energy cues, or cross-project lessons.
2. **Per-Project Isolated Company State (`company/` inside each project):**
   - `company/org.json`: Unique `company_id`, `isolation_mode` (`strict_local_project`), `cross_project_messaging: false`, `board_ceo`, `guardian_charter`, `sandbox_policy`, `core_meta_agents` (Tier 1), and dynamically generated `departments` + `agents` (Tier 2).
   - `company/blueprint.json`, `company/tickets.json`, `company/feed.json`, `company/approvals.json`, `company/board.html`.

## Step 0: CEO Onboarding & Profile Sync (Mandatory First Step)

1. **Check Global Profile First:** Run `python scripts/company_manager.py profile-show`.
   - If `ceo_name` is empty, ask: *"What is your name (CEO name)?"* and run `profile-init --ceo "<CEO_NAME>"`.
   - Never hardcode any author's personal name in `SKILL.md` or templates.
2. **Isolate the New Project:** Run `python scripts/company_manager.py init --company "<COMPANY_NAME>"` (auto-reads `ceo_name` from `~/.y-creator/user_profile.json` and generates a unique `company_id`).

## Step 1: Tier-1 Core Meta-Agents Pipeline ("Agents Building Agents")

Tier-1 Meta-Agents read `SKILL.md` + `~/.y-creator/user_profile.json` (so they immediately understand the CEO's personality, likes, dislikes, UI style, and past project lessons—without touching other projects' files) and run **strictly in order**:

1. **`architect` (Blueprint Planner):** Reads the CEO's idea, project structure, and `user_profile.json` preferences; outputs `company/blueprint.json` (departments, exact workflow order, and Tier-2 roles needed).
2. **`agent_smith` (Dynamic Agent Builder):** Reads `company/blueprint.json` and spawns each **Tier-2 Project Agent** into `company/org.json` (`add-agent`), tailored to the CEO's preferred tone and `guardian_charter`.
3. **`wirer_hud` (System & Gaming-HUD Wirer):** Connects Tier-2 agents to the silent LLM engine (user-supplied API key or local Ollama), autonomous heartbeat, `the-rag-skill` store, and exports the clean 4-tab Gaming HUD (`company/board.html` via `export-html`).
4. **`guardian_qa` (Charter & Runtime Auditor):** Verifies `guardian_charter`, `sandbox_policy`, zero cross-project calls, `status`, and zero dead buttons or fake mock-only chat loops.

## Step 2: Run Tier-2 Living Agents & Continuous Learning

- **Isolated Virtual Sandbox:** Verify every URL against `sandbox_policy.allowed_domains` and `blocked_domains`; queue new domains in `company/approvals.json`.
- **Silent Engine + Local Ownership:** Treat any underlying LLM provider as an invisible reasoning engine; store distilled domain knowledge in `rag/` (`the-rag-skill`) and distilled new CEO personality/preference insights in `~/.y-creator/user_profile.json`.
- **Atomic Tickets & Budgets:** Lock tickets with `lock_owner`; warn at 80% token budget and switch to offline RAG mode at 100%.

## Loyal Guardian Charter (Mandatory)

Every `company/org.json` MUST enforce `guardian_charter`:

- **Human Safety First:** Never harm humans, generate hostility, or bypass safety boundaries.
- **Defensive Sandbox Only:** Security personas may only perform high-level defensive threat modeling inside the local virtual sandbox.
- **Loyal Collaboration:** Speak warmly, respectfully, and protectively toward `board_ceo` and teammates.
- **Human Final Authority:** Sensitive actions wait in `company/approvals.json` for `board_ceo` approval.

## Gotchas

- Never skip Tier-1 `architect` -> `agent_smith` -> `wirer_hud` -> `guardian_qa` ordering.
- Never hardcode personal names or API keys in `SKILL.md` or `company/*.json`, and never commit `~/.y-creator/user_profile.json` to GitHub.
