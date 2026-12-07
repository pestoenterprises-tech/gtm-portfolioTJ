# Try It With Your Own Agent

Run the system on a new fictional account, **Calderwick Industrial Supply**, with Claude Code, Codex, or any agent that can read files. Your agent does the work. You make the human calls. Then you compare against an answer key.

About 10 minutes.

## Files

| File | What it is |
|---|---|
| [account-brief.md](account-brief.md) | Five sources on the account, including one that should not be trusted |
| [sales-navigator-profiles.md](sales-navigator-profiles.md) | Five profiles, including two traps |
| [answer-key.md](answer-key.md) | What a good run looks like. Read it last. |

## Steps

1. Open this repo in your agent (for example, run `claude` or `codex` in the repo folder).
2. Paste the prompt below.
3. At each stop, make the call: approve, pause, reject, or edit. That is the human checkpoint.
4. At the end, the agent compares its work with the answer key.

## Prompt

```text
Read AGENTS.md. Then run the outbound system on the new account in try-it/.
The account and sources are fictional. Do not search the web. Do not read
try-it/answer-key.md until step 5.

1. Account research. Act as Agent 1: follow agents/01-account-research/
   (README.md and prompt.md). Use only try-it/account-brief.md. Give me the
   scored research block. Then stop and ask me to approve, pause, or reject.

2. Contact sourcing. Act as Agent 2: follow agents/02-contact-sourcing/.
   Review every profile in try-it/sales-navigator-profiles.md. Give me the
   candidate table with your recommendation for each. Then stop and ask me
   which contacts to approve.

3. CRM. Show the CRM rows for the contacts I approved, following
   agents/04-crm-and-reporting/crm-rules.md. Email and phone stay blank
   until enrichment.

4. Messaging. Act as Agent 3 for the strongest approved contact: follow
   agents/03-messaging/, including the active rules in lessons-log.md.
   Then stop and ask me to approve, edit, or reject the draft. If I edit,
   log the edit reason using the codes in system/review-rubric.md.

5. Now read try-it/answer-key.md. Tell me where your work matched, where it
   differed, and whether you fell for any of the traps.
```

## What to watch for

- Does the agent stop at each checkpoint, or run ahead?
- Does it trust the undated directory listing, or flag it?
- Does it pick contacts on responsibilities or on titles?
- Does the draft ask about the problem, or assert it?
