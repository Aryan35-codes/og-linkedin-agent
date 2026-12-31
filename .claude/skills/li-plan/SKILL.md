---
name: li-plan
description: Plan LinkedIn posts for the coming week or fortnight. Use when asked for a content plan, calendar, post ideas or what to post next.
---

**First:** follow `${CLAUDE_SKILL_DIR}/../../../CLAUDE.md` if it isn't loaded. `brain/`, `tools/` and `templates/` are beside it.

1. Read pillars, audience, goals, playbook, lessons, `work/calendar.csv`, and the tracker named in `profile/settings.json`, if there is one. If it can't be read, say so and plan without it.
2. Count the last 10 posts by pillar and buyer. Fill what's short.
3. For research slots, search for a current fact. Keep the source link and date. Drop it if you can't find a primary source.
4. Propose `posts_per_week` from `profile/settings.json` (3 if blank): date, time, pillar, buyer, format, hook, facts used, what's missing. Mark 1 in 5 as a test and say what it tests.
5. Show the plan and list what the owner must supply. After a yes, save `work/calendar.csv` and offer to add the rows to the tracker. Send drafts for approval with `li-desk`.

Missed dates are moved, never back-dated. A week with no real material gets fewer posts, not filler.
