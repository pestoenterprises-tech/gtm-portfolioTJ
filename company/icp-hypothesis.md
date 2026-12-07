# ICP Hypothesis

*This is a hypothesis, not a finding. Every attribute is something we expect to confirm or drop.*

## Target

Mid-market industrial distributors in North America that onboard new suppliers often enough for the process to hurt.

## Scored attributes

Agent 1 scores each attribute 0, 1, or 2. Max score: 14.

| # | Attribute | 2 = strong | 1 = partial | 0 = none | Weight |
|---|---|---|---|---|---|
| 1 | Segment and size | Industrial distributor, 200 to 1,500 employees | Distributor outside range, or hybrid manufacturer/distributor | Not a distributor | x1 |
| 2 | Supplier volume | Evidence of 500+ active suppliers or a broad line card | Mid-size line card | Narrow, few suppliers | x1 |
| 3 | Recent trigger | Line card expansion, acquisition, or ERP change in last 12 months | Older trigger, or hinted at | None found | x2 |
| 4 | Visible onboarding pain | Job posts or public pages that show manual supplier setup | Indirect hints | None found | x1 |
| 5 | Reachability | Warm path or a named owner we can identify | Owner likely exists, not named | No path | x1 |

Weighted max: 2 + 2 + 4 + 2 + 2 = 12, plus up to 2 for evidence freshness (all key sources under 6 months old = 2). Total max: 14.

## Disqualifiers (stop, do not score)

- Already runs a supplier onboarding or supplier management suite.
- Parent company mandates an enterprise procurement suite.
- Under 100 employees.
- Existing relationship owned by someone else (partner, investor, founder). Check the CRM.

## Buyer hypothesis

| Function | Why they might care | What we need to confirm |
|---|---|---|
| Procurement / vendor management | Owns the supplier relationship and the new-line backlog | Do they own the setup process or just the commercial terms? |
| Supplier quality | Chases certificates and expiries | Is expiry tracking a real problem or already solved in a spreadsheet that works? |
| Accounts payable | Collects tax forms and banking details, absorbs payment holds | Does AP have budget or only pain? |
| Operations | Feels delays when a new line cannot ship | Do they ever own the fix? |

## What would change this hypothesis

- Three or more conversations where a different function owns the problem.
- A pattern of disqualifiers we did not predict.
- Triggers that do not correlate with interest in calls.

Changes get logged in [system/context/decision-log.md](../system/context/decision-log.md).
