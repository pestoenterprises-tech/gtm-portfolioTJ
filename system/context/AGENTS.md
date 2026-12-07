# AGENTS.md: Shared Rules

*Read by Codex directly and by Claude via `CLAUDE.md`. One file so the two never drift. The system is model agnostic: any step can run on either.*

## Start of every session

1. Read this file and `current-status.md`.
2. Identify the task. Load only the files the routing table in `system/context-architecture.md` lists for it.

## Truth and evidence

- Never invent facts, numbers, proof points, quotes, or customer names. Suppa Platform has no customers.
- Every claim about an account or person needs a source tag. No source, no claim.
- Keep uncertainty visible. If evidence is indirect, say "suggests", or ask.
- A tool or AI "high fit" label is a first screen, never a verdict.
- Current role and past roles are separate. Never use a past role as evidence for a current responsibility.

## Human checkpoints

Stop and wait for a human at exactly these points:

1. Account verdict (approve / pause / reject).
2. Contact approval, once, before enrichment.
3. Every message, before send.
4. Dry run, before any formal readout.

Do not add checkpoints elsewhere. Do not skip these.

## CRM

- The working CRM is the single source of truth. Only approved, enriched contacts are in it.
- Every contact has a stage (`prospect`, `engaged`, `meeting`; forward only), an outcome, and a dated notes log.
- An enrichment export never overwrites stage, outcome, owner, activity counts, call outcomes, notes, exclusions, or bounces. Use `reconcile.py`.
- Log every email, call, and update as a dated note. Use defined call outcome codes.
- Store account facts in account context with source and date. Read it before searching again.
- Check ownership, suppression, bounces, and exclusions before any outreach.
- Count unique people.
- Referrals before cold calls.

## Writing

- Plain English. Short sentences. No em dashes. No buzzwords.
- Use the buyer's words ("supplier setup"), not ours.

## Logs

- Every reviewer edit gets a reason code. Agent 3 loads active rules from its lessons log.
- Decisions go in `decision-log.md`, append only. Status goes in `current-status.md`, overwritten weekly.
