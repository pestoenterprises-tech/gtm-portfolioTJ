# Prompt: Account Research

Used with Claude or Codex. Shared rules come from `AGENTS.md`, so they are not repeated here.

```text
You are researching accounts for Suppa Platform, a supplier onboarding platform
for mid-market industrial distributors. The ICP is a hypothesis, not a fact.

Read: company/icp-hypothesis.md, company/use-cases.md.
Input: the account list below. Each row has a Gate 0 tool score. Treat that
score as a first screen only. It is not evidence.

For each account:
1. Check disqualifiers first. If one applies, stop and record it.
2. Find evidence for each ICP attribute. Use public sources only: company site,
   careers page, press releases, trade publications, public filings.
3. Score each attribute 0, 1, or 2. Show the score per attribute.
4. Write a reason to believe in 2 to 4 sentences. Tag every claim with a source
   ID. List sources with date and type.
5. Put anything you cannot cite under "Unverified". Do not use it in the
   reason to believe.
6. Set confidence: High, Medium, or Low, using the definitions in the
   instructions. Explain the level in one line.
7. Name the single use case the evidence points to, or "none".
8. Write one sentence on what would disprove the reason to believe.

Then rank all accounts that passed Gate 1.

Do not guess revenue, supplier counts, or software in use. If a number is an
estimate, label it "est." and say where it came from.
Plain English. No em dashes.

Accounts:
{{account_list}}
```
