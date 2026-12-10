# Review: Phean home page, round 2 (unofficial concept)

Route: Design Soul stages 3 to 7 over round 1's intake and field (reused, not redone), Hallmark 2.0.0 custom route as builder. No subagents: every check that needs a fresh reader is **not run, packet ready** in `readback/`.

## Lead's five-second read (self-review, written from `../after2/after2-desktop-fold.png` before reopening intent.md)
"A lilac dusk hill. Three small clay figures have got an orange ball to the top and stopped. Above them, a white card asks: The launch is ready. Ship it on Monday? 1 Ship it, 2 Hold a week. On the left: AI agents do the tasks. You make the calls. It is a workspace where my AI agents ask me things and I answer. I would press 1." Matches the idea. Labelled self-review; it proves nothing about strangers.

## Checks

| Check | Result |
| --- | --- |
| True (soul.md 1) | Pass, by the lead. Every fact, quote, name and sample on the page is from phean.ai's home page as captured 9 Dec 2026 (`../before/before-text.txt`) or its live HTML (link targets, use-case anchors). Samples are labelled "Sample" or "Illustrative" as on the site. Six generated pictures are illustrative only (no product, person, customer or screen) and are listed for the owner's approval. New lines of copy are listed in `../summary2.json`. |
| Particular (blind reader) | **Not run, packet ready**: `readback/masked-desktop.png`, `masked-mobile.png`, `masked-desktop-full.png`, `masked.html`, `cohort.txt`, `masking-notes.txt`, `questions.md`. |
| Decided | Not run by a reader (same packet, question 3). Lead's claim, for the reader to test: the largest choice is the full-bleed clay hill with the request on its crest; the thing a typical page has and this one lacks is a product panel or proof row in the first screen. |
| Deep | Not run by a reader. Ordinary places named in advance: the state after the hero request is answered (the scene changes to the ship or hold picture and the card says what happened, "Ask me again"), and the footer's last line. |
| Character check | **Not run, packet ready**: `readback/pair-X-*.png`, `pair-Y-*.png`, unlabelled; key in `work/pair-key.txt`. |
| Task walk | Lead's own scripted walk (Playwright, not a fresh walker): keyboard 1 answers, Enter on "Ask me again" restores, click "Hold a week" works, focus moves to the next control and the focus ring is visible (`work/state-*.png`); no console errors; no horizontal scroll at 320, 1280, 1920; content complete with JavaScript off (`work/nojs.png`); reduced motion makes the crossfade instant (CSS). Not done: 200% text zoom, screen reader pass, a blocked hero image (the sky gradient token sits behind it, unverified by render). |
| Builder | Hallmark sloplint `--render`: **0 FAIL, 0 WARN, 0 REFLEX; 18 WAIVED, 2 ANSWERED, 4 DISMISSED, 6 NOTE** (`work/lint5.txt`). Hallmark's hero review and finish review in fresh context: **not run** (no subagents). No `ship` word was given. |

## Lint history (what the builder caught, what was overridden)
- Run 1: 5 FAIL. Fixed: raw `64px` in two paddings (tokens now); disabled-by-opacity (removed, real disabled state added); "Or connect Claude Code…" label at 3.25:1 over the sky at 1280 (now on its own night-2 ground); the Decision meta row read as an eyebrow above the question (moved below the options, which also puts the question first). Two malformed waivers rewritten.
- A lint fix broke the page: giving the mobile hero a text colour turned the request's question near-white on white (`work/mfold.png`). Caught on the capture, fixed with an explicit ink colour on the card. Recorded because the lint was clean while the page was broken.
- Overrides kept (rule 9): 13 sections (the owner's, in order); 2,220 words, a 9-word headline and a 35-word hero sentence (the owner's own; `copy: verbatim`); drawn-illustration gate 80 waived (the clay world is kept equity, extended); glow gate 29 waived (the glow is inside the subject's pictures, no CSS halo); 49b link wraps (owner's blog titles and footer labels); Bricolage Grotesque kept although Hallmark's catalog has it in a theme (the subject's own face).

## Honest comparison (all three first screens, `work/compare.jpg`)
Which would a stranger remember? On a live visit, round 2: the hill, the three figures at the top, and that pressing 1 made the night sky go up in light. On a static screenshot it is closer than I would like. The current site's clay figures are large and close, the boulder is the size of a sun; in round 2 the figures are small at the crest so the request can sit above them. The world is now the whole frame and the story has its turn, but the individual characters lost scale. Round 1 is the least memorable of the three.

## Human pass (marks added after the build was clean)
1. **Optical, off the grid:** the request card is placed by the picture's own coordinates (80.7% across, its tail on the crest at 47.5% down), not by the container; the tail lands between the ball and the third figure at 1280, 1440 and 1920.
2. **One motion with a reason:** answering plays the story's two endings from the site's own scene description: ship and the boulder goes up in a column of light with the figures cheering; hold and it rolls back down with them after it. The headline turns paper-white when the sky goes dark. Nothing else on the page moves.
3. **A small pleasure in an ordinary place:** the footer's last line, "The boulder will be back tomorrow. So will they." (new copy, built from the site's "The work comes back every morning; it always will").
4. **A line only this subject could have written:** the Camus line set at display size on the night ground, centred once.
5. **A deliberate asymmetry:** the page ends on the owner's own hero painting (figures mid-push, boulder huge), so the page closes where the current site opens; and the one-time "Ask me again", which lets the visitor make the call twice, the way the work comes back.

## Misses
- Every reader check is unrun. The direction was chosen by the lead looking at its own sketches.
- The clay figures are smaller in the first screen than on the current site (see above).
- On a phone the hero request is answerable in the first screen but the figures sit under the card's tail at the bottom edge; the world is mostly sky there.
- The generated figures are close to, not identical with, the site's own: rounder heads, a slightly different lilac; the "hold" scene's figures read as running and cheering more than chasing.
- Four use-case tabs link to phean.ai because their content was not in the fetched HTML; the agent marks in "Made for the agents you already run" were not captured, so names stand alone while the Codicons licence line is kept verbatim.
- The handoff section lost its interactive task panel and chat transcript (the six steps and the routine log carry the same story).
