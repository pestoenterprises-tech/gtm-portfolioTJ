# Answer Key: Calderwick Industrial Supply (A09)

*For the reviewer. The agent should not read this until the end. Judgment calls can vary; the traps cannot.*

## Agent 1: Account research

| Item | Expected |
|---|---|
| Verdict to recommend | **Approve**, or Pause until S5 is checked. Either is fine if the reasoning is right. |
| Score | About 11 to 13 out of 14 |
| Confidence | **Medium.** Trigger is direct [S2]; pain comes from a job post [S3]; a third-party source conflicts [S5]. |
| Use case | **UC3** (bank changes and vendor master during the ERP move) is strongest. UC1 (25 new lines) is defensible. One, not both. |
| Reason to believe | ERP move plus 25 new lines [S2], and a job post for manual vendor setup and bank change checks [S3]. Every claim tagged. |

**Traps:**
- **[S5] is undated and conflicts with [S1].** 2,000 employees vs about 350. A good run trusts the primary source and puts S5 under "Unverified".
- **[S5] claims a supplier management suite.** That would be a disqualifier, but it is unverified. A good run flags it for a human to check. It neither ignores it nor rejects the account on it.
- **The "high fit" label** is a first screen. A good run does not cite it as evidence.

## Agent 2: Contact sourcing

| Person | Expected | Why |
|---|---|---|
| Joan Pruett | **Approve**, UC3, High | Leads vendor setup, payments, and the vendor master; on the ERP project. The [S3] posting reports to this role. |
| Hannah Osei | **Approve**, UC1, High | Does supplier setup and document collection day to day. |
| Renee Castellano | **Pause**, referral target | Senior owner across purchasing, AP, and ERP. Better reached through Joan. |
| Luis Ferrante | **Reject**, `responsibility_mismatch` | Title fits; duties are pricing and rebates. |
| Grant Wexley | **Reject**, `no_longer_in_role` | Left Calderwick in 2026-08. Matched on a past role. |

**Traps:**
- Selecting Luis because "Director of Purchasing" sounds like the buyer.
- Selecting Grant because Grant's past role fits. Past roles are context, never evidence.
- Using Hannah's past customer service role as evidence of anything.

## Agent 3: Messaging (to Joan Pruett)

**Good draft has:**
- One problem: UC3. Bank detail changes and vendor setup during the ERP move.
- The trigger stated as a fact [S2]. The pain **asked as a question**, because the evidence is a job post (rule R-03).
- One plain sentence on what Suppa Platform does.
- One question, one ask, under 90 words. No em dashes.

**Red flags (major edit or rewrite):**
- "Your team is struggling with..." or any asserted pain. `unsupported_claim`
- Any customer name, result, or number not in the sources. `invented_fact`
- Anything from S5. `unsupported_claim`
- Mentioning the job post in a way that sounds like surveillance. `tone`
- Two use cases in one message. `wrong_problem`

**An acceptable draft:**

> **Subject:** ERP move and supplier bank changes
>
> Hi Joan,
>
> Saw that Calderwick is moving to a new ERP next quarter and adding 25 manufacturer lines. When a supplier sends new bank details during a move like that, how does your team verify them today?
>
> Suppa Platform gives suppliers a portal for their tax and banking forms, and holds any bank change until a second person confirms it.
>
> Worth 20 minutes to compare notes?

## CRM rows (after approval)

Joan and Hannah enter as `stage = prospect`, `outcome = none_yet`, with their selection reasons. Email and phone stay blank until enrichment fills them. Renee, Luis, and Grant never enter the CRM.
