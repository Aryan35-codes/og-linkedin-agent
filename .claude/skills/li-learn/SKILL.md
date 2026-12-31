---
name: li-learn
description: Save a correction, preference, fact or result to the agent's memory. Use when the user corrects a draft, says remember this, or a lesson is confirmed.
---

**First:** follow `${CLAUDE_SKILL_DIR}/../../../CLAUDE.md` if it isn't loaded. `brain/`, `tools/` and `templates/` are beside it.

1. Work out the rule behind the correction, not only the one edit.
2. Save it once, in the right place: in `profile/`: wording to `voice.md`, facts to `facts.csv`, buyers to `audience.md`, visuals to `design.md`, results from this page to `lessons.md`. Otherwise add a dated line to `lessons.md` with who said it.
3. If it contradicts an existing rule, replace the old one and say so.
4. Tell the user in one line what was saved and where.
5. If a skill file changed in the repo, run `python3 tools/build.py`.
6. Back up the profile with `li-setup`. Commit only general improvements to the agent, never anything about the owner.
