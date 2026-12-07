# Decision Log Template

One row per decision. Append only. To change a decision, add a new row that supersedes it.

```markdown
| ID | Date | Decision | Why | Revisit when | Supersedes |
|---|---|---|---|---|---|
| D-xx | YYYY-MM-DD | What we will do, in one sentence | The evidence, in one or two sentences. Name sources or people. | The condition that would reopen it | D-yy or n/a |
```

## Rules

- **One decision per row.** If it needs "and", it is two rows.
- **Why is required.** Agents read this to understand rules. Without the why, they will "fix" the rule.
- **Revisit when** is a condition, not a date, where possible.
- **Never edit past rows.** Supersede them.

## What belongs here vs elsewhere

| Goes in the decision log | Goes elsewhere |
|---|---|
| Changes to ICP, buyer, use case, or process | Weekly status: `current-status.md` |
| Experiment outcomes | Message edit lessons: lessons log |
| Adding or removing a human checkpoint | Single account verdicts: accounts.csv |

Example: [context/decision-log.md](context/decision-log.md).
