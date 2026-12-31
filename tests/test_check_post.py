import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from check_post import check, load_facts, parse

FACTS = {"A": {"id": "A", "fact": "ok", "status": "confirmed", "public_ok": "yes"},
         "B": {"id": "B", "fact": "maybe", "status": "unconfirmed", "public_ok": "yes"},
         "C": {"id": "C", "fact": "secret", "status": "confirmed", "public_ok": "no"}}
POST = "I bought a camera.\n\n" + "I took my camera to work. " * 25


class CheckPost(unittest.TestCase):
    def run_check(self, post=POST, facts="A", status="approved", final=True):
        return check({"facts": facts, "status": status}, post, FACTS, final)

    def test_clean_post_passes(self):
        self.assertEqual(self.run_check(), ([], []))

    def test_unconfirmed_blocks_only_when_final(self):
        self.assertTrue(self.run_check(facts="B")[0])
        errors, warnings = self.run_check(facts="B", final=False)
        self.assertFalse(errors)
        self.assertTrue(warnings)

    def test_private_unknown_and_missing_facts_block(self):
        for f in ("C", "Z", ""):
            self.assertTrue(self.run_check(facts=f)[0], f)

    def test_needs_approval(self):
        self.assertTrue(self.run_check(status="draft")[0])

    def test_banned_phrase_with_curly_quote(self):
        self.assertTrue(self.run_check(POST + "Here\u2019s the truth.")[0])

    def test_placeholder_and_phone_block(self):
        self.assertTrue(self.run_check(POST + "[FACT NEEDED: client]")[0])
        self.assertTrue(self.run_check(POST + "Call 98765 43210")[0])

    def test_notes_are_not_part_of_post(self):
        _, post = parse("---\nid: P1\n---\nHello\n\n---\n## Notes\nsecret")
        self.assertEqual(post, "Hello")

    def test_real_facts_file_is_well_formed(self):
        for i, f in load_facts().items():
            self.assertIn(f["status"], ("confirmed", "unconfirmed", "conflict"), i)
            self.assertIn(f["public_ok"], ("yes", "no"), i)


if __name__ == "__main__":
    unittest.main()
