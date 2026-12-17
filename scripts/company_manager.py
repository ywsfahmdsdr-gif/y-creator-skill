#!/usr/bin/env python3
"""Zero-dependency Python CLI for y-creator-skill (v2.1 Meta-Agent Factory + Global CEO Profile)."""

import argparse
import datetime
import json
import os
import sys
import uuid

DEFAULT_DIR = "company"
DEFAULT_PROFILE = os.path.join(os.path.expanduser("~"), ".y-creator", "user_profile.json")
SKILL_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOARD_TPL = os.path.join(SKILL_ROOT, "assets", "company_board.html")
ORG_TPL = os.path.join(SKILL_ROOT, "assets", "org.template.json")
PROFILE_TPL = os.path.join(SKILL_ROOT, "assets", "user_profile.template.json")


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_json(path: str, default):
    if not os.path.exists(path):
        return default
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path: str, data) -> None:
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def append_unique(lst: list, value: str) -> None:
    v = (value or "").strip()
    if v and v not in lst:
        lst.append(v)


def main() -> None:
    p = argparse.ArgumentParser(description="Manage an isolated AI Company + Global CEO Profile (y-creator-skill v2.1).")
    p.add_argument("--dir", default=DEFAULT_DIR, help="Company state directory")
    p.add_argument("--profile", default=DEFAULT_PROFILE, help="Global CEO user profile JSON path")
    sub = p.add_subparsers(dest="cmd", required=True)

    ini = sub.add_parser("init")
    ini.add_argument("--ceo", default="", help="Human CEO name (auto-reads global profile if omitted)")
    ini.add_argument("--company", default="", help="Company name")

    pi = sub.add_parser("profile-init")
    pi.add_argument("--ceo", required=True)
    pi.add_argument("--style", default="")

    pu = sub.add_parser("profile-update")
    pu.add_argument("--style", default="")
    pu.add_argument("--trait", action="append", default=[])
    pu.add_argument("--like", action="append", default=[])
    pu.add_argument("--dislike", action="append", default=[])
    pu.add_argument("--ui", action="append", default=[])
    pu.add_argument("--learning", action="append", default=[])

    sub.add_parser("profile-show")

    ag = sub.add_parser("add-agent")
    ag.add_argument("--id", required=True)
    ag.add_argument("--role", required=True)
    ag.add_argument("--dept", default="general")
    ag.add_argument("--budget", type=int, default=100000)
    ag.add_argument("--heartbeat", type=int, default=60)

    tk = sub.add_parser("add-ticket")
    tk.add_argument("--id", required=True)
    tk.add_argument("--title", required=True)
    tk.add_argument("--dept", required=True)
    tk.add_argument("--assignee", required=True)

    ck = sub.add_parser("checkout")
    ck.add_argument("--id", required=True)
    ck.add_argument("--agent", required=True)

    fd = sub.add_parser("post-feed")
    fd.add_argument("--agent", required=True)
    fd.add_argument("--note", required=True)
    fd.add_argument("--url", default="")

    ap = sub.add_parser("request-approval")
    ap.add_argument("--id", required=True)
    ap.add_argument("--action", required=True)
    ap.add_argument("--agent", required=True)

    sub.add_parser("export-html")
    sub.add_parser("status")
    args = p.parse_args()

    d = args.dir
    org_p = os.path.join(d, "org.json")
    tkt_p = os.path.join(d, "tickets.json")
    feed_p = os.path.join(d, "feed.json")
    app_p = os.path.join(d, "approvals.json")
    aud_p = os.path.join(d, "audit.json")

    if args.cmd == "profile-init":
        prof = load_json(args.profile, load_json(PROFILE_TPL, {}))
        prof["ceo_name"] = args.ceo
        if args.style:
            prof["communication_style"] = args.style
        prof["updated_at"] = utc_now()
        save_json(args.profile, prof)
        print(f"Saved global CEO profile for {args.ceo} -> {args.profile}")
    elif args.cmd == "profile-update":
        prof = load_json(args.profile, load_json(PROFILE_TPL, {}))
        if args.style:
            prof["communication_style"] = args.style
        for x in args.trait:
            append_unique(prof.setdefault("personality_traits", []), x)
        for x in args.like:
            append_unique(prof.setdefault("likes", []), x)
        for x in args.dislike:
            append_unique(prof.setdefault("dislikes", []), x)
        for x in args.ui:
            append_unique(prof.setdefault("ui_preferences", []), x)
        for x in args.learning:
            append_unique(prof.setdefault("project_learnings_summary", []), x)
        prof["updated_at"] = utc_now()
        save_json(args.profile, prof)
        print(f"Updated global CEO profile -> {args.profile}")
    elif args.cmd == "profile-show":
        prof = load_json(args.profile, load_json(PROFILE_TPL, {}))
        print(json.dumps(prof, indent=2, ensure_ascii=False))
    elif args.cmd == "init":
        prof = load_json(args.profile, {})
        ceo_name = args.ceo or prof.get("ceo_name", "")
        if not os.path.exists(org_p):
            tpl = load_json(ORG_TPL, {"company_name": "Custom AI Company", "agents": []})
            tpl["company_id"] = f"proj-{uuid.uuid4().hex[:8]}"
            tpl["isolation_mode"] = "strict_local_project"
            tpl["cross_project_messaging"] = False
            if ceo_name:
                tpl["board_ceo"] = ceo_name
            if args.company:
                tpl["company_name"] = args.company
            save_json(org_p, tpl)
        if args.ceo and not prof.get("ceo_name"):
            new_prof = load_json(PROFILE_TPL, {})
            new_prof["ceo_name"] = args.ceo
            new_prof["updated_at"] = utc_now()
            save_json(args.profile, new_prof)
        if not os.path.exists(tkt_p):
            save_json(tkt_p, {"tickets": []})
        if not os.path.exists(feed_p):
            save_json(feed_p, {"feed": []})
        if not os.path.exists(app_p):
            save_json(app_p, {"approvals": []})
        if not os.path.exists(aud_p):
            save_json(aud_p, {"events": [{"ts": utc_now(), "event": "company_initialized"}]})
        org = load_json(org_p, {})
        print(f"Initialized isolated AI Company ({org.get('company_id')}) for CEO '{org.get('board_ceo') or 'Unassigned'}' in {d}/")
    elif args.cmd == "add-agent":
        org = load_json(org_p, {"agents": []})
        agents = org.setdefault("agents", [])
        if any(a.get("id") == args.id for a in agents):
            print(f"ERROR: Agent {args.id} already exists.", file=sys.stderr)
            sys.exit(1)
        agents.append({
            "id": args.id,
            "tier": 2,
            "role": args.role,
            "dept": args.dept,
            "monthly_token_budget": args.budget,
            "tokens_used": 0,
            "heartbeat_seconds": args.heartbeat,
        })
        save_json(org_p, org)
        print(f"Added Tier-2 agent {args.id} ({args.role})")
    elif args.cmd == "add-ticket":
        data = load_json(tkt_p, {"tickets": []})
        if any(t["id"] == args.id for t in data["tickets"]):
            print(f"ERROR: Ticket {args.id} already exists.", file=sys.stderr)
            sys.exit(1)
        data["tickets"].append({
            "id": args.id,
            "title": args.title,
            "dept": args.dept,
            "assignee": args.assignee,
            "status": "open",
            "lock_owner": None,
            "updated_at": utc_now(),
        })
        save_json(tkt_p, data)
        print(f"Created ticket {args.id} -> {args.assignee}")
    elif args.cmd == "checkout":
        data = load_json(tkt_p, {"tickets": []})
        for t in data["tickets"]:
            if t["id"] == args.id:
                if t.get("lock_owner") and t["lock_owner"] != args.agent:
                    print(f"ERROR: Locked by {t['lock_owner']}", file=sys.stderr)
                    sys.exit(1)
                t["lock_owner"] = args.agent
                t["status"] = "in_progress"
                t["updated_at"] = utc_now()
                save_json(tkt_p, data)
                print(f"Checked out {args.id} to {args.agent}")
                return
        print(f"ERROR: Ticket {args.id} not found.", file=sys.stderr)
        sys.exit(1)
    elif args.cmd == "post-feed":
        data = load_json(feed_p, {"feed": []})
        data["feed"].append({"ts": utc_now(), "agent": args.agent, "note": args.note, "browsing_url": args.url})
        save_json(feed_p, data)
        print(f"Posted teammate update from {args.agent}")
    elif args.cmd == "request-approval":
        data = load_json(app_p, {"approvals": []})
        data["approvals"].append({
            "id": args.id,
            "action": args.action,
            "requested_by": args.agent,
            "status": "pending",
            "created_at": utc_now(),
        })
        save_json(app_p, data)
        print(f"Queued approval {args.id} for Board CEO.")
    elif args.cmd == "export-html":
        with open(BOARD_TPL, "r", encoding="utf-8") as f:
            tpl = f.read()
        bundle = {
            "org": load_json(org_p, {}),
            "tickets": load_json(tkt_p, {"tickets": []}),
            "feed": load_json(feed_p, {"feed": []}),
            "approvals": load_json(app_p, {"approvals": []}),
        }
        payload = json.dumps(bundle, ensure_ascii=False).replace("</", "<\\/")
        out_html = os.path.join(d, "board.html")
        os.makedirs(d, exist_ok=True)
        with open(out_html, "w", encoding="utf-8") as f:
            f.write(tpl.replace("/*__COMPANY_DATA_PLACEHOLDER__*/null", payload, 1))
        print(f"Exported interactive company board: {out_html}")
    elif args.cmd == "status":
        org = load_json(org_p, {})
        tickets = load_json(tkt_p, {"tickets": []}).get("tickets", [])
        feed = load_json(feed_p, {"feed": []}).get("feed", [])
        approvals = load_json(app_p, {"approvals": []}).get("approvals", [])
        print(json.dumps({
            "company_id": org.get("company_id", ""),
            "company": org.get("company_name", "Unknown"),
            "board_ceo": org.get("board_ceo", ""),
            "isolation_mode": org.get("isolation_mode", "strict_local_project"),
            "guardian_charter": bool(org.get("guardian_charter", {}).get("human_safety_first")),
            "tier1_meta_agents": len(org.get("core_meta_agents", [])),
            "tier2_agents": len(org.get("agents", [])),
            "tickets_total": len(tickets),
            "feed_updates": len(feed),
            "pending_approvals": sum(1 for a in approvals if a.get("status") == "pending"),
        }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
