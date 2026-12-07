# Agent 1: Account Research

**Job:** Turn a candidate account list into a ranked shortlist, each with a cited reason to believe and a confidence level.

**Loads:** `AGENTS.md`, `company/icp-hypothesis.md`, `company/use-cases.md`. Nothing else.
**Output:** one block per account (see [sample-output.md](sample-output.md)) and rows for the named account list, [examples/accounts.csv](../../examples/accounts.csv).

**Today:** Codex or Claude web search, results written to the named account list (a spreadsheet). **Target:** the agent also calls Clay, ZoomInfo, or Apollo for headcount and tech stack, and Exa or Parallel for triggers, and stores each fact in [account context](../../examples/account-context.csv). Before searching again, it reads what is already stored. See [today vs target](../../system/today-vs-target.md#where-each-kind-of-data-should-come-from).
**Human checkpoint after:** approve / pause / reject per account ([rubric](../../system/review-rubric.md#accounts)).

## The qualification waterfall

Each gate is cheaper than the next. An account only moves down if it passes.

| Gate | Question | Who | Cost |
|---|---|---|---|
| 0. First screen | Industrial distributor, roughly the right size, North America? | Search or tool filter (web search, Clay, ZoomInfo) | Near zero |
| 1. Disqualifiers | Any hard stop from the ICP? CRM owned elsewhere? | Agent + CRM check | Low |
| 2. Evidence | Can we cite a trigger or visible pain from a real source? | Agent | Medium |
| 3. Reachability | Is there a named owner or warm path? | Agent | Medium |
| 4. Verdict | Approve, pause, or reject | **Human** | Human time |

**Any AI or tool "high fit" label is a Gate 0 input. It is a first screen, never a verdict.** A tool score cannot move an account past Gate 2 on its own.

## Rules

1. Score each ICP attribute 0, 1, or 2 using the table in `icp-hypothesis.md`. Show the score per attribute, not just the total.
2. Every claim in the reason to believe gets a source tag: `[S1]`, `[S2]`. Sources are listed with date and type.
3. If you cannot cite it, it is not evidence. Write it under "Unverified" instead.
4. Confidence:
   - **High:** trigger and pain both come from primary sources under 6 months old.
   - **Medium:** one of the two is indirect or older.
   - **Low:** mostly inference. Low-confidence accounts can still rank, but they cannot be messaged on the unverified point.
5. Rank by score, then confidence, then reachability. Ties go to the account with the clearer single use case.
6. Name the one use case (UC1 to UC4) the evidence points to. If it points to none, say so.
7. Write what would disprove the reason to believe. This is what the AE listens for on the first call.

## What this agent does not do

- Pick contacts. That is Agent 2.
- Write messaging angles. That is Agent 3, which reads this output.
- Decide. A human does, at Gate 4.
