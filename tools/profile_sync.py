#!/usr/bin/env python3
"""Move the owner's profile between profile/ and the desk's saved data.

python3 tools/profile_sync.py pack <folder>            one JSON file per profile file
python3 tools/profile_sync.py unpack <file> [--force]  restore from a saved db_list result
"""
import json
import re
import sys
from pathlib import Path

NAME = re.compile(r"^[a-z][a-z0-9-]*\.(md|csv|json)$")


def pack(out, profile=Path("profile")):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    done = []
    for f in sorted(profile.iterdir()):
        if f.is_file() and NAME.match(f.name):
            target = out / (f.name.replace(".", "_") + ".json")
            target.write_text(json.dumps({"file": f.name, "text": f.read_text(encoding="utf-8")}, ensure_ascii=False), encoding="utf-8")
            done.append(target)
    return done


def docs(text):
    """Find every {"file", "text"} record, whatever wrapper the export used."""
    dec, i, found = json.JSONDecoder(), 0, {}

    def walk(x):
        if isinstance(x, dict):
            if isinstance(x.get("file"), str) and isinstance(x.get("text"), str):
                found[x["file"]] = x["text"]
            else:
                for v in x.values():
                    walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)

    while (m := re.compile(r"[\[{]").search(text, i)):
        try:
            obj, i = dec.raw_decode(text, m.start())
            walk(obj)
        except ValueError:
            i = m.start() + 1
    return found


def unpack(src, profile=Path("profile"), force=False):
    found = docs(Path(src).read_text(encoding="utf-8"))
    bad = [n for n in found if not NAME.match(n)]
    if bad or not found:
        raise SystemExit(f"Not a saved profile: {bad or 'no files found'}")
    clash = [n for n, t in found.items() if (profile / n).exists() and (profile / n).read_text(encoding="utf-8") != t]
    if clash and not force:
        raise SystemExit("Different local copies exist, nothing changed: " + ", ".join(sorted(clash)))
    (profile / "brand").mkdir(parents=True, exist_ok=True)
    for n, t in found.items():
        (profile / n).write_text(t, encoding="utf-8")
    return sorted(found)


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if x != "--force"]
    if len(a) != 2 or a[0] not in ("pack", "unpack"):
        raise SystemExit(__doc__)
    done = pack(a[1]) if a[0] == "pack" else unpack(a[1], force="--force" in sys.argv)
    print("\n".join(map(str, done)))
