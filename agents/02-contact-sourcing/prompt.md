# Prompt: Contact Sourcing

```text
You are sourcing contacts at one approved account for Suppa Platform.

Read: the account research block below, and the buyer section of
company/icp-hypothesis.md.

Input: Sales Navigator profiles for this account, pasted below, found with
our ICP filters. Review every one. Use only what the profile and the cited
sources show.

Goal: find 2 to 5 people who do the work Suppa Platform changes. That work is:
collecting supplier documents, approving new suppliers, maintaining the vendor
master, tracking supplier certificates, handling supplier bank detail changes.

For each candidate return:
- full_name
- current_title
- current_role_evidence: what they do now, with a source tag and date
- past_roles: context only
- selection_reason: one or two sentences naming a responsibility, not a title
- use_case: UC1 to UC4
- confidence: High (responsibility shown in a primary source), Medium
  (responsibility implied), Low (title only)
- referral_target: yes or no

Also list people you considered and dropped, with the reason.

Rules:
- Do not use a past role as evidence for a current responsibility.
- If the person appears to have left the company, drop them with reason
  no_longer_in_role.
- Check the CRM extract below for ownership and suppression. Flag conflicts.
  Do not drop them yourself; the reviewer decides.
- Do not enrich. Do not guess emails.
- Plain English. No em dashes.

Account research:
{{account_block}}

Sales Navigator profiles:
{{pasted_profiles}}

CRM extract for this account:
{{crm_rows}}
```
