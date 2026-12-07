"""Checks that the end-to-end demo runs and shows every step. Run: python3 -m unittest test_demo -v"""

import contextlib
import io
import unittest

import demo


class DemoRuns(unittest.TestCase):
    def setUp(self):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            self.exit_code = demo.main([])
        self.output = buffer.getvalue()

    def test_exits_cleanly(self):
        self.assertEqual(self.exit_code, 0)

    def test_shows_every_step(self):
        for n in range(1, 7):
            self.assertIn(f"STEP {n}.", self.output)

    def test_shows_every_human_checkpoint(self):
        self.assertEqual(self.output.count("HUMAN CHECKPOINT"), 4)

    def test_crm_protections_visible(self):
        for kind in ("not_approved", "protected_field_kept", "new_email_for_bounced", "suppressed", "excluded"):
            self.assertIn(kind, self.output)

    def test_no_em_dashes(self):
        self.assertNotIn(chr(0x2014), self.output)
        self.assertNotIn(chr(0x2013), self.output)


if __name__ == "__main__":
    unittest.main()
