# Messaging Lessons Log

Fed by reviewer edit reasons. Every edited draft adds an entry. When one reason appears three times, it becomes an **active rule** that Agent 3 loads on every run. Rules can be retired if the reviewer stops seeing the problem.

## Active rules (Agent 3 loads this section only)

| ID | Rule | Created from | Since |
|---|---|---|---|
| R-01 | Do not open with a compliment about the company. Open with the fact. | L-01, L-03, L-04 | 2026-11-10 |
| R-02 | Say "supplier setup", not "supplier onboarding lifecycle" or "vendor enablement". Use the words buyers use. | L-02, L-05, L-06 | 2026-11-14 |
| R-03 | A job post shows hiring, not pain. When the evidence is a job post, ask about the problem; never assert it. | L-07 plus two earlier `unsupported_claim` edits (L-03, L-05) | 2026-11-19 |

## Retired rules

| ID | Rule | Why retired |
|---|---|---|
| R-00 | Always mention the ERP by name. | We rarely know the ERP for sure. Led to guesses. Retired 2026-11-12. |

## Entries

| ID | Date | Contact | Outcome | Reason code | What the reviewer changed | Counts toward |
|---|---|---|---|---|---|---|
| L-01 | 2026-11-06 | Rafe Domingo (A03) | Minor edit | `tone` | Cut "Congrats on the impressive growth" opener | R-01 |
| L-02 | 2026-11-06 | Rafe Domingo (A03) | Minor edit | `jargon` | "onboarding lifecycle" to "supplier setup" | R-02 |
| L-03 | 2026-11-07 | Hollis Brandt (A02) | Major edit | `unsupported_claim`, `tone` | Removed "your certificate tracking is a mess"; removed opener praise | R-01, R-03 |
| L-04 | 2026-11-07 | Wren Lattimore (A05) | Minor edit | `tone` | Cut "Love what Olstead is doing" | R-01 |
| L-05 | 2026-11-12 | Wren Lattimore (A05) | Major edit | `unsupported_claim`, `jargon` | Removed claim that setup "takes weeks"; replaced "vendor enablement" | R-02, R-03 |
| L-06 | 2026-11-13 | Hollis Brandt (A02) | Minor edit | `jargon` | "supplier lifecycle" to "supplier documents" | R-02 |
| L-07 | 2026-11-18 | Marcus Feld (A01) | Minor edit | `unsupported_claim` | "struggling to keep up" turned into a question | R-03 |
| L-08 | 2026-11-18 | Tom Brekke (A01) | Approved no edit | n/a | n/a | n/a |
| L-09 | 2026-11-18 | Priya Raman (A01) | Minor edit | `too_long` | Cut a second question | watching (1 of 3) |

## Reason codes

Defined in [system/review-rubric.md](../../system/review-rubric.md#edit-reason-codes).
