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
        "person_id": "P001", "full_name": "Ana Example", "email": "ana@acme.example", "phone": "",
        "account_id": "A01", "company": "Acme Supply", "current_title": "AP Manager",
        "owner": "founding_ae", "stage": "prospect", "outcome": "no_response",
        "selection_reason": "Owns supplier bank changes", "source": "sourcing_agent",
        "last_activity_date": "2026-11-20", "emails_sent": "2", "calls_made": "1",
        "call_outcome": "voicemail", "excluded": "no", "exclusion_reason": "", "bounced": "no",
        "notes": "2026-11-20 call: voicemail",
    }
    row.update(overrides)
    return row


def export_row(**overrides):
    row = {"full_name": "Ana Example", "email": "ana@acme.example", "account_id": "A01"}
    row.update(overrides)
    return row


def kinds(issues):
    return [i.kind for i in issues]


class MergeRules(unittest.TestCase):
    def test_export_never_overwrites_stage_outcome_activity_or_notes(self):
        exported = [export_row(stage="prospect", outcome="none_yet", emails_sent="0",
                               call_outcome="no_answer", notes="")]
        merged, issues = rc.reconcile([crm_row(stage="engaged", outcome="referral")], exported)
        self.assertEqual(merged[0]["stage"], "engaged")
        self.assertEqual(merged[0]["outcome"], "referral")
        self.assertEqual(merged[0]["emails_sent"], "2")
        self.assertEqual(merged[0]["call_outcome"], "voicemail")
        self.assertEqual(merged[0]["notes"], "2026-11-20 call: voicemail")
        self.assertEqual(kinds(issues).count("protected_field_kept"), 4)

    def test_bounce_cannot_be_cleared(self):
        merged, _ = rc.reconcile([crm_row(bounced="yes")], [export_row(bounced="no")])
        self.assertEqual(merged[0]["bounced"], "yes")

    def test_export_can_set_bounce(self):
        merged, issues = rc.reconcile([crm_row()], [export_row(bounced="yes")])
        self.assertEqual(merged[0]["bounced"], "yes")
        self.assertIn("flag_set", kinds(issues))

    def test_exclusion_cannot_be_cleared(self):
        row = crm_row(excluded="yes", exclusion_reason="asked_not_to_contact")
        merged, _ = rc.reconcile([row], [export_row(excluded="no")])
        self.assertEqual(merged[0]["excluded"], "yes")

    def test_blank_email_and_phone_are_filled(self):
        merged, issues = rc.reconcile([crm_row(email="")], [export_row(phone="+1 555 0100")])
        self.assertEqual(merged[0]["email"], "ana@acme.example")
        self.assertEqual(merged[0]["phone"], "+1 555 0100")
        self.assertEqual(kinds(issues).count("filled_blank"), 2)

    def test_changed_title_is_flagged_not_written(self):
        merged, issues = rc.reconcile([crm_row()], [export_row(current_title="Controller")])
        self.assertEqual(merged[0]["current_title"], "AP Manager")
        self.assertIn("changed_needs_review", kinds(issues))

    def test_match_by_name_and_account_when_email_differs(self):
        exported = [export_row(full_name="ana  EXAMPLE", email="a.example@acme.example")]
        merged, issues = rc.reconcile([crm_row(bounced="yes")], exported)
        self.assertEqual(len(merged), 1)
        self.assertEqual(merged[0]["email"], "ana@acme.example")
        self.assertIn("new_email_for_bounced", kinds(issues))

    def test_approved_new_person_enters_as_prospect_with_selection_reason(self):
        approved = {("ben new", "a01"): "Owns vendor setup"}
        exported = [{"full_name": "Ben New", "email": "ben@acme.example", "account_id": "A01", "stage": "meeting"}]
        merged, issues = rc.reconcile([crm_row()], exported, approved, default_owner="founding_ae")
        self.assertEqual(merged[1]["stage"], "prospect")
        self.assertEqual(merged[1]["outcome"], "none_yet")
        self.assertEqual(merged[1]["owner"], "founding_ae")
        self.assertEqual(merged[1]["selection_reason"], "Owns vendor setup")
        self.assertEqual(merged[1]["person_id"], "P002")
        self.assertIn("new_person", kinds(issues))

    def test_unapproved_new_person_is_held_back(self):
        exported = [{"full_name": "Cal Stranger", "email": "cal@acme.example", "account_id": "A01"}]
        merged, issues = rc.reconcile([crm_row()], exported, approved={})
        self.assertEqual(len(merged), 1)
        self.assertIn("not_approved", kinds(issues))

    def test_duplicate_in_export_counted_once(self):
        exported = [
            {"full_name": "Ben New", "email": "ben@acme.example", "account_id": "A01"},
            {"full_name": "Ben New", "email": "BEN@Acme.example ", "account_id": "A01"},
        ]
        merged, issues = rc.reconcile([crm_row()], exported)
        self.assertEqual(rc.unique_people(merged), 2)
        self.assertIn("duplicate_in_export", kinds(issues))

    def test_source_rows_are_not_mutated(self):
        crm = [crm_row(email="")]
        rc.reconcile(crm, [export_row()])
        self.assertEqual(crm[0]["email"], "")


