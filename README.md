# AI Systems for Go-To-Market: A Founding AE Operating Model

**I design and orchestrate these systems and build them with Claude Code and Codex.**

This repo shows how I run AI across a sales motion for a new product: four agents, three human checkpoints, one CRM, and a context setup that holds up over weeks of work. The company, accounts, people, and data are all fictional.

---

## The thesis

AI belongs in the sales motion at every stage, but its job changes.

- **New product, unproven ICP:** AI gives one founding AE the leverage of a team. A human makes the judgment calls. Agents do the research, drafting, and record keeping.
- **Proven motion:** AI scales what already works. Volume, automation, and execution.

Knowing which stage you are in is the skill.

## What happened (fictional)

**Suppa Platform** is an early-stage supplier onboarding platform for mid-market industrial distributors. New product, no customers, ICP unproven. See [company/](company/).

We first ran it through an agentic outbound platform at volume. It surfaced some good contacts and some bad ones, and it became spray and pray. The ICP, the use cases, and the message were all unproven at the same time, so when the results were noisy we could not tell which one was wrong.

So we switched to a disciplined founding-AE motion:

| | Volume motion (first try) | Founding AE motion (now) |
|---|---|---|
| Accounts | Large tool-filtered list | ~50 named accounts we can realistically get into |
| Who picks contacts | The platform | A human, once, before enrichment |
| AI's role | Executor | Leverage |
| What we learn | Hard to say what worked | One variable at a time |

We kept the platform, with a smaller job: waterfall enrichment, only for contacts a human already approved. Same tool, executor to leverage.

## Today vs target

What I run today is not how this should be built. Under IT and GRC limits (Outlook read-only, no enrichment or dialer integration), I carry data between tools by hand: paste Sales Navigator profiles into the agent, export lists to enrichment, paste results into the CRM, copy approved emails into Outlook, tell the agent about my calls.

In the target state, every one of those handoffs is a connector. Approving a message sends it. The dialer and call recorder write to the CRM. Data providers like Clay, Apollo, ZoomInfo, Exa, and Parallel feed research directly, which is cheaper in tokens and more reliable than having the model search for structured facts.

**The human checkpoints are the same in both states.** Connecting tools removes the copy and paste, not the judgment. Step-by-step comparison, provider routing, and what I would ask GRC for: [system/today-vs-target.md](system/today-vs-target.md).

## The pipeline

```mermaid
flowchart LR
    ICP["company/<br/>ICP + use cases"] --> A1["1. Account research<br/>score, cite, rank"]
    A1 --> H1{{"Human:<br/>approve / pause / reject<br/>accounts"}}
    H1 --> A2["2. Contact sourcing<br/>select on responsibilities"]
    A2 --> H2{{"Human:<br/>approve contacts once,<br/>before enrichment"}}
    H2 --> E["Waterfall enrichment<br/>approved contacts only"]
    E --> C["4. CRM check<br/>ownership + suppression"]
    C --> A3["3. Messaging<br/>problem first, evidence only"]
    A3 --> H3{{"Human:<br/>review every draft,<br/>log edit reason"}}
    H3 --> S["Small-batch send<br/>+ calls"]
    S --> A4["4. CRM + reporting<br/>single source of truth"]
    A4 --> R["Weekly scorecard<br/>Leadership readout"]
    H3 -. "edit reasons" .-> L["Lessons log"]
    L -. "new rules" .-> A3
    A4 -. "what we learned" .-> ICP
```

## Where the humans sit

Checkpoints go where errors get expensive, not at every step.

| Checkpoint | Why it sits here |
|---|---|
| Account approval | A wrong account wastes every step after it. |
| Contact approval, **before** enrichment | Enrichment costs money per contact, and bad contacts hurt sending domains. |
| Every message before send | A wrong claim to a buyer cannot be unsent. |

No checkpoint on research drafts, scoring math, or CRM merges. Those are cheap to redo, and the CRM merge is covered by a [tested script](agents/04-crm-and-reporting/reconcile.py).

## How agents keep context over weeks

Agents forget between sessions. A founding motion runs for months. The fix is a small set of files, each with one job:

| File | Job |
|---|---|
| [`AGENTS.md`](system/context/AGENTS.md) | The rules. One file, read by both Claude and Codex, so the two tools never drift apart. `CLAUDE.md` just points to it. The system is model agnostic: I point either one at any step. |
| [`mandate.md`](system/context/mandate.md) | What we are trying to learn and what is out of scope. Changes rarely. |
| [`current-status.md`](system/context/current-status.md) | Where things stand this week. Overwritten, not appended. |
| [`decision-log.md`](system/context/decision-log.md) | What we decided and why. Append only. |

Each task loads only the files it needs ([routing table](system/context-architecture.md#routing-read-only-what-the-task-needs)). Why: less context means fewer wrong turns, lower cost, and rules that stay visible instead of buried. Full design in [system/context-architecture.md](system/context-architecture.md).

## Read this repo

**2 minutes:** this page, then [walkthrough.md](walkthrough.md). It traces one account through all four agents.

**10 minutes:** add the [review rubric](system/review-rubric.md), the [messaging lessons log](agents/03-messaging/lessons-log.md), and [what not to track](agents/04-crm-and-reporting/crm-rules.md#what-not-to-track-as-headline-metrics).

| Folder | What is in it |
|---|---|
| [company/](company/) | Product, ICP hypothesis, use cases |
| [agents/01-account-research/](agents/01-account-research/) | Qualification waterfall, cited reason to believe, ranking |
| [agents/02-contact-sourcing/](agents/02-contact-sourcing/) | Select on responsibilities, one human approval |
| [agents/03-messaging/](agents/03-messaging/) | Evidence-only drafts, lessons log |
| [agents/04-crm-and-reporting/](agents/04-crm-and-reporting/) | CRM rules, report templates, reconciliation script + tests |
| [system/](system/) | Today vs target, context architecture, review rubric, experiment record, decision log template |
| [examples/](examples/) | Fictional accounts, contacts, working CRM, drafts, call log |
| [DECISIONS.md](DECISIONS.md) | To be written |

Each agent folder has the same three parts: `README.md` (instructions), `prompt.md`, `sample-output.md`.

## Run the reconciliation script

Python 3.10+, standard library only.

```bash
python3 agents/04-crm-and-reporting/reconcile.py --crm examples/crm.csv --import examples/enrichment-export.csv --approved examples/contacts.csv --suppression examples/suppression.csv --owner founding_ae
```

```bash
python3 -m unittest discover -s agents/04-crm-and-reporting -v
```

---

*All companies, people, and data are fictional. Email domains use the reserved `.example` domain. Tools are named generically.*
