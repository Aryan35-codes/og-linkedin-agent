---
name: li-review
description: Review a LinkedIn draft, carousel or graphic before it is posted. Use when asked to review, check, critique or approve a post or design.
---

**First:** follow `${CLAUDE_SKILL_DIR}/../../../CLAUDE.md` if it isn't loaded. `brain/`, `tools/` and `templates/` are beside it.

Judge the work as a busy buyer would, then as the owner would. Be blunt and specific. Don't praise to be polite.

## 1. Run the check
`python3 tools/check_post.py <draft>` while drafting, with `--final` before posting.

## 2. Read the post
| Question | Fails when |
|---|---|
| **Hook:** would a stranger in the buyer's job stop? | They can't picture it or disagree with it |
| **Point:** what can the reader use? | You can't say it in one sentence |
| **Buyer:** who is it for? | The answer is "everyone" |
| **Voice:** would the owner say this to a client? | It doesn't match `profile/memory.md` and the samples in `profile/voice.md` |
| **Truth:** is every claim in `profile/facts.csv`? | Any claim has no ID, or the wording goes further than the fact |
| **House rules:** does it follow `profile/rules.md`? | It breaks one, for example a price when prices are off-limits |
| **Selling:** does it show skill without asking for work? | It reads like an ad |

## 3. Look at the design
Open every slide or image at full size, then shrink it to phone width.
- Does the cover work alone, in 10 words or fewer?
- Is each slide one idea, readable on a phone, with nothing cut off or badly broken across lines?
- Do the slides and the post say the same thing without repeating each other?
- Are the photos real, with permission noted? Do they match `profile/design.md`?

## 4. Give one verdict
**Post it**, **Fix first** or **Drop it**. Then at most 5 fixes, most important first, each as: the problem, why it matters, the exact replacement. End with the facts still waiting for the owner.

A "Post it" verdict is advice. Publishing still needs a clear yes from the person.
