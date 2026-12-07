# Prompt: CRM and Reporting

Two prompts. The CRM merge itself is done by `reconcile.py`, not by a model, because it must be the same every time and it has tests.

## A. Before outreach

```text
Run reconcile.py on the working CRM and the new enrichment export, with
--approved pointing at the sourcing list (dry run).
Read the output. For each flag:
- protected_field_kept: no action, confirm it looks right.
- changed_needs_review / new_email_for_bounced: list for the human, with
  the source of the new value.
- new_person: approved and enriched; queue for Agent 3 to draft.
- not_approved: list for the human. Never add or message them.
- outreach blockers: remove these people from today's send and call list.
- data quality: propose a fix for each.
Then build today's call list in this order: referrals, replies needing a
call, follow-ups to sent email, cold calls.
Do not change the CRM file. Write proposed changes as a list.
```

## B. Weekly reporting

```text
Fill templates/operator-scorecard.md from the working CRM (stage, outcome,
emails_sent, calls_made, notes), the sourcing list, the review log, the call
log, and the lessons log. Count unique people, never rows or
touches. Leave a cell blank and say why rather than estimate.

If this is a readout week, also fill templates/leadership-readout.md.
Lead with what we learned and what we decided. Do not headline anything on
the "what not to track" list in crm-rules.md. Mark the draft "DRY RUN" until
a human has completed the dry run checklist.

Plain English. No em dashes.
```
