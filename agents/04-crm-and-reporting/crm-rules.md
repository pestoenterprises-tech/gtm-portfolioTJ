# CRM and Reporting Rules

## Who is in the CRM

Only approved, enriched contacts. By the time someone is in the CRM, a human has approved them in sourcing (adding them to the Sales Navigator lead list) and enrichment has found their email and phone. So there is no "pending" or "rejected" in the CRM. Those live in the sourcing list, [contacts.csv](../../examples/contacts.csv).

Everyone in the CRM gets outreach by default, unless a blocker applies: excluded, suppressed, bounced, or owned by someone else.

## Stage

Where the person is in the outbound funnel. Moves forward only, never back.

| Stage | Means |
|---|---|
| `prospect` | In the CRM; outreach under way or about to start |
| `engaged` | A two-way conversation happened: a real reply or a connected call |
| `meeting` | A meeting is booked |

This repo covers outbound. Further layers (opportunities, deal stages) sit on top once a contact is engaged, and are out of scope here.

## Outcome

The person's latest response. Can change in any direction.

| Outcome | Means | Stage it implies |
|---|---|---|
| `none_yet` | No outreach yet | `prospect` |
| `no_response` | Contacted, nothing back | `prospect` |
| `bounced` | Email bounced. Also set `bounced = yes`. | `prospect` |
| `not_interested` | Said no. If they asked not to be contacted, also exclude. | any |
| `not_now` | Interested later. Note when to follow up. | at least `engaged` |
| `referral` | Pointed us to someone else. Add that person. | at least `engaged` |
| `meeting_booked` | Meeting on the calendar | `meeting` |

## Exclusion reasons

`excluded = yes` means never contact. Every exclusion needs a reason.

| Code | Use when |
|---|---|
| `asked_not_to_contact` | They asked |
| `owned_elsewhere` | Another team or person owns the relationship |
| `left_company` | Left after they were added |
| `wrong_contact` | Turned out not to do the work |
| `partner_or_legal_hold` | Partnership talks, legal, or a founder relationship |

## Rejection reasons (sourcing, before the CRM)

Used in the sourcing list when a human rejects a contact. These people never reach the CRM.

| Code | Use when |
|---|---|
| `responsibility_mismatch` | Title fits, the work does not |
| `no_longer_in_role` | Left the company or changed roles |
| `duplicate` | Same person already in the CRM |
| `owned_elsewhere` | Another team or person owns the relationship |
| `low_evidence` | Only a title, nothing showing responsibility |

## Call outcomes

One code per call, in `call_outcome` (latest call) and in the [call log](../../examples/call-log.csv) (every call).

| Code | Means |
|---|---|
| `no_answer` | Rang out |
| `voicemail` | Left a voicemail |
| `connected_hung_up` | Picked up, ended the call before a conversation |
| `connected_not_interested` | Talked; not interested. Note why, if they said. |
| `connected_not_now` | Talked; interested later. Set outcome `not_now` and note when. |
| `connected_referral` | Talked; pointed us to someone else. Set outcome `referral` and add that person. |
| `connected_meeting` | Talked; meeting booked. Set stage `meeting`, outcome `meeting_booked`. |
| `wrong_number` | Number is bad. Fix before the next call. |

## Notes

`notes` is a running log per contact. One dated line per event, newest last, separated by ` | `:

```text
2026-11-19 email: sent UC2 opener | 2026-11-25 call: connected, referral. Certificate tracking is handled in-house. Dana owns the budget. Will intro.
```

- Every call gets a note: the outcome plus anything they said that bears on the ICP, use case, or buyer.
- Notes are only ever added to. An import never overwrites them.
- Facts about the **account** (not the person) also go into [account context](../../examples/account-context.csv), so research agents can find them.

Today I tell the agent what happened and it writes the note. In the target state, the dialer writes the outcome and the call recorder supplies the transcript. See [today vs target](../../system/today-vs-target.md).

## Message QA rates

Process measures, from the review log. They tell us if the agents are getting better. They are not sales results.

| Rate | Formula | Watch for |
|---|---|---|
| Approved no edit | no-edit drafts / all reviewed drafts | Should rise as lessons become rules |
| Rewrite rate | rewrites / all reviewed drafts | Rising means the agent is missing context |
| Top edit reason | most common reason code this week | Becomes a lessons log rule at 3 |
| Contact approval rate | approved / reviewed contacts | Very high may mean the reviewer is rubber-stamping |

## Data quality checks

Run on every enrichment export and before every report. All of these are in `reconcile.py`.

- Only people approved in sourcing are added. Anyone else in an enrichment export is held back.
- Every stage, outcome, and call outcome is a defined code.
- Stage is not behind outcome (a `meeting_booked` outcome means stage `meeting`).
- Every person has an account and a selection reason.
- Every excluded person has a defined exclusion reason.
- Anyone with activity or an outcome has a last activity date.
- No duplicate people, matched case-insensitively by email, then by name + account.
- Before outreach: owner is the sender, not suppressed, not bounced, not excluded.

## Dry run before any formal readout

Before a leadership readout goes out:

1. Run the script and the data quality checks. Fix or explain every flag.
2. Fill the template from the CRM, not from memory or a tool dashboard.
3. Read it as the audience would. For each number, ask: does this help them decide something?
4. Check that every count is unique people, not rows or touches.
5. One person who did not build it reads it and says what they think it claims. If that differs from what we meant, rewrite.

## What NOT to track as headline metrics

These are easy to count and easy to inflate. They can appear in the operator scorecard as inputs. They never lead a leadership readout.

| Do not headline | Why |
|---|---|
| Emails sent / total touches | Measures effort, rewards spray and pray. The volume phase looked busy on this metric. |
| Contacts enriched or sourced | Measures spend, not progress |
| Open rates | Unreliable because of privacy features in email clients |
| Drafts generated by AI | Measures the tool, not the motion |
| Tool "fit score" averages | A first screen, never a verdict |
| Sequence step counts | More steps is not more learning |
| Rows in the CRM | Duplicates inflate it. Count unique people. |

What leads instead: what we learned about the ICP, use cases, and buyer, and what we decided because of it.
