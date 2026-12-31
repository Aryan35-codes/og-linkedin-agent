---
name: li-write
description: Write, rewrite or edit a LinkedIn post in the owner's voice. Use for any post draft, hook, caption or edit for the page.
---

**First:** follow `${CLAUDE_SKILL_DIR}/../../../CLAUDE.md` if it isn't loaded. `brain/`, `tools/` and `templates/` are beside it.

1. Read rules, voice, facts, lessons, playbook. Name the one buyer and the one point.
2. Check the facts exist. If the post depends on a missing one, ask instead of writing around it.
3. Write 3 hooks of different shapes. Pick one and say why.
4. Draft into `work/posts/<ID>-<slug>.md`:

```
---
id: P01
status: draft
pillar: buyer problems
buyer: HR heads
format: text + photo
date: 2027-01-04
time: "09:30"
facts: F01, F02
---
Post text

---
## Notes
Other hooks, photo needed, what to confirm.
```
5. Run `python3 tools/check_post.py <draft>`. Fix errors; use judgement on warnings.
6. Read it aloud as the owner talking to a client. Cut what they wouldn't say.
7. Show the full post in the chat, the two spare hooks, and what needs confirming. Nothing else.

After approval: set `status: approved` and use `li-publish`. To get approval, use `li-desk`.
