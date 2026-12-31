---
name: li-setup
description: Set up the LinkedIn agent for a person, load their saved details, back them up, or change names. Use on first run, when profile/ is missing, or when someone says set up, load my profile or change the names.
---

**First:** follow `${CLAUDE_SKILL_DIR}/../../../CLAUDE.md` if it isn't loaded. `brain/`, `tools/` and `templates/` are beside it.

## Load a saved profile (try this first)
1. If `profile/settings.json` exists, it's already loaded. Stop here.
2. With the Claude artifact tools, list artifacts titled "LinkedIn desk". Read the `settings` collection of each.
3. One desk: use it. Several: ask which owner. Each owner has their own desk, so an agency can run many.
4. Save that desk's `profile` collection to a file with `db_list` and `as_file`, then run `python3 tools/profile_sync.py unpack <file>`. It never overwrites a different local file unless you add `--force`.
5. Say in one line whose profile was loaded.

## Create a new profile
1. Copy `templates/profile/` to `profile/`.
2. Ask only for what you need to start, in one message. Skip anything they've already told you:
   - Whose page is it, their role and company, and who else approves posts?
   - What does the company sell, to whom, and where?
   - What should LinkedIn bring: enquiries, hiring, reputation?
   - 3 to 5 things the owner wrote themselves, or a voice note transcript.
   - What's off-limits? Is personal content fine, or business only?
   - Time zone, and how many posts a week they can keep up.
   Offer to read their website, LinkedIn "About" text, brand guide or old posts if they paste, attach or link them.
3. Fill the files. Leave gaps as gaps and list them in `open-questions.md`. Don't guess.
4. Facts from the owner are `confirmed`. Facts from anyone else are `unconfirmed`.
5. Rewrite the starter questions for this business with `li-interview`, and show the user the first 4.
6. Offer the desk, reminders and brand colours. They can wait.

## Create the desk
Needs the Claude artifact tools. Without them, approvals happen in the chat and `profile/` stays in the working folder.
1. Publish `tools/desk/index.html` as "LinkedIn desk". If the tool can't read that path, copy the file to a folder it can read.
2. Declare `{"db": {"rules": [{"path": "", "read": "admin", "write": "admin"}]}, "dictation": {}}`. Only the account that made it can open the data.
3. Write `settings/desk`: `{"owner": "...", "people": ["...", "..."]}`. The page asks for names itself if this is missing.
4. Save the link and slug in `profile/settings.json`, then back up.

People who use separate Claude accounts need the page shared with them and wider data rules. Before widening, tell the user what others will be able to read, and keep the `profile` collection owner-only.

## Back up the profile
Do this after every change to `profile/`. With no desk, tell the user the profile lives only in this folder and send them the changed files to keep.
1. `python3 tools/profile_sync.py pack <folder>` writes one JSON file for each profile file.
2. Read the versions in the desk's `profile` collection, then write only the changed files with `db_write_files` to `profile/<name>`.
3. Images in `profile/brand/` aren't backed up. Ask the user to keep the originals.

## Reminders
If the user wants them, create a scheduled task on weekdays in their time zone that runs `li-desk`. Notify only when someone must act.
