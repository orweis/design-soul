# Review: Keycloak, round 2

Lead: one agent, no subagents. Everything below that is not a script result is self-review and is labelled so. The blind judge (stage 4), the blind reader and the character check (stage 7) were **not run**; the packet is in `readback/` for the commissioning session.

## My own five-second read (self-review, written from `after2/after2-desktop-fold.png` before reopening `intent.md`)

"An open-source identity and access management project. A low-poly dawn landscape fills the screen; the hexagon logo rises behind the hills on the right; two buttons, Get Started and Download. For developers. I'd click Get Started. I'd remember the hexagon coming up over the faceted hills." Weaker than a blind read: I know the name and the intent.

## Checks

| Check | Result | Who / how |
| --- | --- | --- |
| True | **Pass.** Every heading and paragraph is the owner's text from `before/before-text.txt`, verbatim (apostrophes made typographic). The command, its caption and "Start Keycloak on Docker" are verbatim from the Docker guide; route names from the Guides page; 26.8.2 from Downloads; news items, dates and URLs from the home page; GitHub badge is a snapshot (38.3k). No customer, number or claim added. The landscape is generated and illustrative; it shows no product, person or fact. | Lead, against the captures |
| Particular (blind reader) | **Not run, packet ready** (`readback/`) | Commissioning session |
| Decided | Self-review only: the largest choice is the faceted country with the mark rising over it; the absent typical element is a product panel beside the headline (and any logo wall or figures band). | Lead |
| Deep | Self-review only: the named ordinary place, the 404, stands in the same country with the mark rising and the error line in the owner's plain voice ("This page is not here. The guides and docs are."; hypothesis). The second named place, the closing downloads line, carries 26.8.2 on the owner's own banner. | Lead |
| Character check | **Not run, packet ready** (`readback/pair-*`, key in `pair-key.txt`) | Commissioning session |
| Task walk | **Pass with notes.** Playwright script by the lead, not a separate walker (`work/walk.js`). Keyboard: 24 stops in order, every one with a visible 2 to 3 px outline; skip link first. Touch targets: none under 24 px at 320 or 390 except the inline "Trademark Usage page" link in the legal sentence (inline links are exempt). No horizontal scroll at 320 (330 px overflow found on "Download Keycloak 26.8.2", fixed, re-measured 320). No console errors, no failed requests. Reduced motion: the rise animation collapses to 0.01 ms. Scripting off: content visible, Copy button stays hidden, command selectable. Hero images blocked: the hero falls back to the land colour and headline contrast holds; a broken-image glyph at the top-left was found and removed with an onerror handler (with scripting off it may still show: open). Text at 200 % on a 390 phone: "Management" broke mid-word in the first build (the same fault as round 1), fixed by sizing the phone headline from the viewport; re-checked, no mid-word break. Clipboard success shows "Copied" only after the promise resolves; failure selects the text and says so. Links in the first screen and footer go to keycloak.org, github.com and linuxfoundation.org as found; not followed live. | Lead |
| Builder | **Hallmark 2.0.0, custom route.** `sloplint --render`: first run 10 FAIL (token literals, 320 overflow), 7 REFLEX; final **0 FAIL, 0 REFLEX, 0 WARN, 6 WAIVED (80, 59 ×2, 49b ×4 instances), 1 ANSWERED (F19), 3 NOTE (19 legal line, 58 page words, 58 words in one screen)**. 404: 0 FAIL. Hero review: in-thread, `fix`, 3 findings, 3 resolved (below). Finish review: in-thread, `fix`, 4 findings, 2 resolved, 2 unresolved (below). | Hallmark scripts; reviews in-thread per Hallmark's no-subagent rule |

## Hallmark hero review (in-thread: I read `review-hero.md` and ran it against my own render)

`fix`
1. The mark collided with Download at 1920 and sat 30 px from it at 1280. **Resolved**: anchored at right 4 %, re-rendered at 1280, 1440, 1920.
2. The mark's foot was a straight horizontal cut floating above the hills, so it read as a bad crop. **Resolved**: the occluding layer is now a cut-out of the land itself, traced along the ridge from the generated picture (`work/ridge.py`), so the hexagon disappears behind real facets.
3. Custom-run question, "would a model make this screen for this prompt?": a centred headline over a low-poly wallpaper is a 2014 landing page. **Resolved in part**: the wallpaper is now a place with a horizon, and the mark rising off-axis breaks the single centred axis. The centred type stack remains, on purpose: it is the owner's own composition (carried).

## Hallmark finish review (in-thread)

