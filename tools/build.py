#!/usr/bin/env python3
"""Build SKILLS.md (a readable copy of every skill) and the zip for the Claude app. Run after any change."""
import io
import re
import subprocess
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORDER = ["li-setup", "li-interview", "li-plan", "li-write", "li-design", "li-review", "li-desk", "li-publish", "li-engage", "li-results", "li-learn"]

FIRST = "**First:** follow `${CLAUDE_SKILL_DIR}/../../../CLAUDE.md` if it isn't loaded. `brain/`, `tools/` and `templates/` are beside it."
DESC = ("Plan, write, design, review and get approval for LinkedIn posts in one person's own voice. "
        "Use for any LinkedIn post, content plan, carousel, comment, approval desk or weekly results for a personal page.")


def build(root=ROOT):
    found = {p.parent.name: p for p in (root / ".claude/skills").glob("*/SKILL.md")}
    names = [n for n in ORDER if n in found] + sorted(set(found) - set(ORDER))
    rows, parts = [], []
    for n in names:
        m = re.match(r"---\n(.*?)\n---\n(.*)", found[n].read_text(encoding="utf-8"), re.S)
        desc = re.search(r"^description: (.*)$", m[1], re.M)[1]
        rows.append(f"| `{n}` | {desc} |")
        # Demote headings, but leave code blocks exactly as they are.
        chunks = re.split(r"(?ms)(^```.*?^```$)", m[2].strip())
        chunks[0] = chunks[0].replace(FIRST, "").lstrip()
        body = "".join(c if c.startswith("```") else re.sub(r"(?m)^## ", "### ", c) for c in chunks)
        parts.append(f"## {n}\n\n{desc}\n\n{body}\n")
    return ("# Skills\n\nBuilt from `.claude/skills/` by `tools/build.py`. Edit the skill files, not this copy.\n\n"
            "| Skill | What it does |\n|---|---|\n" + "\n".join(rows) + "\n\n---\n\n" + "\n---\n\n".join(parts))


def bundle(root=ROOT):
    """One skill for the Claude app: CLAUDE.md becomes SKILL.md and each job becomes a file in skills/."""
    top = "og-linkedin-agent/"
    rules = (root / "CLAUDE.md").read_text(encoding="utf-8")
    rules = re.sub(r"(?m)^- Readable copy of every skill:.*\n?", "", rules)
    files = {"SKILL.md": f"---\nname: og-linkedin-agent\ndescription: {DESC}\n---\n\n{rules}\n"
             "Each skill named above is a file: read `skills/<name>.md` before doing that job.\n"}
    for p in (root / ".claude/skills").glob("*/SKILL.md"):
        files[f"skills/{p.parent.name}.md"] = p.read_text(encoding="utf-8").replace(FIRST, "").replace("---\n\n\n\n", "---\n\n")
    # Only tracked or addable files, so nothing git ignores can slip in.
    listed = subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "brain", "templates", "tools"],
                            cwd=root, capture_output=True, text=True, check=True).stdout.splitlines()
    for f in listed:
        if (root / f).exists() and f != "tools/build.py":
            files[f] = (root / f).read_text(encoding="utf-8")
    if (root / "LICENSE").exists():
        files["LICENSE"] = (root / "LICENSE").read_text(encoding="utf-8")
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as z:
        for name in sorted(files):
            z.writestr(zipfile.ZipInfo(top + name, (2020, 1, 1, 0, 0, 0)), files[name])
    return buf.getvalue()


if __name__ == "__main__":
    (ROOT / "SKILLS.md").write_text(build(), encoding="utf-8")
    (ROOT / "dist").mkdir(exist_ok=True)
    (ROOT / "dist/og-linkedin-agent.zip").write_bytes(bundle())
    print("SKILLS.md and dist/og-linkedin-agent.zip updated")
