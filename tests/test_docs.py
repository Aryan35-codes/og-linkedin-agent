import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from build import build, bundle
from profile_sync import pack, unpack


class Docs(unittest.TestCase):
    def test_skills_md_is_current(self):
        self.assertEqual((ROOT / "SKILLS.md").read_text(encoding="utf-8"), build())

    def test_every_skill_mentioned_exists(self):
        for f in [ROOT / "CLAUDE.md", *(ROOT / ".claude/skills").glob("*/SKILL.md")]:
            for name in re.findall(r"`(li-[a-z]+)`", f.read_text(encoding="utf-8")):
                self.assertTrue((ROOT / ".claude/skills" / name / "SKILL.md").exists(), f"{f}: {name}")

    def test_memory_has_all_20_questions(self):
        found = re.findall(r"(?m)^\*\*Q(\d+)\.", (ROOT / "templates/profile/memory.md").read_text(encoding="utf-8"))
        self.assertEqual([int(n) for n in found], list(range(1, 21)))

    def test_no_posts_in_git(self):
        files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines()
        for f in files:
            self.assertFalse(f.startswith(("work/", "content/", "profile/")), f)
            self.assertNotRegex(f, r"(?i)\.(pdf|jpe?g|mp4|mov)$")
            if f.endswith(".md"):
                self.assertNotRegex((ROOT / f).read_text(encoding="utf-8"), r"\A---\nid: ", f)
        for f in ("work/posts/x.md", "profile/facts.csv"):
            self.assertEqual(subprocess.run(["git", "check-ignore", "-q", f], cwd=ROOT).returncode, 0, f)

    def test_owner_is_not_named_in_the_agent(self):
        """On a computer with a real profile, none of its names may appear in a shared file."""
        s = ROOT / "profile/settings.json"
        if not s.exists():
            self.skipTest("no profile here")
        s = json.loads(s.read_text(encoding="utf-8"))
        words = {w for v in [s["owner_full_name"], s["company"], s["desk_slug"], *s["people"]] for w in v.split() if len(w) > 3} - {"Media"}
        words.add(s["desk_url"].rsplit("/", 1)[-1] or "no-desk")
        files = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines()
        for f in files:
            if (ROOT / f).exists():
                data = (ROOT / f).read_bytes().decode("utf-8", "ignore")
                for w in words:
                    self.assertNotRegex(data, rf"(?i)\b{re.escape(w)}\b", f)

    def test_blank_profile_is_shared(self):
        files = subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "templates"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        for n in ("settings.json", "rules.md", "memory.md", "voice.md", "facts.csv", "theme.json"):
            self.assertIn(f"templates/profile/{n}", files)
            self.assertIn(f"templates/profile/{n}".encode(), bundle())

    def test_zip_has_no_dead_references(self):
        import io, zipfile
        z = zipfile.ZipFile(io.BytesIO(bundle()))
        text = z.read("og-linkedin-agent/SKILL.md").decode()
        self.assertNotIn("SKILLS.md", text)
        self.assertIn("og-linkedin-agent/LICENSE", z.namelist())

    def test_zip_is_current(self):
        self.assertEqual((ROOT / "dist/og-linkedin-agent.zip").read_bytes(), bundle(), "run tools/build.py")

    def test_profile_round_trip(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            packed = pack(d / "out", ROOT / "templates/profile")
            wrapped = "note\n" + "\n".join(json.dumps({"id": "x", "data": json.loads(p.read_text(encoding="utf-8"))}) for p in packed)
            (d / "db.txt").write_text(wrapped, encoding="utf-8")
            names = unpack(d / "db.txt", d / "profile")
            for n in names:
                self.assertEqual((d / "profile" / n).read_text(encoding="utf-8"), (ROOT / "templates/profile" / n).read_text(encoding="utf-8"))
            (d / "profile/rules.md").write_text("mine", encoding="utf-8")
            with self.assertRaises(SystemExit):
                unpack(d / "db.txt", d / "profile")
            (d / "bad.txt").write_text('{"file": "../x.md", "text": "a"}', encoding="utf-8")
            with self.assertRaises(SystemExit):
                unpack(d / "bad.txt", d / "profile")


if __name__ == "__main__":
    unittest.main()
