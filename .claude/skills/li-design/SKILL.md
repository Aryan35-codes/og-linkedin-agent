---
name: li-design
description: Design a carousel, graphic or photo choice for a LinkedIn post. Use when a post needs visuals, or a design needs changing.
---

**First:** follow `${CLAUDE_SKILL_DIR}/../../../CLAUDE.md` if it isn't loaded. `brain/`, `tools/` and `templates/` are beside it.

1. Read `profile/design.md`, `profile/lessons.md` and the draft. A design starts from an approved idea, not an empty page.
2. **Choose the format and say why:**
   - A real photo, if the post tells a story.
   - Text only, if the post is an opinion.
   - A carousel, only if the reader needs steps, a comparison or a plan.
3. **Photo:** look through `work/photos/`. Suggest the photo and the crop. If nothing fits, write a one-line shot request: who, where, what's in frame.
4. **Carousel:** write the story before the slides.
   - Cover: the promise, 10 words or fewer.
   - Slide 2: why it matters to this buyer.
   - Middle: one idea a slide, 30 words at most.
   - Last: the thing to do next, never "follow for more".
   - 5 to 8 slides. If one can go without being missed, remove it.
5. Write `work/posts/<ID>-slides.json`, then run:
   `node tools/render_carousel.js work/posts/<ID>-slides.json work/out/<ID>`
   Slide types: `cover`, `text`, `list`, `photo`, `close`. Use `\n` in a title to choose the line break.
6. Open every PNG. Fix overflow, bad line breaks and weak contrast, then render again.
7. Run section 3 of `li-review` on it.
8. Hand over the PDF. Say which facts on the slides are unconfirmed and whether the brand theme is still a placeholder.

Create `profile/theme.json` from the template if it's missing. Change colours, fonts and logo only in `profile/theme.json`, so every design stays consistent. Save design feedback with `li-learn`.
