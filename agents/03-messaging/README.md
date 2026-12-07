# Agent 3: Messaging

**Job:** Draft a short first message to one approved contact, grounded only in evidence from the research.

**Loads:** `AGENTS.md`, the contact row, the account research block, `company/use-cases.md`, and [lessons-log.md](lessons-log.md) (active rules only).
**Output:** a draft plus a short evidence trail. See [sample-output.md](sample-output.md).
**Human checkpoint after:** every draft is reviewed before any send ([rubric](../../system/review-rubric.md#messages)).

## Order of work

1. **Choose the problem first.** Pick one use case that matches both the account evidence and the contact's responsibility. Write down why. If none fits, stop and say so.
2. **List the evidence you will use.** Only items with a source tag from Agent 1 or Agent 2.
3. **Then write.**

## Rules

| Rule | Why |
|---|---|
| Draft only from evidence in the research. | Anything else is a guess dressed as a fact. |
| Preserve uncertainty. If the evidence is indirect, ask, do not assert. | "Are you seeing..." beats "You are struggling with..." when all we have is a job post. |
| Never invent facts, proof points, or customer names. | We have no customers. Any proof point would be false. |
| Plain English. No jargon, no em dashes. | Buyers in distribution read fast and distrust polish. |
| Under 90 words. One question. One ask. | Short enough to answer on a phone. |
| Say what Suppa Platform does in one plain sentence. | They should know why we are writing. |
| Never mention the research process or the AI. | It is about them, not us. |

## Human review and the lessons log

Every draft gets one of four outcomes: approved no edit, minor edit, major edit, rewrite. Every edit gets a reason code.

Edit reasons feed [lessons-log.md](lessons-log.md). When the same reason shows up three times, it becomes an active rule that this agent loads on every run. That is how the agent improves over weeks without retraining anything: the reviewer's edits become instructions.

## What this agent does not do

- Send. Sending happens after review, in small batches ([experiment record](../../system/experiment-record.md)).
- Write sequences of 6 follow-ups. One message, one follow-up, then a call.
