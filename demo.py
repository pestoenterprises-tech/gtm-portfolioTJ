#!/usr/bin/env python3
"""See the whole system work, end to end, in one command.

Traces one fictional account (Varnholt Fluid Power) through every step of the
outbound flow, using the files in examples/ and the agents' sample outputs.
Shows what each agent produced, where a human approved, and how the CRM is
protected. No API key, no network, no installs. Python 3.10+.

    python3 demo.py            # print everything
    python3 demo.py --pause    # stop at each human checkpoint
"""

from __future__ import annotations

import argparse
import os
import re
import sys
import textwrap
from collections import Counter

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "agents", "04-crm-and-reporting"))
import reconcile as rc  # noqa: E402

ACCOUNT = "A01"
OWNER = "founding_ae"
PAUSE = False


def path(*parts: str) -> str:
    return os.path.join(ROOT, *parts)


def read(*parts: str) -> str:
    with open(path(*parts), encoding="utf-8") as f:
        return f.read()


def section(text: str, start: str, end: str) -> str:
    """Text between two headings, with markdown quote marks and bold removed."""
    body = text.split(start, 1)[1].split(end, 1)[0]
    lines = [re.sub(r"^>\s?", "", line).replace("**", "") for line in body.strip().splitlines()]
    return "\n".join(lines).strip()


def wrap(text: str, indent: str = "  ", rest: str | None = None) -> str:
    """Wrap each line; rest is the indent for continuation lines (default: same as indent)."""
    rest = indent if rest is None else rest
    return "\n".join(textwrap.fill(p, 88, initial_indent=indent, subsequent_indent=rest) if p else ""
                     for p in text.splitlines())


def step(number: int, title: str, who: str) -> None:
    print("\n" + "=" * 90)
    print(f"STEP {number}. {title}   [{who}]")
    print("=" * 90)


def checkpoint(decision: str, why: str) -> None:
    print(f"\n  >>> HUMAN CHECKPOINT: {decision}")
    print(wrap(f"Why here: {why}", "      "))
    if PAUSE:
        try:
            input("      (press Enter to continue) ")
        except EOFError:
            print()


def today_target(today: str, target: str) -> None:
    print(wrap(f"Today: {today}", "  - ", "    "))
    print(wrap(f"Target: {target}", "  - ", "    "))


