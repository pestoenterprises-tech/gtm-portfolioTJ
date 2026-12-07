# Walkthrough: One Account Through All Four Agents

*Fictional account: **Varnholt Fluid Power**, a hydraulic and pneumatic components distributor. About three weeks of work, start to finish.*

## At a glance

| Step | The agent did | The human did | Output |
|---|---|---|---|
| 1. Account research | Scored 5 ICP attributes, cited 3 sources, wrote a reason to believe | Approved the account | Score 13/14, High confidence, UC1 |
| 2. Contact sourcing | Found 6 candidates, wrote a selection reason for each | Approved 3, paused 1, rejected 2, **before enrichment** | 3 people enriched, not 6 |
| 3. Messaging | Chose a problem per person, drafted from evidence only | Reviewed every draft, logged each edit reason | 3 messages; 1 new rule for the agent |
| 4. CRM and reporting | Logged activity, guarded an import, built the call list | Made the calls, logged a decision | A referral to the real owner |

---

## Step 1: Account research

**Gate 0.** Varnholt came out of a Sales Navigator filter with a tool label of "high fit". So did 7 other accounts in the batch. Two of those were stopped at Gate 1 and one was paused. The label got Varnholt looked at. It did not get Varnholt approved.

**Gates 1 to 3.** No disqualifiers. No CRM owner. The agent found:

| Attribute | Score | Evidence |
|---|---|---|
| Segment and size | 2 | Distributor, est. 400 to 450 employees [S1] |
| Supplier volume | 2 | 300+ brands on the line card [S1] |
| Recent trigger (x2) | 2 | Press release: adding 40 product lines [S2] |
| Visible pain | 2 | Job post: Vendor Data Specialist to "collect W-9s, insurance certificates, and banking forms from new suppliers" [S3] |
| Reachability | 1 | Hiring manager named on the post [S3]. No warm path. |
| Freshness | 2 | All sources under 6 months |

**Reason to believe.** Varnholt is adding 40 product lines [S2] and is hiring someone whose job is collecting supplier documents by hand [S3]. More lines mean more supplier setups, and the posting suggests that work is manual today.

**Confidence: High.** Trigger and pain both come from primary sources.
**Unverified:** which ERP they run; whether 40 lines means 40 new suppliers.
**Would disprove it:** most new lines come from suppliers they already have.

**Human checkpoint: Approve.** Full output: [agents/01-account-research/sample-output.md](agents/01-account-research/sample-output.md).

---

## Step 2: Contact sourcing

The agent looked for people who do the work, not people with the right title.

| Candidate | Title | Agent's finding | Human decision |
|---|---|---|---|
| Marcus Feld | Vendor Data Manager | Hiring manager on the posting. Owns supplier setup. | **Approve** |
| Priya Raman | AP Manager | Profile: vendor master upkeep, payment holds | **Approve** |
| Tom Brekke | Director of Quality | Gave a talk on supplier certificate tracking | **Approve** |
| Dana Whitlock | VP Supply Chain | Senior owner over all three teams | **Pause:** referral target |
| Kelsey Ardmore | Procurement Analyst | Title fits. Duties are pricing analysis. | **Reject:** `responsibility_mismatch` |
| Glen Hatterly | Director of Procurement | Tool export says current. Profile shows a move to another company. | **Reject:** `no_longer_in_role` |

**Why the checkpoint sits here.** Glen would have been the top pick by title. The volume platform would have enriched and emailed Glen. Enrichment costs money per contact, and a stale contact costs sending reputation. So one human review happens here, once, and only 3 of 6 people get enriched.

Full output: [agents/02-contact-sourcing/sample-output.md](agents/02-contact-sourcing/sample-output.md).

---

## Step 3: Messaging

**Problem first.** Before writing, the agent chose one problem per person, based on the account evidence and that person's responsibility:

| Person | Problem chosen | Evidence type |
|---|---|---|
| Marcus | UC1: setup backlog after 40 new lines | Trigger direct, pain indirect |
| Tom | UC2: certificate expiry | Direct (Tom's own talk) |
| Priya | UC3: supplier bank detail changes | Indirect (profile) |

**The draft to Marcus said:** "...and that your team is struggling to keep up with supplier setup."

**The reviewer changed it to:** "With that many new suppliers, how long does it take your team to get one ready to order?"

**Outcome: minor edit. Reason: `unsupported_claim`.** A job post shows hiring. It does not show a team struggling. The agent asserted pain it could not prove.

**The system learned.** That was the third `unsupported_claim` edit. It became active rule **R-03** in the [lessons log](agents/03-messaging/lessons-log.md): *"A job post shows hiring, not pain. Ask about the problem; never assert it."* Every Agent 3 run since loads it.

All three drafts: [examples/drafts.md](examples/drafts.md).

---

## Step 4: CRM and reporting

**Before sending,** Agent 4 checked ownership and suppression for all three. Clear. Messages went out in a small batch with the rest of the day's sends ([experiment record](system/experiment-record.md#step-0-protect-the-sending-domains-first)).

**What happened next** ([call log](examples/call-log.csv)):

| Date | Person | Event | CRM |
|---|---|---|---|
| 11-19 | Priya | Email bounced | `bounced = yes` |
| 11-24 | Marcus | Follow-up call, voicemail | activity logged |
| 11-25 | Tom | Replied, then a call. Certificates are handled. Said Dana is redesigning supplier setup and owns the budget. | `call_outcome = connected_referral` |
| 11-26 | Dana | Moved from paused to approved, as a referral | **Top of call list**, ahead of every cold call |

**Then an enrichment re-run came in.** It listed Marcus, Priya, and Dana as status "new", gave Priya a different email with no bounce flag, and listed a do-not-contact person at another account as "new" too. A naive import would have reset all of that.

[`reconcile.py`](agents/04-crm-and-reporting/reconcile.py) kept every status, kept Priya's bounce, flagged Priya's new email for verification, filled Dana's blank email, and sent a new person to the approval queue. All covered by [tests](agents/04-crm-and-reporting/test_reconcile.py).

**Reporting.** The weekly scorecard counts unique people, notes 1 referral received, and lists `unsupported_claim` as the top edit reason. It does not count emails sent. The call with Tom also produced a decision:

> **D-04:** Deprioritize supplier quality as first contact where UC1 fits. *Why:* Tom said certificate tracking is handled and pointed to the VP who owns setup. One data point. *Revisit:* after two more quality conversations.

That went into the [decision log](system/context/decision-log.md), and the next `current-status.md` put "Call Dana after Tom's intro" at the top of next actions. The next session picks it up from there.

---

## What this shows

- **AI as leverage, not executor.** Agents did the research, drafting, and record keeping. A human made four calls that mattered: the account, the contacts, the words, and the next step.
- **Checkpoints where errors are expensive.** Three of them. Not ten.
- **The system gets better.** A reviewer edit became a rule. A call became a decision. Both carry into next week without anyone re-explaining them.
- **The stage decides the job.** Once the buyer and use case are proven, the same agents shift to scaling: bigger batches, lighter review, more automation. Not before.
