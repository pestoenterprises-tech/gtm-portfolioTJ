# Agent 4: CRM and Reporting

**Job:** Keep one working CRM as the single source of truth, guard it every time enriched contacts come in, check every person before outreach, log emails, calls, and notes, and produce two reports.

**Today vs target:** today I paste the enrichment output into the agent and tell it what I sent and who I called; the agent records it all in the CRM spreadsheet. In the target state, enrichment, email, and the dialer write to the CRM directly. Same rules either way. See [today vs target](../../system/today-vs-target.md).

**Loads:** `AGENTS.md`, [crm-rules.md](crm-rules.md), `current-status.md`, the CRM CSV. For reports, also the matching template.
**Output:** a reconciled CRM, a blocker list, the weekly scorecard, the leadership readout.
**Human checkpoint:** the dry run before any formal readout. The CRM merge itself needs no human; the script and its tests cover it.

## What is here

| File | What it is |
|---|---|
| [prompt.md](prompt.md) | Prompts for the pre-outreach check and weekly reporting |
| [sample-output.md](sample-output.md) | Flags, call list, and scorecard excerpt on the fictional data |
| [crm-rules.md](crm-rules.md) | Stages, outcomes, call outcomes, notes, exclusions, QA rates, data quality checks, dry run, what not to track |
| [reconcile.py](reconcile.py) | Merges an enrichment export into the CRM without losing history. Standard library only. |
| [test_reconcile.py](test_reconcile.py) | 33 tests, including an end-to-end run on [examples/](../../examples/) |
| [templates/operator-scorecard.md](templates/operator-scorecard.md) | Weekly, for the person running the motion |
| [templates/leadership-readout.md](templates/leadership-readout.md) | For founders or a board: what we learned, what we decided |

## The CRM rules in one screen

1. **One working CRM.** Today a spreadsheet any agent can update. Tools feed it; nothing becomes a second truth.
2. **Only approved contacts get in.** Approval happens in sourcing. Anyone in an enrichment export who was not approved is held back.
3. **Every contact has a stage, an outcome, and a notes log.** Stage: `prospect`, `engaged`, `meeting`, forward only. Outcome: their latest response. Notes: one dated line per email, call, or update.
4. **An export never overwrites** stage, outcome, owner, activity counts, call outcomes, or notes. Bounced and excluded only go one way: on.
5. **Enrichment fills blanks only.** A changed title or email is flagged for a human, not written.
6. **Check ownership, suppression, bounces, and exclusions before outreach.** Every time.
7. **Count unique people,** matched by email, then by name + account. Not rows, not touches.
8. **Log every call** with a defined outcome code. Referrals go to the top of the call list.

## Run it

```bash
python3 agents/04-crm-and-reporting/reconcile.py --crm examples/crm.csv --import examples/enrichment-export.csv --approved examples/contacts.csv --suppression examples/suppression.csv --owner founding_ae
```

Output on the fictional data (dry run, nothing written):

```text
Working CRM: 10 unique people
Enrichment export: 8 rows, 7 unique people
After merge: 11 unique people

Merge (11)
  [changed_needs_review] P001 Marcus Feld: current_title: CRM 'Vendor Data Manager' vs export 'Senior Vendor Data Manager'; not written
  [protected_field_kept] P002 Priya Raman: bounced: kept 'yes', ignored export 'no'
  [new_email_for_bounced] P002 Priya Raman: export has 'p.raman@varnholt.example'; bounce kept; verify before any send
  [filled_blank] P002 Priya Raman: phone filled: '+1 555 0102'
  [protected_field_kept] P003 Tom Brekke: stage: kept 'engaged', ignored export 'prospect'
  [filled_blank] P004 Dana Whitlock: email filled: 'dana.whitlock@varnholt.example'
  [filled_blank] P004 Dana Whitlock: phone filled: '+1 555 0104'
  [protected_field_kept] P012 Bram Kettering: excluded: kept 'yes', ignored export 'no'
  [not_approved] Sela Montrose: not approved in sourcing; held back, not added
  [duplicate_in_export] Sela Montrose: same person twice in export; kept first
  [new_person] Ines Calloway: approved in sourcing; added as prospect

Outreach blockers (4)
  [bounced] P002 Priya Raman: email bounced; call or find a verified email
  [owned_by_other] P010 Yvette Sorensen: owner is 'partner_team'; do not contact
  [suppressed] P011 Odile Marchetti: on suppression list; do not contact
  [excluded] P012 Bram Kettering: asked_not_to_contact; do not contact

Data quality (1)
  [missing_selection_reason] P011 Odile Marchetti: in the CRM without a selection reason
```

Without these rules, that export would have reset an engaged contact to prospect, cleared a bounce, put a person who asked not to be contacted back in play, and added someone nobody approved.

```bash
python3 -m unittest discover -s agents/04-crm-and-reporting -v
```

## Call log and referrals

Calls go in [examples/call-log.csv](../../examples/call-log.csv). Priority order for the daily call list:

1. **Referrals** (someone at the account named this person)
2. Replies that need a call back
3. Follow-ups to an email already sent
4. Cold calls

A referral carries the referrer's context into the conversation. A cold call does not. In the walkthrough, Tom Brekke's referral to Dana Whitlock jumps ahead of every cold call on the list.
