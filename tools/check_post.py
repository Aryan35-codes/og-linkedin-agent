#!/usr/bin/env python3
"""Check a LinkedIn draft against the house rules.

python3 tools/check_post.py work/posts/P01-x.md          drafting
python3 tools/check_post.py --final work/posts/P01-x.md  before publishing
Exit code 1 means there are errors.
"""
import argparse
import csv
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BANNED = ["here's the truth", "here's what actually happens", "they lied to us", "let that sink in",
          "game changer", "game-changer", "unlock", "elevate", "leverage", "fast-paced world",
          "excited to announce", "thrilled to", "delve", "seamless"]
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")


def parse(text):
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        raise ValueError("Draft needs a header between --- lines")
    meta = {}
    for line in m[1].splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"')
    post = re.split(r"\n---\n## Notes", m[2], maxsplit=1)[0].strip()
    return meta, post


def profile_dir():
    """The owner's details: $LI_PROFILE, then ./profile, then beside the tools, then the blank template."""
    places = [os.environ.get("LI_PROFILE"), "profile", ROOT / "profile", ROOT / "templates/profile"]
    return next(Path(p) for p in places if p and Path(p).is_dir())


def load_facts(path=None):
    path = path or profile_dir() / "facts.csv"
    with open(path, encoding="utf-8", newline="") as f:
        return {r["id"]: r for r in csv.DictReader(f)}


def check(meta, post, facts, final=False):
    errors, warnings = [], []
    low = post.lower().replace("\u2019", "'")
    words = len(post.split())
    hook = post.split("\n")[0].strip() if post else ""

    if not post:
        errors.append("Post is empty")
    if len(post) > 3000:
        errors.append(f"{len(post)} characters; LinkedIn allows 3,000")
    for b in BANNED:
        if b in low:
            errors.append(f'Banned phrase: "{b}"')
    if re.search(r"\[(FACT NEEDED|TODO|NAME|X\b)", post, re.I):
        (errors if final else warnings).append("Unfilled placeholder in the post")
    if re.search(r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}(?!\d)", post):
        errors.append("Phone number in the post")

    if re.search(r"(₹|\$|€|£|\brs\.?|\binr|\busd)\s?\d", low):
        warnings.append("Money figure in the post; check profile/rules.md allows it")
    if len(hook) > 140:
        warnings.append(f"First line is {len(hook)} characters; aim for under 140")
    if words < 80 or words > 280:
        warnings.append(f"{words} words; 150 to 250 is the usual range")
    if post.endswith("?"):
        warnings.append("Ends with a question; keep it only if the owner wants the answer")
    if re.search(r"https?://|lnkd\.in|bit\.ly", low):
        warnings.append("Link in the post")
    if len(re.findall(r"(?<!\w)#\w+", post)) > 2:
        warnings.append("More than 2 hashtags")
    if len(EMOJI.findall(post)) > 1:
        warnings.append("More than 1 emoji")
    if len(re.findall(r"\bnot\b[^.\n]{1,60},? but\b", low)) > 1:
        warnings.append('"Not X, but Y" used more than once')
    if post.count("\u2014") > 1:
        warnings.append("More than 1 em dash")
    we = len(re.findall(r"\b(we|our|us)\b", low))
    me = len(re.findall(r"\b(i|i'm|i've|i'd|my|me)\b", low))
    if we > me:
        warnings.append(f'"We" words ({we}) outnumber "I" words ({me})')

    ids = [i.strip() for i in meta.get("facts", "").split(",") if i.strip()]
    if not ids:
        (errors if final else warnings).append("No facts listed in the header (write 'none' if it makes no claims)")
    for i in ids:
        if i.lower() == "none":
            continue
        if i not in facts:
            errors.append(f"{i} is not in profile/facts.csv")
            continue
        f = facts[i]
        if f["status"] != "confirmed":
            (errors if final else warnings).append(f"{i} is {f['status']}: {f['fact'][:80]}")
        if f["public_ok"] != "yes":
            (errors if final else warnings).append(f"{i} isn't cleared for public use")
    if final and meta.get("status") != "approved":
        errors.append("Status is not 'approved'")
    return errors, warnings


def main():
    ap = argparse.ArgumentParser(description="Check a LinkedIn draft")
    ap.add_argument("draft", nargs="+")
    ap.add_argument("--final", action="store_true", help="apply the before-publishing rules")
    a = ap.parse_args()
    facts, bad = load_facts(), False
    for d in a.draft:
        try:
            meta, post = parse(Path(d).read_text(encoding="utf-8"))
            errors, warnings = check(meta, post, facts, a.final)
        except (ValueError, OSError) as e:
            errors, warnings, post = [str(e)], [], ""
        print(f"{d}: {len(post.split())} words, {len(errors)} errors, {len(warnings)} warnings")
        for e in errors:
            print("  ERROR  ", e)
        for w in warnings:
            print("  warning", w)
        bad |= bool(errors)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
