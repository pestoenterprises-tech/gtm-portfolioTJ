# Review Rubric

Three checkpoints, three rubrics. Every decision is logged with a reason. A decision without a reason teaches the agents nothing.

## Accounts

| Verdict | When | What happens next |
|---|---|---|
| **Approve** | Passes disqualifiers, has a cited trigger or pain, and a plausible way in | Goes to Agent 2 |
| **Pause** | Fits the segment, but evidence is thin or the timing is wrong | Stays in the list with a revisit trigger, e.g. "new press release" |
| **Reject** | Hits a disqualifier, or evidence contradicts the ICP | Logged with reason; never re-researched in this phase |

Reviewer checks: Is every claim sourced? Is the confidence level honest? Would I bet a week of outreach on this reason to believe?

## Contacts

Reviewed once, before enrichment.

| Verdict | When | What happens next |
|---|---|---|
| **Approve** | Selection reason names a real responsibility, with evidence of the current role | Added to the Sales Navigator lead list, then enriched, then into the CRM |
| **Pause** | Right person, wrong route. Usually a senior person better reached by referral. | Held as referral target |
| **Reject** | Title-only match, past role only, left the company, owned elsewhere, or suppressed | Logged in the sourcing list with a [rejection reason](../agents/04-crm-and-reporting/crm-rules.md#rejection-reasons-sourcing-before-the-crm). Never reaches the CRM. |

Reviewer checks: Is this a responsibility or a title? Is the evidence current? Would this person know the answer to our one question?

## Messages

Every draft, before any send.

| Outcome | Definition |
|---|---|
| **Approved, no edit** | Sent as written |
| **Minor edit** | Under ~20% of words changed. Meaning unchanged. |
| **Major edit** | Claim, problem framing, or ask changed |
| **Rewrite** | Draft discarded; reviewer wrote it, or the agent redrafts from scratch |

**Log an edit reason every time,** even for minor edits. Multiple codes allowed.

### Edit reason codes

| Code | Means |
|---|---|
| `unsupported_claim` | States something the evidence does not show |
| `invented_fact` | States something with no source at all. Serious: review the run. |
| `wrong_problem` | Use case does not fit the person's responsibility |
| `wrong_person` | Message should go to someone else at the account |
| `jargon` | Our words, not the buyer's |
| `tone` | Flattery, pressure, or sounds automated |
| `too_long` | Over 90 words or more than one question |
| `weak_ask` | Unclear what we want from them |
| `factual_error` | Sourced but wrong (name, company, date) |

### Log format

```text
date | contact | outcome | reason code(s) | what changed, one line
```

Entries go to [agents/03-messaging/lessons-log.md](../agents/03-messaging/lessons-log.md). Three of the same reason becomes an active rule.
