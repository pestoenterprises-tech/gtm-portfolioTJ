# AI Systems for Go-To-Market: A Founding AE Operating Model

**I design and orchestrate these systems and build them with Claude Code and Codex.**

An agentic outbound system for a new product: four agents, three human approvals, one CRM. The company (Suppa Platform), accounts, people, and data are all fictional.

## The thesis

AI belongs in the sales motion at every stage, but its job changes. When the product is new and the ICP is unproven, AI gives one founding AE the leverage of a team. Once the motion is proven, AI scales it. Knowing which stage you are in is the skill.

We first ran an agentic outbound platform at volume. With the ICP, use cases, and message all unproven at once, it became spray and pray. So we switched: ~50 named accounts, a human picks contacts, agents do the heavy lifting. The platform now does one job, enrichment. AI went from executor to leverage.

## What it does

```mermaid
flowchart TB
    subgraph FIND["Find the right people"]
        direction LR
        A1["1. Account research<br/>score, cite, rank"] --> H1{{"Human:<br/>approve accounts"}}
        H1 --> A2["2. Contact sourcing<br/>responsibilities, not titles"]
        A2 --> H2{{"Human: approve contacts,<br/>before enrichment"}}
        H2 --> E["Enrichment<br/>approved only"]
    end
    subgraph REACH["Reach them"]
        direction LR
        C["4. CRM<br/>protect history,<br/>check suppression"] --> A3["3. Messaging<br/>evidence only"]
        A3 --> H3{{"Human:<br/>approve every message"}}
        H3 --> S["Send, call,<br/>log outcomes"]
        S --> R["4. Reporting"]
    end
    FIND --> REACH
```

Humans approve only where mistakes get expensive: the account, the contacts (before paying to enrich them), and every message (before it can't be unsent). Every reviewer edit is logged with a reason, and repeated reasons become rules the messaging agent loads next time.

## See it work

```bash
python3 demo.py
```

Traces one account through every step, showing what each agent produced and where a human approved. No installs or API keys. Prefer prose? Read [walkthrough.md](walkthrough.md).

**Test it yourself:** [try-it/](try-it/) has a new account, profiles with traps, and an answer key. Your agent runs the system; you make the calls.

**Ask your agent:** open this repo in Claude Code or Codex and ask *"What does this system do, what are the steps, where do humans approve, and what does it take to run?"* [AGENTS.md](AGENTS.md) briefs it.

## Today vs target

Today I run this under IT and GRC limits, so I move data between tools by hand: Sales Navigator to the agent, lists to enrichment, results to the CRM, drafts to Outlook. In the target state those are connectors, approving a message sends it, and data providers like Clay, Apollo, ZoomInfo, Exa, and Parallel feed research directly. **The human approvals are the same in both.** [Details](system/today-vs-target.md).

## Where things are

| | |
|---|---|
| [agents/](agents/) | Four agents, each with instructions, prompt, and sample output |
| [system/](system/) | Today vs target, context architecture, review rubric, experiment record |
| [company/](company/) | Product, ICP hypothesis, use cases |
| [examples/](examples/) | Accounts, contacts, CRM, drafts, call log |

Tests: `python3 -m unittest discover -s agents/04-crm-and-reporting` and `python3 -m unittest test_demo`.