def main(argv: list[str] | None = None) -> int:
    global PAUSE
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pause", action="store_true", help="stop at each human checkpoint")
    PAUSE = parser.parse_args(argv).pause

    accounts = rc.load_csv(path("examples", "accounts.csv"))
    contacts = rc.load_csv(path("examples", "contacts.csv"))
    crm = rc.load_csv(path("examples", "crm.csv"))
    export = rc.load_csv(path("examples", "enrichment-export.csv"))
    suppression = rc.load_csv(path("examples", "suppression.csv"))
    calls = rc.load_csv(path("examples", "call-log.csv"))
    acct = next(a for a in accounts if a["account_id"] == ACCOUNT)

    print("SUPPA PLATFORM OUTBOUND SYSTEM: END-TO-END DEMO")
    print("Fictional company, accounts, and people. One account traced through every step.")
    print(f"Account: {acct['company']} ({ACCOUNT}), {acct['segment']}, {acct['employees_est']} employees")

    # 1. Account research
    step(1, "Account research", "Agent 1")
    print("  The agent screened a batch of 8 accounts against the ICP. Every one had a tool")
    print("  label of 'high fit' or 'medium fit'. The label is a first screen, never a verdict:\n")
    for a in accounts:
        score = f"{a['score_of_14']}/14" if a["score_of_14"] else "n/a"
        print(f"    {a['company']:<34} label: {a['tool_label']:<11} score: {score:<6} -> {a['human_verdict']}")
    print(f"\n  {acct['company']}: score {acct['score_of_14']}/14, confidence {acct['confidence']}, use case {acct['use_case']}")
    print(wrap(f"Reason to believe: {acct['reason_to_believe']}"))
    print(wrap(f"Sources: {acct['sources']}"))
    checkpoint("approve / pause / reject each account. Varnholt: APPROVED.",
               "a wrong account wastes every step after it.")
    today_target("Claude or Codex web search; results go into the named account list (a spreadsheet).",
                 "also pulls structured facts from Clay, ZoomInfo, Apollo, Exa, or Parallel.")

    # 2. Contact sourcing
    step(2, "Contact sourcing", "Agent 2 + human")
    print("  Sales Navigator profiles at the account were reviewed against responsibilities, not titles:\n")
    for c in (c for c in contacts if c["account_id"] == ACCOUNT):
        reason = f" ({c['rejection_reason']})" if c["rejection_reason"] else ""
        print(f"    {c['full_name']:<16} {c['current_title']:<26} -> {c['human_decision'].upper()}{reason}")
        print(wrap(c["selection_reason"], "        "))
    checkpoint("approve contacts once, before enrichment. Approval = adding them to the Sales Navigator lead list.",
               "enrichment costs money per contact, and a bad contact costs sending reputation. "
               "Glen Hatterly would have been the top pick by title, but has left the company.")
    today_target("paste profiles into the agent; export the lead list to the enrichment tool.",
                 "agent pulls candidates from connected providers; enrichment runs by API.")

    # 3. Enrichment and CRM load
    step(3, "Enrichment, then into the CRM", "enrichment tool + Agent 4 (reconcile.py)")
    approved = rc.approved_from_sourcing(contacts)
    merged, issues = rc.reconcile(crm, export, approved, default_owner=OWNER)
    print(f"  Waterfall enrichment returned {len(export)} rows for {len({rc.person_key(r) for r in export})} unique people.")
    print("  reconcile.py merged them into the working CRM. What it caught:\n")
    for i in issues:
        print(f"    [{i.kind}] {i.person}: {i.detail}")
    blockers = rc.outreach_blockers(merged, suppression, OWNER)
    print(f"\n  Pre-outreach check (ownership, suppression, bounces, exclusions): {len(blockers)} people skipped")
    for b in blockers:
        print(f"    [{b.kind}] {b.person}: {b.detail}")
    print("\n  No human checkpoint here: the rules are code, covered by tests.")
    today_target("paste the enrichment output into the agent, which runs these rules.",
                 "enrichment writes to the CRM directly, through the same rules.")

    # 4. Messaging
    step(4, "Messaging", "Agent 3 + human")
    sample = read("agents", "03-messaging", "sample-output.md")
    print("  Problem chosen before writing:")
    print(wrap(section(sample, "## Step 1. Problem chosen", "## Step 2"), "    "))
    print("\n  Draft as submitted:")
    print(wrap(section(sample, "## Step 3. Draft (as submitted for review)", "## Step 4"), "    | "))
    print("\n  Reviewer outcome:")
    print(wrap(section(sample, "## Review", "## Approved version"), "    "))
    print("\n  Approved version:")
    print(wrap(section(sample, "## Approved version", "Logged to"), "    | "))
    rule = next(line for line in read("agents", "03-messaging", "lessons-log.md").splitlines() if line.startswith("| R-03"))
    print("\n  The edit reason became a rule the agent now loads on every run:")
    print(wrap(rule.split("|")[2].strip(), "    R-03: ", "          "))
    checkpoint("review every message before it is sent. Log an edit reason every time.",
               "a wrong claim to a buyer cannot be unsent, and edit reasons teach the agent.")
    today_target("approve, then copy and paste into Outlook (connected read-only).",
                 "approve = send, after automatic suppression, ownership, send cap, and bounce checks.")

    # 5. Activity
    step(5, "Calls, outcomes, and notes", "human + Agent 4")
    print("  Call list order: referrals, then replies, then follow-ups, then cold calls.\n")
    for c in (c for c in calls if c["account_id"] == ACCOUNT):
        print(f"    {c['date']}  {c['full_name']:<14} {c['call_type']:<18} {c['outcome']}")
    print(f"\n  CRM after the week, {acct['company']}:")
    for r in (r for r in merged if r["account_id"] == ACCOUNT):
        print(f"    {r['full_name']:<14} stage: {r['stage']:<9} outcome: {r['outcome']:<15} "
              f"emails: {r['emails_sent'] or 0}  calls: {r['calls_made'] or 0}")
    tom = next(r for r in merged if r["full_name"] == "Tom Brekke")
    print("\n  Notes log, Tom Brekke:")
    for note in tom["notes"].split(" | "):
        print(wrap(note, "    - ", "      "))
    today_target("tell the agent what was sent and who was called; it updates the CRM spreadsheet.",
                 "email and dialer write activity; call recordings become account context.")

    # 6. Reporting
    step(6, "Reporting", "Agent 4")
    stages = Counter(r["stage"] for r in merged)
    outcomes = Counter(r["outcome"] for r in merged)
    print(f"  Unique people in the CRM: {rc.unique_people(merged)} (people, not rows or touches)")
    print("  By stage:   " + ", ".join(f"{s} {stages.get(s, 0)}" for s in rc.STAGES))
    print("  By outcome: " + ", ".join(f"{k} {v}" for k, v in sorted(outcomes.items())))
    dq = rc.data_quality(merged)
    print(f"  Data quality flags: {len(dq)}")
    for i in dq:
        print(f"    [{i.kind}] {i.person}: {i.detail}")
    decision = next(line for line in read("system", "context", "decision-log.md").splitlines() if line.startswith("| D-04"))
    cells = [c.strip() for c in decision.split("|")[1:-1]]
    print("\n  What we learned became a logged decision:")
    print(wrap(f"{cells[0]}: {cells[2]} Why: {cells[3]}", "    "))
    checkpoint("dry run before any formal readout.",
               "a leadership readout drives decisions; every number must be unique people and pass data checks.")

    print("\n" + "=" * 90)
    print("SUMMARY")
    print("=" * 90)
    print("  Agents did: research, scoring, profile review, drafting, CRM merges, records, reporting.")
    print("  A human did: approved the account, the contacts, and every message; made the calls.")
    print("  Today 6 handoffs between tools are manual. In the target state all are connected;")
    print("  the human checkpoints stay the same. See system/today-vs-target.md.")
    print("\n  Next: try it with your own agent on a new account. See try-it/README.md.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
