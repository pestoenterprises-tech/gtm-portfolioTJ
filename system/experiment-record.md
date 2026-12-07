# Experiment Record

The volume phase changed everything at once. This record exists so we change one thing at a time and know what we learned.

## Step 0: Protect the sending domains first

Before testing message quality, make sure deliverability is not the variable.

| Rule | Setting |
|---|---|
| Sending domain | Secondary domain, not the main company domain |
| Warm-up | Two weeks before any prospect sends |
| Batch size | Small batches only. Max 15 new prospects per inbox per day in weeks 1 to 2, 25 after. |
| Pause rule | Pause all sends if bounce rate on a batch goes over 3%, or any spam complaint |
| Verification | Only verified emails. No guessed patterns. |
| Who gets sent to | Only approved, enriched people that pass ownership and suppression checks |

If deliverability is unstable, a message test tells us nothing.

---

## EXP-01: Opening problem for procurement contacts

| Field | Entry |
|---|---|
| **Status** | Running. No decision yet. |
| **Hypothesis** | For procurement and vendor data contacts at accounts with a line card trigger, opening on setup time (UC1) gets more substantive replies than opening on document risk (UC3). |
| **Variable** | The problem in the first two sentences. UC1 vs UC3. |
| **Held constant** | Account tier (approved, score 9+), persona (procurement or vendor data), sender, sending domain, send window (Tue to Thu, 8 to 10am local), length (under 90 words), ask (20-minute call), one follow-up after 4 business days |
| **Assignment** | Alternate by account, not by person, so two people at one account never get different framings |
| **What counts** | A substantive reply: any reply that says something about how they handle supplier setup, positive or negative. Not opens. Not "unsubscribe". |
| **Decision rule** | Decide when each arm has reached 40 unique people. If one arm has at least twice the substantive replies of the other, adopt it as default. If not, keep UC1 (simpler) and log "no clear difference". |
| **Deliberately deferred** | Subject lines, call-to-action type, send time, follow-up count, channel mix (email vs call first), personalization depth. Each one later, one at a time. |
| **Risks** | Small numbers. Account mix may differ between arms. The reviewer may edit one arm more than the other; track edit rate per arm. |
| **Decision** | *(blank until rule is met; logged in decision-log.md)* |

---

## Template

```markdown
## EXP-xx: Name

| Field | Entry |
|---|---|
| Status | |
| Hypothesis | |
| Variable | One thing. |
| Held constant | |
| Assignment | |
| What counts | |
| Decision rule | Written before the test starts. |
| Deliberately deferred | |
| Risks | |
| Decision | |
```
