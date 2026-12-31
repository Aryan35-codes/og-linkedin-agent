---
name: li-interview
description: Interview the owner of the page for real stories, opinions and facts, and save the answers to memory. Use when a draft lacks facts, before planning, or whenever an answer, voice note or transcript arrives.
---

**First:** follow `${CLAUDE_SKILL_DIR}/../../../CLAUDE.md` if it isn't loaded. `brain/`, `tools/` and `templates/` are beside it.

## Asking
1. Read `profile/memory.md`. Never ask something it already answers.
2. Send at most 5 questions, enough for a 10-minute voice note. Start with those marked "Needed first".
3. Ask for moments, not self-descriptions: "Which job went wrong last year? What did you do in the next five minutes?"

## Fit the questions to this business
The questions in a new `profile/memory.md` are neutral starters. Never send them as they are.
1. Read `profile/company.md`, `audience.md`, `pillars.md`, `rules.md` and `goals.md`. If the company or its buyers are blank, ask about those first.
2. Rewrite each unanswered question using this company's own work, buyers and words. Keep its number and what it's trying to find out. Save the new wording in `profile/memory.md`.
   - Starter: "What's the first thing you check on a new job?"
   - Event photographer: "What's the first thing you check when you walk into a venue to shoot?"
   - Dental clinic: "When a new patient comes in, what gets checked first, and why?"
   - Accounting firm: "What's the first thing you check in a new client's books?"
3. Skip questions that `rules.md` puts off-limits, such as personal ones on a business-only page.
4. Don't put a guess about the company inside a question. If you aren't sure they do something, ask.
5. Pick the first 4 so that at least one serves the owner's main goal in `goals.md`, such as the buyers they want more of.
6. After the first round, base new questions on earlier answers, upcoming posts and missing facts.

**Check before sending:** if the question could go to any company unchanged, rewrite it.

## Saving (same turn the answer arrives, without being asked)
1. **`profile/memory.md` first.** Under the question: their words, unpolished, then who answered, the date and the status. A story that fits no question goes under "Other stories".
2. **`profile/facts.csv`:** one row for each usable fact, with the question number as source. `public_ok=no` for client names, prices and anything they hesitated over.
3. **`profile/voice.md`:** lines that show how they talk, exactly as said.
4. If an answer contradicts something saved, correct every place it appears and tell the user what changed. Move the old answer to "Changed answers".
5. Close answered lines in `profile/open-questions.md`.
6. Reply with: what was saved, what's still unclear, and the 3 best post ideas in it, each with a hook in their words.
7. Back up the profile with `li-setup`.

## Status
- **Confirmed:** the owner said or wrote it.
- **Unconfirmed:** someone answered for them. It can be drafted with, but not published until the owner confirms it, or an approver named in `rules.md` approves that exact claim on the desk. Record who did.

Confidential details (turnover, pricing, client contacts) are not saved. Note only that they answered and that it's off-limits.
