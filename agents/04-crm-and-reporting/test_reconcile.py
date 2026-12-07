"""Tests for reconcile.py. Run: python3 -m unittest discover -s agents/04-crm-and-reporting -v"""

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
EXAMPLES = os.path.join(HERE, "..", "..", "examples")

import reconcile as rc  # noqa: E402


def crm_row(**overrides):
    row = {
        "person_id": "P001", "full_name": "Ana Example", "email": "ana@acme.example",
        "account_id": "A01", "company": "Acme Supply", "current_title": "AP Manager",
        "owner": "founding_ae", "status": "contacted", "rejection_reason": "",
        "selection_reason": "Owns supplier bank changes", "source": "sourcing_agent",
        "last_activity_date": "2026-11-20", "emails_sent": "2", "calls_made": "1", "excluded": "no",
        "bounced": "no", "call_outcome": "voicemail", "notes": "",
    }
    row.update(overrides)
    return row


def kinds(issues):
    return [i.kind for i in issues]


class MergeRules(unittest.TestCase):
    def test_import_never_overwrites_status_activity_or_call_outcome(self):
        imported = [{"full_name": "Ana Example", "email": "ana@acme.example", "account_id": "A01",
                     "status": "new", "emails_sent": "0", "calls_made": "0", "call_outcome": "none"}]
        merged, issues = rc.reconcile([crm_row()], imported)
        self.assertEqual(merged[0]["status"], "contacted")
        self.assertEqual(merged[0]["emails_sent"], "2")
        self.assertEqual(merged[0]["calls_made"], "1")
        self.assertEqual(merged[0]["call_outcome"], "voicemail")
        self.assertEqual(kinds(issues).count("protected_field_kept"), 4)

    def test_bounce_cannot_be_cleared_by_import(self):
        imported = [{"full_name": "Ana Example", "email": "ana@acme.example", "account_id": "A01", "bounced": "no"}]
        merged, _ = rc.reconcile([crm_row(bounced="yes")], imported)
        self.assertEqual(merged[0]["bounced"], "yes")

    def test_import_can_set_bounce(self):
        imported = [{"full_name": "Ana Example", "email": "ana@acme.example", "account_id": "A01", "bounced": "yes"}]
        merged, issues = rc.reconcile([crm_row()], imported)
        self.assertEqual(merged[0]["bounced"], "yes")
        self.assertIn("flag_set", kinds(issues))

    def test_exclusion_cannot_be_cleared_by_import(self):
        imported = [{"full_name": "Ana Example", "email": "ana@acme.example", "account_id": "A01", "excluded": "no"}]
        merged, _ = rc.reconcile([crm_row(excluded="yes", status="do_not_contact")], imported)
        self.assertEqual(merged[0]["excluded"], "yes")
        self.assertEqual(merged[0]["status"], "do_not_contact")

    def test_blank_email_is_filled(self):
        imported = [{"full_name": "Ana Example", "email": "ana@acme.example", "account_id": "A01"}]
        merged, issues = rc.reconcile([crm_row(email="")], imported)
        self.assertEqual(merged[0]["email"], "ana@acme.example")
        self.assertIn("filled_blank", kinds(issues))

    def test_changed_title_is_flagged_not_written(self):
        imported = [{"full_name": "Ana Example", "email": "ana@acme.example", "account_id": "A01",
                     "current_title": "Controller"}]
        merged, issues = rc.reconcile([crm_row()], imported)
        self.assertEqual(merged[0]["current_title"], "AP Manager")
        self.assertIn("changed_needs_review", kinds(issues))

    def test_match_by_name_and_account_when_email_differs(self):
        imported = [{"full_name": "ana  EXAMPLE", "email": "a.example@acme.example", "account_id": "A01"}]
        merged, issues = rc.reconcile([crm_row(bounced="yes")], imported)
        self.assertEqual(len(merged), 1)
        self.assertEqual(merged[0]["email"], "ana@acme.example")
        self.assertIn("new_email_for_bounced", kinds(issues))

    def test_new_person_enters_pending_approval(self):
        imported = [{"full_name": "Ben New", "email": "ben@acme.example", "account_id": "A01", "status": "approved"}]
        merged, issues = rc.reconcile([crm_row()], imported)
        self.assertEqual(merged[1]["status"], "pending_approval")
        self.assertEqual(merged[1]["person_id"], "P002")
        self.assertIn("new_person", kinds(issues))

    def test_duplicate_in_import_counted_once(self):
        imported = [
            {"full_name": "Ben New", "email": "ben@acme.example", "account_id": "A01"},
            {"full_name": "Ben New", "email": "BEN@Acme.example ", "account_id": "A01"},
        ]
        merged, issues = rc.reconcile([crm_row()], imported)
        self.assertEqual(len(merged), 2)
        self.assertEqual(rc.unique_people(merged), 2)
        self.assertIn("duplicate_in_import", kinds(issues))

    def test_source_rows_are_not_mutated(self):
        crm = [crm_row(email="")]
        rc.reconcile(crm, [{"full_name": "Ana Example", "email": "ana@acme.example", "account_id": "A01"}])
        self.assertEqual(crm[0]["email"], "")


