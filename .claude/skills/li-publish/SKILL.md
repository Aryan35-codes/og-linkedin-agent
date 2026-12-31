---
name: li-publish
description: Hand over a finished LinkedIn post in the Claude app, or post it from the user's own computer when they have given access. Use when a post is ready, approved, or the user says post it.
---

**First:** follow `${CLAUDE_SKILL_DIR}/../../../CLAUDE.md` if it isn't loaded. `brain/`, `tools/` and `templates/` are beside it.

Posts are delivered in the chat. They are never committed to GitHub.

## Before either route
1. `python3 tools/check_post.py --final work/posts/<draft>` must pass. If it fails, say what is blocking and stop.
2. Show the exact text, the image or PDF, and the day and time. Get a clear yes to that version. Any later change needs a new yes.

## Route A: hand over (default)
1. Put the post text alone in a code block, ready to copy. No notes, no header.
2. Send the image or carousel PDF as a file. For a carousel, give the document title to type in.
3. Say in one line how to post it: text only, photo, or document.
4. Ask for the post link once it's live.

## Route B: post from the user's computer
Only when the user has connected their computer or browser in this session and asked for this post to be published.
1. The user signs in to LinkedIn themselves. Never ask for, type or save a password or code.
2. Check the page is the owner's personal profile, not the company page or someone else's account.
3. Paste the approved text and attach the approved file. Compare the preview with the approved version, including line breaks.
4. Press Post once. If anything differs or an unexpected prompt appears, stop and ask.
5. Open the live post, confirm it's there once, and give the user the link. If unsure whether it went out, check the profile before trying again.

Only the one approved post. No likes, comments, messages or connection requests by this route. LinkedIn restricts automated activity, so Route A is the safer choice.

## Route C: post through a connected tool
Only when a posting tool is connected to the owner's own profile and the user has chosen this route.
1. Read the connected profile's name first. If it isn't the owner, stop.
2. Say once that LinkedIn's API terms restrict automated posting, so the user can decide.
3. Send only a version that was approved, at its approved time. Check the live post and give the link.
4. If the tool can't attach the format, such as a PDF carousel, use Route A.

## After it's live
Offer to update the tracker: status, link, date, time and final text.
