# Examples

All fictional. Email domains use the reserved `.example` domain.

| File | What it is | Made by |
|---|---|---|
| [accounts.csv](accounts.csv) | 8 accounts from the ~50 named list, with gate reached, score, confidence, verdict | Agent 1 + human |
| [contacts.csv](contacts.csv) | The sourcing list: candidates with role evidence, selection reason, approval decision. Rejected people stay here and never reach the CRM. | Agent 2 + human |
| [crm.csv](crm.csv) | The working CRM: approved, enriched contacts only, with stage, outcome, email and call counts, call outcome, and a dated notes log. | Agent 4 |
| [enrichment-export.csv](enrichment-export.csv) | Waterfall enrichment output for approved contacts (emails, phones). Would damage the CRM if merged naively. | Enrichment platform |
| [account-context.csv](account-context.csv) | One sourced fact per row, with today's provider and the target provider | Agents 1 and 4 |
| [suppression.csv](suppression.csv) | Domains and emails that must never be contacted | Human |
| [drafts.md](drafts.md) | Three drafts with review outcomes and edit reasons | Agent 3 + human |
| [call-log.csv](call-log.csv) | Calls with type, priority, outcome, next step | AE |

Try it:

```bash
python3 agents/04-crm-and-reporting/reconcile.py --crm examples/crm.csv --import examples/enrichment-export.csv --approved examples/contacts.csv --suppression examples/suppression.csv --owner founding_ae
```