class OutreachChecks(unittest.TestCase):
    def test_clean_row_has_no_blockers(self):
        self.assertEqual(rc.outreach_blockers([crm_row()], [], "founding_ae"), [])

    def test_suppressed_domain_blocks(self):
        issues = rc.outreach_blockers([crm_row()], [{"type": "domain", "value": "acme.example"}], "founding_ae")
        self.assertEqual(kinds(issues), ["suppressed"])

    def test_suppressed_email_blocks(self):
        issues = rc.outreach_blockers([crm_row()], [{"type": "email", "value": "ANA@acme.example"}], "founding_ae")
        self.assertEqual(kinds(issues), ["suppressed"])

    def test_other_owner_blocks(self):
        issues = rc.outreach_blockers([crm_row(owner="partner_team")], [], "founding_ae")
        self.assertEqual(kinds(issues), ["owned_by_other"])

    def test_excluded_blocks(self):
        row = crm_row(excluded="yes", exclusion_reason="asked_not_to_contact")
        self.assertEqual(kinds(rc.outreach_blockers([row], [], "founding_ae")), ["excluded"])


class DataQuality(unittest.TestCase):
    def test_clean_row_has_no_issues(self):
        self.assertEqual(rc.data_quality([crm_row()]), [])

    def test_invalid_stage(self):
        self.assertIn("invalid_stage", kinds(rc.data_quality([crm_row(stage="hot")])))

    def test_invalid_outcome(self):
        self.assertIn("invalid_outcome", kinds(rc.data_quality([crm_row(outcome="maybe")])))

    def test_invalid_call_outcome(self):
        self.assertIn("invalid_call_outcome", kinds(rc.data_quality([crm_row(call_outcome="went ok")])))

    def test_stage_behind_outcome(self):
        row = crm_row(outcome="meeting_booked", stage="engaged")
        self.assertIn("stage_behind_outcome", kinds(rc.data_quality([row])))

    def test_excluded_without_reason(self):
        self.assertIn("missing_exclusion_reason", kinds(rc.data_quality([crm_row(excluded="yes")])))

    def test_missing_selection_reason(self):
        self.assertIn("missing_selection_reason", kinds(rc.data_quality([crm_row(selection_reason="")])))

    def test_activity_without_date(self):
        self.assertIn("activity_without_date", kinds(rc.data_quality([crm_row(last_activity_date="")])))

    def test_duplicate_person(self):
        rows = [crm_row(), crm_row(person_id="P002", email="ANA@acme.example")]
        self.assertIn("duplicate_person", kinds(rc.data_quality(rows)))


class ExampleData(unittest.TestCase):
    """Runs on the fictional CRM in examples/."""

    def setUp(self):
        self.crm = rc.load_csv(os.path.join(EXAMPLES, "crm.csv"))
        self.exported = rc.load_csv(os.path.join(EXAMPLES, "enrichment-export.csv"))
        self.sup = rc.load_csv(os.path.join(EXAMPLES, "suppression.csv"))
        approved = rc.approved_from_sourcing(rc.load_csv(os.path.join(EXAMPLES, "contacts.csv")))
        self.merged, self.issues = rc.reconcile(self.crm, self.exported, approved, "founding_ae")
        self.by_name = {r["full_name"]: r for r in self.merged}

    def test_unique_people(self):
        self.assertEqual(rc.unique_people(self.crm), 10)
        self.assertEqual(rc.unique_people(self.merged), 11)

    def test_history_survives_export(self):
        self.assertEqual(self.by_name["Tom Brekke"]["stage"], "engaged")
        self.assertEqual(self.by_name["Tom Brekke"]["call_outcome"], "connected_referral")
        self.assertEqual(self.by_name["Marcus Feld"]["outcome"], "no_response")
        self.assertEqual(self.by_name["Priya Raman"]["bounced"], "yes")
        self.assertEqual(self.by_name["Bram Kettering"]["excluded"], "yes")

    def test_referral_email_and_phone_filled(self):
        self.assertEqual(self.by_name["Dana Whitlock"]["email"], "dana.whitlock@varnholt.example")
        self.assertEqual(self.by_name["Dana Whitlock"]["phone"], "+1 555 0104")

    def test_bounced_contact_gets_phone_not_new_email(self):
        priya = self.by_name["Priya Raman"]
        self.assertEqual(priya["phone"], "+1 555 0102")
        self.assertEqual(priya["email"], "priya.raman@varnholt.example")

    def test_approved_person_added_unapproved_held_back(self):
        self.assertEqual(self.by_name["Ines Calloway"]["stage"], "prospect")
        self.assertTrue(self.by_name["Ines Calloway"]["selection_reason"])
        self.assertNotIn("Sela Montrose", self.by_name)
        self.assertIn(("Sela Montrose", "not_approved"), {(i.person, i.kind) for i in self.issues})

    def test_outreach_blockers(self):
        found = {(i.person.split()[0], i.kind) for i in rc.outreach_blockers(self.merged, self.sup, "founding_ae")}
        self.assertEqual(found, {("P002", "bounced"), ("P010", "owned_by_other"),
                                 ("P011", "suppressed"), ("P012", "excluded")})

    def test_data_quality_catches_volume_phase_leftover(self):
        found = {(i.person.split()[0], i.kind) for i in rc.data_quality(self.merged)}
        self.assertEqual(found, {("P011", "missing_selection_reason")})

    def test_dry_run_writes_nothing(self):
        path = os.path.join(EXAMPLES, "crm.csv")
        before = os.path.getmtime(path)
        with open(os.devnull, "w") as devnull:
            stdout, sys.stdout = sys.stdout, devnull
            try:
                rc.main(["--crm", path,
                         "--import", os.path.join(EXAMPLES, "enrichment-export.csv"),
                         "--suppression", os.path.join(EXAMPLES, "suppression.csv"),
                         "--approved", os.path.join(EXAMPLES, "contacts.csv"),
                         "--owner", "founding_ae"])
            finally:
                sys.stdout = stdout
        self.assertEqual(before, os.path.getmtime(path))


if __name__ == "__main__":
    unittest.main()
