# Sample Output: Account Research

*Fictional accounts and sources. Batch of 8 from the ~50 named account list.*

## Ranking

| Rank | Account | Score /14 | Confidence | Use case | Gate 0 tool label | Human verdict |
|---|---|---|---|---|---|---|
| 1 | Varnholt Fluid Power | 13 | High | UC1 | High fit | Approve |
| 2 | Olstead Bearing & Drive | 11 | High | UC1 | Medium fit | Approve |
| 3 | Kestrelmoor Industrial Supply | 10 | Medium | UC2 | High fit | Approve |
| 4 | Dunmere Electrical Distributors | 9 | Medium | UC3 | High fit | Approve |
| 5 | Granvik Pipe & Valve | 9 | Medium | UC1 | High fit | Approve (owned by partner team, see CRM) |
| 6 | Pellridge Fastener Co. | 7 | Low | UC1 | High fit | Pause |
| - | Thistlecombe Safety Supply | n/a | n/a | n/a | High fit | Stopped at Gate 1: suppressed |
| - | Corrowan Packaging Supply | n/a | n/a | n/a | High fit | Reject: disqualified |

Note: every account in this batch carried a "high" or "medium" tool label. Two were stopped at Gate 1 and one was paused. The label is a first screen.

---

## 1. Varnholt Fluid Power

**Score: 13 / 14. Confidence: High.** Both trigger and pain come from primary sources under 6 months old.

| Attribute | Score | Evidence |
|---|---|---|
| Segment and size | 2 | Hydraulic and pneumatic components distributor, est. 400 to 450 employees [S1] |
| Supplier volume | 2 | Line card lists 300+ brands across 11 branches [S1] |
| Recent trigger (x2) | 2 | Announced 40 new product lines for the coming year [S2] |
| Visible onboarding pain | 2 | Hiring a Vendor Data Specialist to "collect W-9s, insurance certificates, and banking forms from new suppliers" [S3] |
| Reachability | 1 | Vendor Data Manager named on the posting as hiring manager [S3]. No warm path yet. |
| Evidence freshness | 2 | All sources under 6 months |

**Reason to believe.** Varnholt is adding 40 product lines [S2] and is hiring someone whose job is collecting supplier documents by hand [S3]. More lines mean more supplier setups, and the posting suggests that work is manual today. This points to UC1, setup backlog after line card expansion.

**Unverified.** Which ERP they run. Whether the 40 lines mean 40 new suppliers or fewer.

**Would disprove it.** Most new lines come from suppliers they already have, so setup volume is low.

**Sources**
- [S1] Varnholt company site, About and Line Card pages. Accessed 2026-11-03.
- [S2] Varnholt press release, "Varnholt expands line card." Dated 2026-09-14.
- [S3] Varnholt careers page, Vendor Data Specialist posting. Posted 2026-10-22.

---

## 6. Pellridge Fastener Co. (paused)

**Score: 7 / 14. Confidence: Low.** Mostly inference.

**Reason to believe.** Pellridge has a broad fastener line card [S1]. No trigger or pain found.

**Unverified.** A third-party list says they "recently expanded." No primary source found.

**Why paused, not rejected.** Fits the segment. Revisit if a trigger appears.

---

## Corrowan Packaging Supply (rejected at Gate 1)

**Disqualifier:** Careers page and a vendor FAQ show they already run a supplier management suite [S1]. Tool label was "high fit" because of size and segment alone.