What the page is about: an open-source sign-in server, shown as a faceted dawn country, then the owner's feature story. What a visitor would remember: the hexagon rising over the hills.

`fix`
1. Seen before: below the dark SSO section, the paper sections (brokering, federation, consoles) read as a conventional docs-site feature tour. **Unresolved**, by decision: the owner's sections are kept in the owner's order (rule 9); varied by ground and alignment only.
2. Carried: the facets appear in the hero, the SSO ground, the close and the 404, but not in the middle third. **Unresolved**, by decision: that is the "goes quiet" stretch on the intent card.
3. The federation section was thin (gate 77). **Resolved**: the diagram widened to nine columns.
4. The Copy button stretched to 83 px beside the wrapped command. **Resolved**: it holds 48 px at the top of the row.

Idea vs page: the stamp's idea describes the first screen and the close. The largest gap is the middle of the page, where the idea is absent by plan.

## Finding sort

1. Broken or invented fact: none found.
2. Blocked task: none. (Round 1's 'Open Source' omission and the phone headline break are fixed.)
3. Read-back: not run.
4. Craft: broken-image glyph on a blocked hero image (open); the page is long (593 words visible, by keeping the owner's text).

## Human pass (marks added after the build was clean)

1. **Optical, by hand:** the hexagon rises behind the ridge that is in the picture, traced facet by facet from the generated land, not behind a straight mask (desktop and phone crops traced separately).
2. **One motion with a reason:** the mark rises once on load, as the sun would over this dawn palette; everything else is still.
3. **A small pleasure in an ordinary place:** the 404 stands in the same country, the hexagon rising, with "This page is not here. The guides and docs are." Also the selection colour is the land's peach.
4. **A line only this subject could have written:** "No need to deal with storing users or authenticating users." moved from the hero's small print to sit, set large in the light display weight, beside "Single-Sign On" over the real sign-in page.
5. **A deliberate asymmetry:** the mark stands right of the centred headline, off the axis, so the scene is a landscape and not a badge.

## Changed copy (before → after)

| Before | After |
| --- | --- |
| Hero second sentence "No need to deal with storing users or authenticating users." | Moved, verbatim, to lead the Single-Sign On section |
| (none) | "Start Keycloak on Docker", the docker command and its caption, verbatim from the Docker guide, with a Copy button ("Copy", "Copied", "The command is selected. Press Ctrl+C to copy it.") |
| Twelve feature tiles, no heading, icons | "Features" heading; the twelve titles and lines verbatim; no icons |
| (none) | Closing "Start Keycloak", five routes (OpenJDK, Docker, Podman, Kubernetes, OpenShift), "Download Keycloak 26.8.2", "All guides" |
| (none) | 404: "404 / This page is not here. / The guides and docs are." (hypothesis), actions Guides and Docs |
| Straight apostrophes | Typographic apostrophes (no wording change) |
| (none) | "Skip to content" |

Dropped content: none. Every section, paragraph, tile, news item, link and the legal text of the current page is present.

## Overrides of the builder

| Builder rule | Kept | Reason |
| --- | --- | --- |
| 58 screen and page budgets (house rule) | The owner's full section text (593 words) | `copy: verbatim`; a long existing home page keeps its sections (builders.md) |
| 19 stock second action / "All rights reserved" | "Get Started" and the legal line | The owner's label and legal text |
| 80 drawn illustration | `banner.svg` facets at full size | The subject's own art, kept equity |
| 59 section gaps | News strip flush under the hero | The owner's order; kept equity |
| 49b wrapping links | The owner's news titles | Verbatim titles |
| Face collision (`theme.mjs check`: Red Hat Display is set by the Furrow theme) | Red Hat Display | It is the product's own face (sign-in and admin screens) |
| Hallmark imagery: no drawn illustrations | A generated landscape | Extending the subject's illustrated world outranks the refusal (builders.md, Pictures); listed for the owner, with the own-art fallback rendered (`work/ownart-desktop-fold.png`) |

## Misses

- No blind judge, blind reader or character check: packet only.
- Both Hallmark reviews in-thread, the builder of the page reviewing itself.
- The centred stack remains (the owner's composition); a reader may still call the hero a familiar landing page.
- The middle of the page is conventional and quiet; the idea does not reach it.
- Partly occluding the project's mark behind scenery needs the owner's consent (brand use).
- Broken-image glyph possible when the hero image is blocked and scripting is off.
- Weight not measured over a server; estimated about 220 KB for the first screen including fonts.
- Cohort still thin (Okta the only direct identity competitor seen).
