#!/usr/bin/env python3
"""Reconcile an enrichment export into the working CRM without losing history.

Today the export is the waterfall enrichment output for approved contacts,
pasted into the agent. In a connected setup the same rules run on the API feed.

Rules (full version in crm-rules.md):
  1. The working CRM is the single source of truth.
  2. Only approved contacts enter the CRM. A new person in the export who was
     not approved in sourcing is held back, not added.
  3. An export never overwrites stage, outcome, owner, activity counts, call
     outcomes, or notes.
  4. Bounced and excluded are one-way flags: an export can set them, never clear them.
  5. Enrichment fields fill blanks only. A changed value is flagged for review.
  6. People are matched by email, then by name + account. Counts are unique people.
  7. Before outreach: check ownership, suppression, bounces, and exclusions.

Dry run by default. Pass --out to write the merged CRM to a new file.
Standard library only.
"""

from __future__ import annotations

import argparse
import csv
import sys
from dataclasses import dataclass

STAGES = ("prospect", "engaged", "meeting")  # funnel order; moves forward only
OUTCOMES = {
    "none_yet", "no_response", "bounced", "not_interested", "not_now",
    "referral", "meeting_booked",
}
OUTCOME_MIN_STAGE = {"referral": "engaged", "not_now": "engaged", "meeting_booked": "meeting"}
CALL_OUTCOMES = {
    "", "no_answer", "voicemail", "connected_hung_up", "connected_not_interested",
    "connected_not_now", "connected_referral", "connected_meeting", "wrong_number",
}
EXCLUSION_REASONS = {
    "asked_not_to_contact", "owned_elsewhere", "left_company", "wrong_contact", "partner_or_legal_hold",
}
PROTECTED_FIELDS = (
    "stage", "outcome", "owner", "exclusion_reason", "selection_reason",
    "last_activity_date", "emails_sent", "calls_made", "call_outcome", "notes",
)
ONE_WAY_FLAGS = ("bounced", "excluded")
FILLABLE_FIELDS = ("email", "phone", "current_title", "company")


@dataclass(frozen=True)
class Issue:
    person: str
    kind: str
    detail: str


def norm(value: str | None) -> str:
    return " ".join((value or "").split()).casefold()


def email_key(row: dict) -> str:
    return norm(row.get("email"))


def name_key(row: dict) -> tuple[str, str]:
    return (norm(row.get("full_name")), norm(row.get("account_id")))


def person_key(row: dict) -> str:
    """One key per unique person: email if known, else name + account."""
    return email_key(row) or "|".join(name_key(row))


def is_yes(value: str | None) -> bool:
    return norm(value) in {"yes", "true", "1", "y"}


def to_int(value: str | None) -> int:
    try:
        return int(value or 0)
    except ValueError:
        return 0


