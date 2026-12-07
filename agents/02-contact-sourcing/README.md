# Agent 2: Contact Sourcing

**Job:** For each approved account, find the people who actually do the work Suppa Platform changes, and say why each one was picked.

**Loads:** `AGENTS.md`, the approved account's research block from Agent 1, `company/icp-hypothesis.md` (buyer section only).
**Output:** candidate rows for [examples/contacts.csv](../../examples/contacts.csv). See [sample-output.md](sample-output.md).
**Human checkpoint after:** approve / pause / reject each contact, **once, before enrichment** ([rubric](../../system/review-rubric.md#contacts)).

## How it runs

| | Today | Target |
|---|---|---|
| Find candidates | I search the account in Sales Navigator with our ICP filters and paste each profile into the agent. | The agent pulls candidates from connected providers (Apollo, ZoomInfo, Clay) and reviews them before I see them. |
| Review | The agent reviews every profile against responsibilities and writes a selection reason. | Same. |
| Approve | I add approved people to a Sales Navigator lead list. **Adding to the list is the approval.** | Same decision, one click, recorded in the CRM. |
| Enrich | I export the list and upload it to the agentic platform's waterfall enrichment. | Waterfall enrichment by API, approved contacts only. |
| Into the CRM | I paste the emails and phones into the agent; [`reconcile.py`](../04-crm-and-reporting/reconcile.py) adds approved people as `prospect`. | Enrichment writes to the CRM directly, through the same rules. |

Rejected and paused people stay in the sourcing list and never reach the CRM.

## Select on responsibilities, not titles

Titles in distribution are inconsistent. A "Purchasing Manager" may own supplier setup at one company and only negotiate price at another. So:

1. Start from the work: who collects supplier documents, approves new suppliers, maintains the vendor master, tracks certificates, or handles bank detail changes?
2. Find evidence of that work: job posts they authored or are named on, profile descriptions of current duties, conference talks, team pages.
3. Write a **selection reason** per contact. One or two sentences. It must name a responsibility, not a title.
4. If the only evidence is the title, mark confidence Low and say so.

## Current role vs past roles

Keep them in separate fields. Never use a past role as evidence for a current responsibility.

- `current_role_evidence`: what they do now, with source.
- `past_roles`: listed for context only. Useful for a conversation opener, never for selection.
- If the profile shows they left the account, reject with reason `no_longer_in_role`.

## Why the human checkpoint sits here

Enrichment (finding verified emails and phones) costs money per contact. Every bad contact that gets enriched and messaged also costs sending reputation. Mistakes before this point are cheap. Mistakes after it are not. So the human reviews the list once, here, and not again at every step.

## Per account limits

- 2 to 5 contacts per account. More than 5 means the agent is not choosing.
- At least one contact per use case the account maps to.
- Flag one "referral target": a senior person we would rather reach through a colleague than cold.

## What this agent does not do

- Enrich. Enrichment runs only on approved contacts (the Sales Navigator lead list).
- Message anyone.
- Override CRM ownership or suppression. It checks them and flags conflicts.
