# OG LinkedIn agent for Claude

An account manager for one person's LinkedIn page. It learns their voice, plans the week, writes and designs posts, gets them approved, and remembers every correction. It works for any person and any business.

**Your details stay out of this repo.** Names, voice, facts and posts go in `profile/` and `work/`, which git ignores.

## Install (pick one)

**Claude app:** download [`dist/og-linkedin-agent.zip`](dist/og-linkedin-agent.zip) and upload it as a skill in Claude's settings.

**Claude Code, as a plugin:**
```
/plugin marketplace add Aryan35-codes/og-linkedin-agent
```
```
/plugin install og-linkedin-agent@og-linkedin
```

**As a project:** clone or copy this repo and open it in Claude Code.

## First run
Say **"Set up my LinkedIn agent"**. It asks for:

| Detail | Example |
|---|---|
| Whose page, their role and company | A founder of a design studio |
| Who else approves posts | A marketing manager |
| What the company sells, to whom, where | Office interiors for IT companies in Pune |
| What LinkedIn should bring | Enquiries |
| 3 to 5 things the owner wrote | Messages, emails, a voice-note transcript |
| What's off-limits | Client names, pricing, personal stories |
| Time zone and posts per week | IST, 3 |
| Optional | Logo, colours, real photos, old post numbers |

It then rewrites its interview questions for that business, so a dental clinic and an accounting firm get different ones.

You can paste a website or LinkedIn "About" text and let it fill in what it can. Missing answers stay marked as missing. It won't make them up.

## The desk
A private page in your Claude account where people approve posts with one tap, ask for changes, copy the text on posting day and answer interview questions by typing or voice. The first person to open it types in the names, and **Change names** edits them later. The desk also keeps your profile, so a new chat can load it.

It needs Claude's artifact tools. Without them, everything still works in the chat. By default only the account that made the desk can open it, so a team either shares that login or asks the agent to widen access.

## Say things like
- "Plan next week"
- "Write a post about ... for HR heads"
- "This sounds too formal, I'd never say that" (it fixes the draft and remembers)
- "Make a carousel from this"
- "Put these on the desk"
- "Here are this week's numbers"

## What it won't do
Invent facts, post without a yes, or automate likes, comments and connection requests. LinkedIn restricts accounts for that.

## Running several people
Give each person their own folder and desk. One profile never mixes with another.

## Licence
GPL-3.0. See [`LICENSE`](LICENSE).

## For people changing the agent
| Path | Holds |
|---|---|
| `CLAUDE.md` | The rules |
| `.claude/skills/` | One skill for each job; `SKILLS.md` is the readable copy |
| `brain/playbook.md` | Hook, format and timing evidence |
| `templates/profile/` | The blank profile |
| `tools/` | Draft checker, carousel maker, profile backup, the desk page |

After any change:
```bash
python3 tools/build.py && python3 -m unittest discover tests
```
The carousel maker needs Node and Playwright.
