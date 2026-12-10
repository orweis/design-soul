# Review, round 2: Berkshire Hathaway home page (unofficial concept)

No subagents. Per the skill's "Without subagents" section, the blind judge, the blind reader and the character check were **not run, packet ready** (`readback/`). Everything below that is a judgment is the lead's and is labelled self-review.

## Five-second read of the render (self-review, written before reopening intent.md)

From `../after2/after2-desktop-fold.png` alone: the official home page of an old company, its name in typed small capitals, an address in Omaha, sixteen purple links to its documents, nothing else. I would open the announcement or the annual meeting link. Remembered: that it has nothing on it. At 390 (`after2-mobile-fold.png`): the same, now readable, one column, thirteen of sixteen titles in the first screen.

## Character ledger outcome

Every part of the signature is carried at the same strength (`character.md`): refusal, evenness, the temperature (system serif, navy, purple, red visited, bullets, grey rules), the two-size wordmark, the owner's pairing on desktop, the GEICO oddity, the comment line, the flush-left footer. One retirement, replaced: the two cramped columns on phones become one column in the owner's order. Nothing was retired without a replacement. Less character than found: no. Round 1's navy block, column re-pairing, web font, enlarged wordmark and edited apostrophes are all withdrawn.

Honest comparison of the three desktop folds (`work/compare-desktop.png`: before, round 1, round 2): a stranger would remember the before page and round 2 equally and for the same reason, the absence. Round 1 is the one a designer notices, and it is the one that is no longer this company's page. At 390 (`work/compare-mobile.png`) round 2 is plainly better: titles on one or two lines instead of eight, dates legible, bullets kept.

## Builder record

Route: restraint (`builders.md`), in the project's own system: the owner's HTML rebuilt as semantic HTML with one token-based stylesheet. Hallmark 2.0.0's `sloplint --render` run as the outside check (`work/sloplint.txt`, renders in `work/hallmark/shots/`).

- First run: 1 FAIL (48, a literal colour on the rule), 21 REFLEX, 1 WARN, 4 malformed waivers.
- Final: **0 FAIL, 0 WARN, 0 open REFLEX; 15 WAIVED (7b ×3 owner's white, 49b ×10 owner's titles, 75 owner's leading, 79 space below the owner's content); 1 ANSWERED (F23 no description); 2 DISMISSED (77 section count, F1 owner's straight apostrophes); 2 NOTE (58: 176 words on the first screen, copy verbatim; "4 reflex gates waived is a house style": the house style is the owner's).**
- Fixed from the lint, not waived: the literal colour (now a token), the 4 px scale (margins 9/13/14/18 → 8/12/12/16, which also matches the original's 45 px rows within a pixel), `:active` styling added (red, the old browser default for a pressed link).
- Hallmark's hero review and finish review: not run (they need a fresh context). Not self-run as if blind.

## Task walk (scripted Playwright, headless Chromium; no human hands)

Task assumed: "Where is the notice about Warren Buffett, and when is the next meeting?" Script: `work/walk.js`.

| Check | Result |
| --- | --- |
| Hit areas under 24 px at 320, 390, 1280, 1440 | first run: GEICO image and text links at 23 px; fixed (8 px padding); recheck **0 under 24 px** at all four widths |
| Horizontal scroll at 320, at 390 with 200 % text, at 320 with a tripled title and a 60-character unbroken word | none (scrollWidth = viewport in all) |
| Wordmark | one line at 320 (31 px tall), 390 and desktop |
| First screen | 1440 x 900 and 1280 x 800: all 16 links; 390 x 844: 13 of 16, meeting link 6th |
| Keyboard | Tab order = reading order: 16 links, GEICO image, GEICO text, Legal Disclaimer; 2 px navy outline on each |
| GEICO gif blocked | alt "GEICO logo", box holds, lines stay (`work/walk-noimage-320.png`) |
| Reduced motion | no motion exists |
| Console | one failed request: googletagmanager.com, refused by this network (the kept Analytics tag) |
| Links | all 16 berkshirehathaway.com targets return 200 (curl, 10 Dec 2026). sec.gov and geico.com not on the allowlist: unverified |
| Words | the page's visible text is word-for-word the live page's (diff of `../before/before-text.txt` and `../after2/after2-text.txt`: identical apart from a trailing space) |
| Print | one sheet, two columns, each title followed by its address (`work/print-preview.png`) |
| Contrast | navy 16.0:1, purple 9.4:1, visited red #e00000 5.0:1 (was #ff0000 4.0:1) |
| Weight | HTML + CSS + favicon + gif ≈ 11 KB, no web font |

Phone bullets hang in the margin about 10 px from the screen edge (24 px side padding on phones; first try at 20 px put them 2 to 5 px from the edge at 320, fixed).

## The four checks and the character check

- **True: pass.** Every word, date, number and link is the live page's (diff above). Nothing added to the home page. Additions elsewhere: the 404's line "Page not found." (new copy, flagged) and the favicon (proposed).
- **Particular: not run, packet ready.** Even a real blind reader will likely identify the subject from content and from the famous look (`readback/masking-notes.txt`).
- **Decided: self-review only.** Largest choice: to change nothing a visitor would see at desktop and to withdraw round 1's block. What a typical page has and this one does not: picture, nav, search, tagline.
- **Deep: self-review only.** Footer: the owner's comment line verbatim, flush left. 404: the owner's same sentence under the masthead, with "Official Home Page" as the way back.
- **Character check: not run, packet ready** (`readback/pair-*`, key in `work/pair-key.txt`). Expected: a tie on care and memory at desktop, a win at 390; it should lose "looks like other sites" to neither, since both are the same page. A tie on memory is a pass by the rule, but say so plainly.

## Human pass (marks)

1. **Optical:** on phones the bullets hang in the margin, so every title starts on the rule's left edge, and the bullets the owner uses survive the reflow (round 1 deleted them).
2. **Small pleasure in an ordinary place:** `404.html` is the masthead, "Page not found.", and the owner's own comment sentence; "Official Home Page" becomes the link home.
3. **Small pleasure in an ordinary place:** the print sheet keeps the two columns and prints each document's address after its title, for a shareholder who files it.
4. **The favicon** the site has never had (`/favicon.ico` is 404): the bold serif "B" from the wordmark's own construction, navy on white. Proposed, needs owner approval.
5. **A line only this subject could have written:** none added; the page's own comment line is kept verbatim and reused on the 404. Motion: none, by decision.

## Misses

- No blind judge, reader, character check or Hallmark fresh-context reviews: packet only.
- The spectacle is of kind (the refusal), not of scale. By the letter of `character.md` the round asks for more; for this subject I judge that adding scale is the error the same file names. A reader may disagree.
- At desktop the change is nearly invisible. A round that looks like it did nothing is the honest result and also the risk.
- No peer conglomerate site seen; cohort peers are named unseen.
- Generated image made (sketch C) and refused; it is not in the concept.
- Task walk scripted, not by a person; sec.gov and geico.com unverified; real visitors not tested.
- The ledger log was written to `design-soul-2/ledger.json`, not a shared ledger.