def load_csv(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_csv(path: str, rows: list[dict], fieldnames: list[str]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def approved_from_sourcing(rows: list[dict]) -> dict[tuple[str, str], str]:
    """Contacts a human approved in sourcing (contacts.csv): name + account -> selection reason."""
    return {name_key(r): r.get("selection_reason", "") for r in rows if norm(r.get("human_decision")) == "approve"}


def next_person_id(rows: list[dict]) -> str:
    numbers = [int(r["person_id"][1:]) for r in rows if r.get("person_id", "")[1:].isdigit()]
    return f"P{max(numbers, default=0) + 1:03d}"


def reconcile(
    crm_rows: list[dict],
    import_rows: list[dict],
    approved: dict[tuple[str, str], str] | None = None,
    default_owner: str = "unassigned",
) -> tuple[list[dict], list[Issue]]:
    """Merge an enrichment export into a copy of crm_rows. Returns (merged_rows, issues).

    approved: contacts approved in sourcing, name + account -> selection reason.
    If given, new people not in it are held back, and added people carry their
    selection reason. If None, approval is not checked.
    """
    merged = [dict(r) for r in crm_rows]
    issues: list[Issue] = []
    by_email = {email_key(r): r for r in merged if email_key(r)}
    by_name = {name_key(r): r for r in merged}
    seen_in_import: set[str] = set()

    for row in import_rows:
        who = row.get("full_name", "?")
        key = person_key(row)
        if key in seen_in_import:
            issues.append(Issue(who, "duplicate_in_export", "same person twice in export; kept first"))
            continue
        seen_in_import.add(key)

        match = by_email.get(email_key(row)) or by_name.get(name_key(row))
        if match is None:
            if approved is not None and name_key(row) not in approved:
                issues.append(Issue(who, "not_approved", "not approved in sourcing; held back, not added"))
                continue
            new = {
                "person_id": next_person_id(merged),
                "full_name": row.get("full_name", ""),
                "email": row.get("email", ""),
                "phone": row.get("phone", ""),
                "account_id": row.get("account_id", ""),
                "company": row.get("company", ""),
                "current_title": row.get("current_title", ""),
                "owner": row.get("owner") or default_owner,
                "stage": "prospect",
                "outcome": "none_yet",
                "selection_reason": (approved or {}).get(name_key(row)) or row.get("selection_reason", ""),
                "source": row.get("source", "enrichment"),
                "emails_sent": "0",
                "calls_made": "0",
                "excluded": "yes" if is_yes(row.get("excluded")) else "no",
                "bounced": "yes" if is_yes(row.get("bounced")) else "no",
            }
            merged.append(new)
            by_name[name_key(new)] = new
            if email_key(new):
                by_email[email_key(new)] = new
            issues.append(Issue(who, "new_person", "approved in sourcing; added as prospect"))
            continue

        who = f"{match['person_id']} {match['full_name']}"

        for field in PROTECTED_FIELDS:
            incoming = row.get(field)
            if incoming and norm(incoming) != norm(match.get(field)):
                issues.append(Issue(who, "protected_field_kept",
                                    f"{field}: kept '{match.get(field, '')}', ignored export '{incoming}'"))

        for flag in ONE_WAY_FLAGS:
            if is_yes(row.get(flag)) and not is_yes(match.get(flag)):
                match[flag] = "yes"
                issues.append(Issue(who, "flag_set", f"{flag} set to yes from export"))
            elif is_yes(match.get(flag)) and row.get(flag) and not is_yes(row.get(flag)):
                issues.append(Issue(who, "protected_field_kept",
                                    f"{flag}: kept 'yes', ignored export '{row.get(flag)}'"))

        for field in FILLABLE_FIELDS:
            incoming = row.get(field, "")
            current = match.get(field, "")
            if not incoming or norm(incoming) == norm(current):
                continue
            if not current:
                match[field] = incoming
                if field == "email":
                    by_email[email_key(match)] = match
                issues.append(Issue(who, "filled_blank", f"{field} filled: '{incoming}'"))
            elif field == "email" and is_yes(match.get("bounced")):
                issues.append(Issue(who, "new_email_for_bounced",
                                    f"export has '{incoming}'; bounce kept; verify before any send"))
            else:
                issues.append(Issue(who, "changed_needs_review",
                                    f"{field}: CRM '{current}' vs export '{incoming}'; not written"))

    return merged, issues


def load_suppression(rows: list[dict]) -> tuple[set[str], set[str]]:
    domains = {norm(r["value"]) for r in rows if norm(r.get("type")) == "domain"}
    emails = {norm(r["value"]) for r in rows if norm(r.get("type")) == "email"}
    return domains, emails


def outreach_blockers(rows: list[dict], suppression: list[dict], owner: str) -> list[Issue]:
    """Everyone in the CRM gets outreach by default. List who must be skipped, and why."""
    domains, emails = load_suppression(suppression)
    issues = []
    for r in rows:
        who = f"{r.get('person_id')} {r.get('full_name')}"
        email = email_key(r)
        domain = email.split("@")[-1] if "@" in email else ""
        if is_yes(r.get("excluded")):
            issues.append(Issue(who, "excluded", f"{r.get('exclusion_reason') or 'no reason'}; do not contact"))
            continue
        if norm(r.get("owner")) != norm(owner):
            issues.append(Issue(who, "owned_by_other", f"owner is '{r.get('owner')}'; do not contact"))
        if email in emails or domain in domains:
            issues.append(Issue(who, "suppressed", "on suppression list; do not contact"))
        if is_yes(r.get("bounced")):
            issues.append(Issue(who, "bounced", "email bounced; call or find a verified email"))
    return issues


def data_quality(rows: list[dict]) -> list[Issue]:
    issues = []
    seen: dict[str, str] = {}
    for r in rows:
        who = f"{r.get('person_id')} {r.get('full_name')}"
        stage, outcome = r.get("stage", ""), r.get("outcome", "")
        key = person_key(r)
        if key in seen:
            issues.append(Issue(who, "duplicate_person", f"same person as {seen[key]}"))
        seen[key] = r.get("person_id", "")
        if stage not in STAGES:
            issues.append(Issue(who, "invalid_stage", f"'{stage}' is not a defined stage"))
        if outcome not in OUTCOMES:
            issues.append(Issue(who, "invalid_outcome", f"'{outcome}' is not a defined outcome"))
        if r.get("call_outcome", "") not in CALL_OUTCOMES:
            issues.append(Issue(who, "invalid_call_outcome", f"'{r.get('call_outcome')}' is not a defined call outcome"))
        min_stage = OUTCOME_MIN_STAGE.get(outcome)
        if min_stage and stage in STAGES and STAGES.index(stage) < STAGES.index(min_stage):
            issues.append(Issue(who, "stage_behind_outcome", f"outcome '{outcome}' but stage '{stage}'; move to '{min_stage}'"))
        if not r.get("account_id"):
            issues.append(Issue(who, "missing_account", "no account_id"))
        if not r.get("selection_reason"):
            issues.append(Issue(who, "missing_selection_reason", "in the CRM without a selection reason"))
        if is_yes(r.get("excluded")) and r.get("exclusion_reason") not in EXCLUSION_REASONS:
            issues.append(Issue(who, "missing_exclusion_reason", f"'{r.get('exclusion_reason', '')}' is not a defined reason"))
        touched = to_int(r.get("emails_sent")) + to_int(r.get("calls_made")) > 0
        if (touched or outcome not in {"none_yet", ""}) and not r.get("last_activity_date"):
            issues.append(Issue(who, "activity_without_date", "activity or outcome logged but no last_activity_date"))
    return issues


def unique_people(rows: list[dict]) -> int:
    return len({person_key(r) for r in rows})


def format_report(title: str, issues: list[Issue]) -> str:
    lines = [f"\n{title} ({len(issues)})"]
    lines += [f"  [{i.kind}] {i.person}: {i.detail}" for i in issues] or ["  none"]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--crm", required=True, help="working CRM CSV (source of truth)")
    p.add_argument("--import", dest="import_path", required=True, help="enrichment export CSV")
    p.add_argument("--suppression", required=True, help="suppression list CSV")
    p.add_argument("--owner", required=True, help="who is about to do outreach")
    p.add_argument("--approved", help="sourcing list CSV (contacts.csv); new people must be approved there")
    p.add_argument("--out", help="write merged CRM here (omit for a dry run)")
    args = p.parse_args(argv)

    crm = load_csv(args.crm)
    imported = load_csv(args.import_path)
    approved = approved_from_sourcing(load_csv(args.approved)) if args.approved else None
    merged, merge_issues = reconcile(crm, imported, approved, default_owner=args.owner)

    print(f"Working CRM: {unique_people(crm)} unique people")
    print(f"Enrichment export: {len(imported)} rows, {len({person_key(r) for r in imported})} unique people")
    print(f"After merge: {unique_people(merged)} unique people")
    print(format_report("Merge", merge_issues))
    print(format_report("Outreach blockers", outreach_blockers(merged, load_csv(args.suppression), args.owner)))
    print(format_report("Data quality", data_quality(merged)))

    if args.out:
        fieldnames = list(crm[0].keys()) if crm else list(merged[0].keys())
        write_csv(args.out, merged, fieldnames)
        print(f"\nWrote merged CRM to {args.out}")
    else:
        print("\nDry run. Nothing written. Pass --out to write the merged CRM.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
