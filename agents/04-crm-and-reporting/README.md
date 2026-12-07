# Agent 4: CRM and Reporting

**Job:** Keep one working CRM as the single source of truth, guard it on every import, check every person before outreach, log calls, and produce two reports.

**Loads:** `AGENTS.md`, [crm-rules.md](crm-rules.md), `current-status.md`, the CRM CSV. For reports, also the matching template.
**Output:** a reconciled CRM, a blocker list, the weekly scorecard, the leadership readout.
**Human checkpoint:** the dry run before any formal readout. The CRM merge itself needs no human; the script and its tests cover it.

## What is here

| File | What it is |
|---|---|
| [prompt.md](prompt.md) | Prompts for the pre-outreach check and weekly reporting |
| [sample-output.md](sample-output.md) | Flags, call list, and scorecard excerpt on the fictional data |
| [crm-rules.md](crm-rules.md) | Statuses, rejection reasons, QA rates, data quality checks, dry run, what not to track |
| [reconcile.py](reconcile.py) | Merges a new import into the CRM without losing history. Standard library only. |
| [test_reconcile.py](test_reconcile.py) | 29 tests, including an end-to-end run on [examples/](../../examples/) |
| [templates/operator-scorecard.md](templates/operator-scorecard.md) | Weekly, for the person running the motion |
| [templates/leadership-readout.md](templates/leadership-readout.md) | For founders or a board: what we learned, what we decided |

## The CRM rules in one screen

1. **One working CRM.** Tools export into it. Nothing exports out of a tool and becomes a second truth.
2. **A new import never overwrites** status, owner, activity, exclusions, bounces, or call outcomes. Bounced and excluded only go one way: on.
3. **Enrichment fills blanks only.** A changed title or email is flagged for a human, not written.
4. **New people enter as `pending_approval`.** Agent 2's human checkpoint still applies to imports.
5. **Check ownership and suppression before outreach.** Every time, not once per account.
6. **Count unique people,** matched by email, then by name + account. Not rows, not touches.
7. **Log every call.** Referrals go to the top of the call list, ahead of every cold call.

## Run it

```bash
python3 agents/04-crm-and-reporting/reconcile.py --crm examples/crm.csv --import examples/enrichment-export.csv --suppression examples/suppression.csv --owner founding_ae
```

Output on the fictional data (dry run, nothing written):

```text
Working CRM: 13 unique people
Enrichment export: 6 rows, 5 unique people
After merge: 14 unique people

Merge (13)
  [protected_field_kept] P001 Marcus Feld: status: kept 'contacted', ignored import 'new'
  [changed_needs_review] P001 Marcus Feld: current_title: CRM 'Vendor Data Manager' vs import 'Senior Vendor Data Manager'; not written
  [protected_field_kept] P002 Priya Raman: status: kept 'contacted', ignored import 'new'
  [protected_field_kept] P002 Priya Raman: bounced: kept 'yes', ignored import 'no'
  [new_email_for_bounced] P002 Priya Raman: import has 'p.raman@varnholt.example'; bounce kept; verify before any send
  [filled_blank] P002 Priya Raman: phone filled: '+1 555 0102'
  [protected_field_kept] P004 Dana Whitlock: status: kept 'approved', ignored import 'new'
  [filled_blank] P004 Dana Whitlock: email filled: 'dana.whitlock@varnholt.example'
  [filled_blank] P004 Dana Whitlock: phone filled: '+1 555 0104'
  [protected_field_kept] P012 Bram Kettering: status: kept 'do_not_contact', ignored import 'new'
  [protected_field_kept] P012 Bram Kettering: excluded: kept 'yes', ignored import 'no'
  [new_person] Sela Montrose: added as pending_approval; needs human approval before enrichment
  [duplicate_in_import] Sela Montrose: same person twice in import; kept first

Outreach blockers (3)
  [bounced] P002 Priya Raman: email bounced; call or find a verified email
  [owned_by_other] P010 Yvette Sorensen: owner is 'partner_team'; do not contact
  [suppressed] P011 Odile Marchetti: on suppression list; do not contact

Data quality (1)
  [missing_selection_reason] P011 Odile Marchetti: enriched or contacted without a selection reason
```

Without these rules, that import would have reset four people to "new", put a person who asked not to be contacted back in a sequence, and cleared a bounce.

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
