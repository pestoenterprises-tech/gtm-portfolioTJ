# Today vs Target: How the Data Moves

**What I run today is not how this should be built.** I run it under IT and GRC limits: Outlook connected read-only, the enrichment platform not integrated, no dialer connection. So between steps, I carry the data by hand. It works. It costs time and tokens it should not.

The agents and the human checkpoints are the same in both states. **What changes is who moves the data.** In the target state, I only make judgment calls.

The system is model agnostic. I point Claude or Codex at any step; the rules live in [`AGENTS.md`](context/AGENTS.md), so either one behaves the same way.

## The flow, step by step

**Judgment** = a human decision, in both states. **Handoff** = data moving between tools: done by hand today, connected in the target state.

| # | Step | Type | Today | Target |
|---|---|---|---|---|
| 1 | Research accounts | Agent | Claude or Codex web search. Results go into the named account list (a spreadsheet). | Agent also calls Clay, Apollo, ZoomInfo, Exa, or Parallel for structured facts. Results go straight into the CRM. |
| 2 | Approve accounts | **Judgment** | I approve, pause, or reject. | Same. |
| 3 | Find people | Agent + handoff | I search Sales Navigator with ICP filters and **paste each profile into the agent**. It reviews them against responsibilities. | Agent pulls candidates from connected data providers and reviews them before I see them. |
| 4 | Approve contacts | **Judgment** | Adding a person to a Sales Navigator lead list **is** the approval. | Same decision, one click, recorded in the CRM. |
| 5 | Enrich | Handoff | I **export the list and upload it** to the agentic platform's waterfall enrichment. | Agent runs waterfall enrichment by API, on approved contacts only. |
| 6 | Load into CRM | Handoff | I **paste the emails and phone numbers** into the agent. It adds approved people to the CRM spreadsheet as `prospect`. [`reconcile.py`](../agents/04-crm-and-reporting/reconcile.py) guards the merge. | Enrichment writes to the CRM directly. Same reconcile rules. |
| 7 | Draft messages | Agent | From the account research, account context, and contact research. | Same, plus call transcripts as account context. |
| 8 | Approve messages | **Judgment** | I approve or edit. | I approve or edit. **Approve = send.** |
| 9 | Send | Handoff | I **copy and paste into Outlook**, then tell the agent it went out. | Fires on approve, after automatic checks: suppression, ownership, daily send cap, bounce pause. |
| 10 | Log activity | Handoff | I **tell the agent** what I sent and who I called. The reporting agent records emails sent, calls, call outcome, stage, outcome, and a dated note per contact in the CRM, in a local folder. | Email and dialer write activity to the CRM. Call recordings become transcripts, condensed into account context. |

**Today:** 3 judgment steps, 6 manual handoffs. **Target:** the same 3 judgment steps, 0 manual handoffs.

## How the agentic platform's role changed

We first used the platform to run the whole motion at volume. With the ICP, use cases, and message all unproven, that became spray and pray. Now it does one job: waterfall enrichment, after a human has approved the contacts. Same tool, smaller job. That is the shift from executor to leverage.

## Where each kind of data should come from

Claude and Codex can find most of this with web search. Specialist tools are cheaper and more reliable for structured data, so the model's tokens go to reading and judgment instead.

| Data | Best source | Why not leave it to the model |
|---|---|---|
| Headcount, locations, revenue band | ZoomInfo, Apollo, Clay | Structured and cheap per lookup. Web search spends tokens re-deriving it, with less certainty. |
| Verified email and phone | Waterfall enrichment (Clay or the platform) | A model cannot verify deliverability. |
| Tech stack, ERP in use | Clay, ZoomInfo | Rarely public. Providers track it. |
| Triggers: job posts, press releases, expansions | Exa, Parallel, model web search | Messy text that needs reading. Search APIs return clean sources, so fewer tokens go to browsing. |
| What was said on calls | Call recorder transcripts | Only source. Condensed once into facts, so no agent loads a full transcript. |
| Scoring, reason to believe, drafting | Claude or Codex | This is judgment. Spend tokens here. |

## Account context in the CRM

Every fact about an account goes into the CRM once, with its source, date, confidence, and provider. Agents read the stored context before they search the web again. That is the biggest token saving: research happens once, not every session.

Example: [examples/account-context.csv](../examples/account-context.csv). Each fact lists the provider used today and the one that should supply it in the target state.

The CRM can be a spreadsheet (today), a Google Sheet, or a database. The schema and the [CRM rules](../agents/04-crm-and-reporting/crm-rules.md) stay the same.

## What I would ask IT and GRC for

| Connection | Access | Data that leaves | Guardrail |
|---|---|---|---|
| CRM | Read and write | None; it is the system of record | Imports go through reconcile rules. Agents never delete. |
| Outlook | Send | Approved messages only | Sends only on a human approve. Suppression, ownership, daily cap, and bounce pause checked first. |
| Data providers (Clay, Apollo, ZoomInfo, Exa, Parallel) | Read by API | Company names, names of approved contacts | Enrichment only for approved contacts. |
| Dialer | Write call outcomes to the CRM | Phone numbers of approved contacts | Same suppression and ownership checks as email. |
| Call recorder | Read transcripts | None | Condensed into account context facts. Raw transcripts stay in the recorder. |

Every connection keeps the human checkpoints. Connecting tools removes the copy and paste, not the judgment.