class OutreachChecks(unittest.TestCase):
    def test_suppressed_domain_blocks(self):
        sup = [{"type": "domain", "value": "acme.example"}]
        issues = rc.outreach_blockers([crm_row(status="approved")], sup, "founding_ae")
        self.assertEqual(kinds(issues), ["suppressed"])

    def test_suppressed_email_blocks(self):
        sup = [{"type": "email", "value": "ANA@acme.example"}]
        issues = rc.outreach_blockers([crm_row(status="approved")], sup, "founding_ae")
        self.assertEqual(kinds(issues), ["suppressed"])

    def test_other_owner_blocks(self):
        issues = rc.outreach_blockers([crm_row(status="approved", owner="partner_team")], [], "founding_ae")
        self.assertEqual(kinds(issues), ["owned_by_other"])

    def test_rejected_people_are_not_checked(self):
        issues = rc.outreach_blockers([crm_row(status="rejected", owner="someone_else")], [], "founding_ae")
        self.assertEqual(issues, [])


class DataQuality(unittest.TestCase):
    def test_clean_row_has_no_issues(self):
        self.assertEqual(rc.data_quality([crm_row()]), [])

    def test_rejected_without_reason(self):
        self.assertIn("missing_rejection_reason", kinds(rc.data_quality([crm_row(status="rejected")])))

    def test_invalid_status(self):
        self.assertIn("invalid_status", kinds(rc.data_quality([crm_row(status="hot")])))

    def test_active_status_without_activity(self):
        self.assertIn("status_without_activity", kinds(rc.data_quality([crm_row(last_activity_date="")])))

    def test_duplicate_person(self):
        rows = [crm_row(), crm_row(person_id="P002", email="ANA@acme.example")]
        self.assertIn("duplicate_person", kinds(rc.data_quality(rows)))

    def test_invalid_call_outcome(self):
        self.assertIn("invalid_call_outcome", kinds(rc.data_quality([crm_row(call_outcome="went ok")])))

    def test_dnc_must_be_excluded(self):
        row = crm_row(status="do_not_contact", rejection_reason="asked_not_to_contact")
        self.assertIn("dnc_not_excluded", kinds(rc.data_quality([row])))


class ExampleData(unittest.TestCase):
    """Runs on the fictional CRM in examples/."""

    def setUp(self):
        self.crm = rc.load_csv(os.path.join(EXAMPLES, "crm.csv"))
        self.imported = rc.load_csv(os.path.join(EXAMPLES, "enrichment-export.csv"))
        self.sup = rc.load_csv(os.path.join(EXAMPLES, "suppression.csv"))
        self.merged, self.issues = rc.reconcile(self.crm, self.imported)
        self.by_name = {r["full_name"]: r for r in self.merged}

    def test_unique_people(self):
        self.assertEqual(rc.unique_people(self.crm), 13)
        self.assertEqual(rc.unique_people(self.merged), 14)

    def test_history_survives_import(self):
        self.assertEqual(self.by_name["Marcus Feld"]["status"], "contacted")
        self.assertEqual(self.by_name["Priya Raman"]["bounced"], "yes")
        self.assertEqual(self.by_name["Bram Kettering"]["status"], "do_not_contact")
        self.assertEqual(self.by_name["Bram Kettering"]["excluded"], "yes")
        self.assertEqual(self.by_name["Tom Brekke"]["call_outcome"], "connected_referral")

    def test_referral_email_and_phone_filled(self):
        self.assertEqual(self.by_name["Dana Whitlock"]["email"], "dana.whitlock@varnholt.example")
        self.assertEqual(self.by_name["Dana Whitlock"]["phone"], "+1 555 0104")

    def test_bounced_contact_gets_phone_not_new_email(self):
        priya = self.by_name["Priya Raman"]
        self.assertEqual(priya["phone"], "+1 555 0102")
        self.assertEqual(priya["email"], "priya.raman@varnholt.example")

    def test_new_person_waits_for_approval(self):
        self.assertEqual(self.by_name["Sela Montrose"]["status"], "pending_approval")

    def test_outreach_blockers(self):
        found = {(i.person.split()[0], i.kind) for i in rc.outreach_blockers(self.merged, self.sup, "founding_ae")}
        self.assertEqual(found, {("P002", "bounced"), ("P010", "owned_by_other"), ("P011", "suppressed")})

    def test_data_quality_catches_volume_phase_leftover(self):
        found = {(i.person.split()[0], i.kind) for i in rc.data_quality(self.merged)}
        self.assertEqual(found, {("P011", "missing_selection_reason")})

    def test_dry_run_writes_nothing(self):
        before = os.path.getmtime(os.path.join(EXAMPLES, "crm.csv"))
        with open(os.devnull, "w") as devnull:
            stdout, sys.stdout = sys.stdout, devnull
            try:
                rc.main(["--crm", os.path.join(EXAMPLES, "crm.csv"),
                         "--import", os.path.join(EXAMPLES, "enrichment-export.csv"),
                         "--suppression", os.path.join(EXAMPLES, "suppression.csv"),
                         "--owner", "founding_ae"])
            finally:
                sys.stdout = stdout
        self.assertEqual(before, os.path.getmtime(os.path.join(EXAMPLES, "crm.csv")))


if __name__ == "__main__":
    unittest.main()
