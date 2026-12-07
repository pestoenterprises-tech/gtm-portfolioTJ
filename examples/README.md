# Examples

All fictional. Email domains use the reserved `.example` domain.

| File | What it is | Made by |
|---|---|---|
| [accounts.csv](accounts.csv) | 8 accounts from the ~50 named list, with gate reached, score, confidence, verdict | Agent 1 + human |
| [contacts.csv](contacts.csv) | Sourcing candidates with role evidence, selection reason, approval decision | Agent 2 + human |
| [crm.csv](crm.csv) | The working CRM. Single source of truth. | Agent 4 |
| [new-import.csv](new-import.csv) | An enrichment re-run that would damage the CRM if merged naively | Enrichment tool |
| [suppression.csv](suppression.csv) | Domains and emails that must never be contacted | Human |
| [drafts.md](drafts.md) | Three drafts with review outcomes and edit reasons | Agent 3 + human |
| [call-log.csv](call-log.csv) | Calls with type, priority, outcome, next step | AE |

Try it:

```bash
python3 agents/04-crm-and-reporting/reconcile.py --crm examples/crm.csv --import examples/new-import.csv --suppression examples/suppression.csv --owner founding_ae
```
