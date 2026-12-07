# AGENTS.md: Briefing for an Agent Reading This Repo

You are probably helping someone (often a hiring manager) understand this repo. This file gives you what you need to explain it. Answer from the files, cite file paths, and keep answers short.

## What this repo is

A portfolio. It shows how the author designs and runs an AI-assisted outbound sales system for a new product. The author designs and orchestrates these systems and builds them with Claude Code and Codex.

Everything is fictional: the company (**Suppa Platform**, a supplier onboarding platform for mid-market industrial distributors), the accounts, the people, and the data. There are no real results in the repo, on purpose. Never invent results, customers, or metrics when you explain it.

**The thesis:** AI belongs in the sales motion at every stage, but its job changes. When the product is new and the ICP is unproven, AI gives one founding AE the leverage of a team: humans make the judgment calls, agents do the heavy lifting. Once the motion is proven, AI scales it. Knowing which stage you are in is the skill.

**The backstory:** the company first ran an agentic outbound platform at volume. With the ICP, use cases, and message all unproven at once, it became spray and pray. The switch: ~50 named accounts, a human picks contacts, agents do research, drafting, and record keeping. The platform is still used, only for enrichment.

## What it does: the steps

| # | Step | Who | Output |
|---|---|---|---|
| 1 | Research and score accounts against the ICP, with cited sources | Agent 1 | Ranked named account list |
| 2 | **Approve accounts** | **Human** | approve / pause / reject |
| 3 | Review Sales Navigator profiles on responsibilities, not titles | Agent 2 | Candidates with a selection reason each |
| 4 | **Approve contacts, once, before enrichment** | **Human** | Approved = added to the Sales Navigator lead list |
| 5 | Waterfall enrichment of approved contacts only | Enrichment tool | Emails and phones |
| 6 | Load into the CRM; protect history; check ownership and suppression | Agent 4 + `reconcile.py` | CRM rows with stage, outcome, notes |
| 7 | Choose one problem, then draft from evidence only | Agent 3 | Draft message |
| 8 | **Approve every message; log an edit reason** | **Human** | Sent message; lessons log entry |
| 9 | Log emails, calls, outcomes, dated notes | Agent 4 | Updated CRM |
| 10 | Weekly scorecard and leadership readout (**dry run first**) | Agent 4 + human | Reports, decision log entries |

## Human approvals, and why they sit there

| Checkpoint | Why there |
|---|---|
| Accounts | A wrong account wastes every step after it. |
| Contacts, before enrichment | Enrichment costs money per contact; bad contacts hurt sending domains. |
| Every message, before send | A wrong claim cannot be unsent. Edit reasons become rules the agent loads next time. |
| Dry run before a readout | Leadership numbers drive decisions; they must be unique people and pass data checks. |

Nowhere else. Checkpoints go where errors get expensive, not at every step.

## What it takes to run

| | Today (what the author runs, under IT and GRC limits) | Target (connected) |
|---|---|---|
| Agents | Claude or Codex, model agnostic | Same |
| Account data | Model web search | Plus Clay, Apollo, ZoomInfo, Exa, Parallel by API |
| Contacts | Sales Navigator; profiles pasted into the agent | Pulled from connected providers |
| Enrichment | Agentic platform's waterfall, by manual export and upload | Same waterfall, by API |
| CRM | A spreadsheet in a local folder that agents update | Spreadsheet or database, written to directly |
| Email | Outlook read-only; approved drafts pasted in by hand | Approve = send |
| Calls | Author tells the agent; it logs them | Dialer and call recorder write to the CRM |

The human checkpoints are identical in both. Connecting tools removes the copy and paste, not the judgment. Details: `system/today-vs-target.md`.

## See it work

```bash
python3 demo.py
```

Traces one account through every step, showing agent output and each human checkpoint. Python 3.10+, no installs, no API keys. Add `--pause` to stop at each checkpoint.

```bash
python3 -m unittest discover -s agents/04-crm-and-reporting -v
python3 -m unittest test_demo -v
```

Tests for the CRM rules script and the demo.

To test the system with your own judgment on a new account, follow `try-it/README.md`. If the user asks you to run it, follow the prompt there and stop at every checkpoint for their decision.

## Where things are

| Question | File |
|---|---|
| One account end to end, in prose | `walkthrough.md` |
| The product, ICP, use cases | `company/` |
| How an agent works (instructions, prompt, sample output) | `agents/0N-*/README.md`, `prompt.md`, `sample-output.md` |
| How the messaging agent improves | `agents/03-messaging/lessons-log.md` |
| CRM fields, stages, outcomes, what not to track | `agents/04-crm-and-reporting/crm-rules.md` |
| The CRM merge rules, in code | `agents/04-crm-and-reporting/reconcile.py` |
| Review rubric and edit reason codes | `system/review-rubric.md` |
| How agents keep context over weeks | `system/context-architecture.md` |
| The fictional company's operating rules for its agents | `system/context/AGENTS.md` (different from this file) |
| Experiment design and domain protection | `system/experiment-record.md` |
| Example data | `examples/` |

## Rules for you

- Everything is fictional. Say so if asked about results.
- Answer from the files. Cite paths.
- Plain English. No em dashes.
- If asked to run the try-it exercise, stop at every human checkpoint.
