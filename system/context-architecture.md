# Context Architecture

**Problem:** A founding motion runs for months. Agents start every session with no memory. If you paste everything in each time, the agent gets slower, more expensive, and more likely to follow an old rule or a stale fact.

**Design:** a few small files, each with one job, and a routing table that says which files each task loads.

## The files

All live in [system/context/](context/).

| File | Job | Changes | Written by |
|---|---|---|---|
| [`AGENTS.md`](context/AGENTS.md) | The rules every agent follows | Rarely, by decision | Human |
| [`CLAUDE.md`](context/CLAUDE.md) | One line: read `AGENTS.md` | Never | Human |
| [`mandate.md`](context/mandate.md) | What we are trying to learn, what is out of scope, what "done" means | Per phase | Human |
| [`current-status.md`](context/current-status.md) | Where things stand right now | Weekly, **overwritten** | Agent drafts, human confirms |
| [`decision-log.md`](context/decision-log.md) | What we decided and why | **Append only** | Human, agent may draft |

Plus the working files each agent owns: the CRM, the account context, the lessons log, the research blocks. Account context matters most for cost: a fact found once is stored with its source and date, and agents read it instead of searching again.

## Why it is built this way

**One rules file for two tools.** Claude Code reads `CLAUDE.md`. Codex reads `AGENTS.md`. If each had its own copy of the rules, they would drift within a week and the two tools would behave differently on the same task. So the rules live in `AGENTS.md`, and `CLAUDE.md` points to it. One edit, both tools.

**Status, mandate, and decisions are separate files** because they change at different speeds and in different ways:

- The mandate changes once a phase. Mixing it with weekly status buries it.
- Status is overwritten. Old status is noise; if it matters, it became a decision.
- Decisions are appended and never edited. Agents need the *why* behind a rule, or they will "fix" it.

**Read only what the task needs.** A drafting task does not need the CRM. A CRM merge does not need the messaging lessons. Smaller context means fewer wrong turns, lower cost, and the rules that matter stay near the top instead of buried at token 80,000.

## Routing: read only what the task needs

| Task | Loads | Does not load |
|---|---|---|
| Account research (Agent 1) | AGENTS.md, icp-hypothesis.md, use-cases.md | CRM, lessons log, drafts |
| Contact sourcing (Agent 2) | AGENTS.md, one account block, buyer section of icp-hypothesis.md, CRM rows for that account | Other accounts, lessons log |
| Messaging (Agent 3) | AGENTS.md, one contact row, one account block, use-cases.md, lessons log **active rules only** | CRM, other accounts, lessons log history |
| CRM merge (Agent 4) | AGENTS.md, crm-rules.md, CRM, enrichment export, sourcing list, suppression | Research, drafts |
| Weekly report (Agent 4) | AGENTS.md, current-status.md, CRM, review log, call log, template | Research blocks |
| Leadership readout | AGENTS.md, mandate.md, decision-log.md, current-status.md, CRM, template | Drafts, lessons log detail |
| Start of any new session | AGENTS.md, current-status.md | Everything else until the task is known |

## A week in the life

| Day | What happens to the context files |
|---|---|
| Monday | New session loads `AGENTS.md` + `current-status.md`. Knows the batch, the open questions, the next actions. |
| Tuesday | Reviewer edits three drafts for `unsupported_claim`. Lessons log adds R-03. Next Agent 3 run loads it automatically. |
| Wednesday | Tom Brekke's call says quality is not the owner. Human logs decision D-04 in `decision-log.md`. |
| Friday | Agent drafts a new `current-status.md` from the CRM and the week's decisions. Human confirms. Old status is gone; the decision stays. |

## Same rules for Claude and Codex in practice

The system is model agnostic. I point Claude or Codex at any step: research, profile review, drafting, CRM updates, or code like the reconciliation script. Both read the same `AGENTS.md`, so a rule like "never invent proof points" or "imports never overwrite activity" holds regardless of which tool ran the task.
