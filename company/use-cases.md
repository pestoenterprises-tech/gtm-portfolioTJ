# Use Cases

*All four are hypotheses. Messaging picks one per contact, based on evidence. It never stacks them.*

| ID | Use case | Who feels it | Evidence that suggests it | Status |
|---|---|---|---|---|
| UC1 | New supplier setup backlog after line card expansion | Procurement, vendor data, operations | Press release on new lines; job posts for vendor setup roles | Testing |
| UC2 | Expired insurance and quality certificates | Supplier quality | Quality job posts mentioning certificate tracking; customer compliance pages | Testing |
| UC3 | Unverified banking changes and vendor master errors | AP | AP job posts mentioning vendor master upkeep or payment holds | Testing |
| UC4 | Merging two vendor masters after an acquisition | Procurement, AP, IT | Acquisition announcement in last 12 months | Parked: too few accounts |

## UC1: Setup backlog after line card expansion

- **The problem:** Each new supplier means forms, follow-ups, and retyping into the ERP. When a distributor adds many lines at once, setup becomes the bottleneck.
- **Ask, do not assert:** "How long does it take to get a new supplier ready to order today?"
- **Disproof:** They add few suppliers, or setup is already fast.

## UC2: Certificate expiry

- **The problem:** Insurance and quality certificates expire. Someone tracks them in a spreadsheet and finds out late.
- **Ask:** "How do you find out when a supplier's certificate lapses?"
- **Disproof:** Their customers do not ask for certificates, or their ERP already handles it.

## UC3: Banking changes and vendor master hygiene

- **The problem:** Supplier bank detail changes arrive by email. Verification is manual. Errors cause payment holds or worse.
- **Ask:** "What happens when a supplier emails new bank details?"
- **Disproof:** They already have a call-back process that works.

## UC4: Post-acquisition vendor master merge

- **Parked.** Only 3 of ~50 target accounts show a recent acquisition. Not enough to learn from. Revisit in the next account batch.
