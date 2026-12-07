# Sample Output: Contact Sourcing

*Account: Varnholt Fluid Power (A01). Six Sales Navigator profiles pasted in for review. Fictional people and sources.*

## Candidates

| Name | Current title | Current role evidence | Past roles (context only) | Selection reason | UC | Conf. | Human |
|---|---|---|---|---|---|---|---|
| Marcus Feld | Vendor Data Manager | Hiring manager on Vendor Data Specialist posting; posting describes collecting W-9s and banking forms [S3] | Buyer at a regional electrical distributor | Owns the team that sets up new suppliers by hand. Feels the line card expansion first. | UC1 | High | **Approve** |
| Priya Raman | Accounts Payable Manager | Profile: "vendor master maintenance, supplier payment holds" [S4] | AP Specialist at Varnholt | Owns bank detail changes and payment holds for new suppliers. | UC3 | Medium | **Approve** |
| Tom Brekke | Director of Quality | Spoke at a regional distributor quality forum on "supplier certificate tracking" [S5] | Quality Engineer, Varnholt | Tracks supplier quality certificates. Can confirm whether expiry is a real problem. | UC2 | High | **Approve** |
| Dana Whitlock | VP Supply Chain | Team page lists procurement, vendor data, and quality as reports [S1] | Director of Procurement, Varnholt | Senior owner across all three functions. Better reached through a colleague. | UC1 | Medium | **Pause** (referral target) |

## Considered and dropped

| Name | Title | Why dropped | Reviewer agreed |
|---|---|---|---|
| Kelsey Ardmore | Procurement Analyst | Title matches. Current duties are pricing and margin analysis [S4]. Past role at a software vendor is not relevant. | Yes, reject: `responsibility_mismatch` |
| Glen Hatterly | Director of Procurement | Profile shows a move to another company in 2026-08 [S4]. Title on the tool export is stale. | Yes, reject: `no_longer_in_role` |

## Checks

- CRM ownership: no other owner on A01. Clear.
- Suppression: no matches. Clear.

## Reviewer note

> Approve Marcus, Priya, Tom. Pause Dana; I want an intro from Tom or Marcus, not a cold email to the VP. Glen would have been our top pick by title. Good catch.

Next: the three approved contacts go on the Sales Navigator lead list. Only that list goes to enrichment, then into the CRM.
