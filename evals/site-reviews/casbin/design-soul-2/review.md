# Review: Apache Casbin, round 2 (unofficial concept)

## Lead's five-second read (self-review, written from the screenshot before reopening intent.md)
"A deep violet page. Four enormous bracketed words stacked like floors: request_definition, policy_definition, policy_effect, matchers, each with a short line of code at its end. Above, Apache Casbin, open-source authorization for clouds, Get Started. It is an authorization library and the thing on the screen is its config file." Weaker than a blind read; labelled self-review.

## Checks
| Check | Result |
| --- | --- |
| True | Pass (lead). Every sentence is from casbin.apache.org (home, How It Works, Model Syntax, Get Started) or is a link label or source note; the ACL and RBAC models and nine enforcer lines are verbatim; logos, star counts, badges as captured. Generated pictures are atmospheric only and listed. One lead-written explanatory line: the editor caption "The editor with the RBAC model: requests on the left of the result pane, true or false on the right." (describes the capture). |
| Particular (blind reader) | **Not run, packet ready** (`readback/`). Known leak: the CONF section names identify Casbin to anyone who knows its syntax; that is the idea, see `masking-notes.txt`. |
| Decided | Self-pre-check only: largest choice is the model file at ~96 px as the hero's structure; absent from a typical page: a product screenshot, a logo strip in the hero, an allow/deny card. Needs the blind reader. |
| Deep | Ordinary places named in advance: section 2's enforcer line (the same `path/to/model.conf`, underlined in the hero's pink) and the 404 (the docs' own Delphi example, "// Alice is sad", in the night with the gopher). Both present. Not reader-checked. |
| Character check | **Not run, packet ready** (`readback/character-pair-*.png`, key in `work/character-pair-key.txt`). Lead's honest guess, not evidence: the new first screen is the one a stranger remembers (the giant brackets); the old one has the logo strip in view, which the new one gives up. |
| Task walk (lead, Playwright, self-run) | 1440 keyboard: tab order nav → language → GitHub → Discord → search → theme → pill → actions → badge → model switch (arrow keys) → source link → 17 language buttons → editor; focus visible on night (pink ring) and paper. 320: no horizontal scroll (scrollWidth 320); wordmark text visually hidden below 360 px to stop the icon overlapping, the H1 carries the name. 200% text at 720: no horizontal scroll. Reduced motion: rotating word stays "applications", the role storey appears without the rise. Scripting off: ACL model, Golang line and "applications" shown. Hero image blocked: a broken-image icon showed top left; **fixed** with `onerror` removal, the night colour carries. Console: no errors. Links not followed (network allowlist; targets copied from the live page). |
| Builder (Hallmark 2.0.0, custom route) | `sloplint --render`: 0 FAIL, 0 WARN, 7 waived (81 plexus picture as kept equity; 1 Inter as the site's own face; 38iii the live site's coloured language word; 26b nothing disabled; 77 the document column; 79 lint reads only the head block; 42 live nav and footer), 1 dismissed (F4, the second action is outlined), 4 notes on gate 58 (638 words, 163 on the logo screen, the owner's 14-word subtitle), kept as override, not waived (Floor 13 is not waivable). 404: 0 FAIL. Hero review and finish review in fresh context: **not run** (no subagents). |

## Findings sorted
1. Broken fact: none found.
2. Blocked task: hero picture blocked left a broken-image glyph. Fixed, rechecked.
3. Read-back: pending (packet).
4. Craft, fixed during the build: JetBrains Mono ligatures turned `==` into a single glyph in the CONF lines (exactness: turned off); nav links wrapped at 1280 (nowrap, language label hidden below 84rem); buttons wrapped at 320 (nowrap, wrap the row); focus ring on the language summary 1.63:1 (ring now pink on night); logo wall last row of two (now centred rows like the live site); invented bracket labels `[models]` `[storage]` `[languages]` on the feature columns removed (they looked like real CONF sections and are not).
5. Craft, open: in the hero the code lines sit far right of their section names at 1440; read as plaques, but the gap is long. The features section in dark mode has generous empty space above and below.

## Human pass (marks added, not fixes)
1. Optical: each storey's opening bracket hangs into the left margin so the words, not the brackets, sit on the container edge.
2. Motion with a reason: picking RBAC makes `[role_definition]` rise into the building (320 ms, transform and opacity); nothing else on the page moves except the site's own typing word.
3. A pleasure in an ordinary place: the 404 is set in the night with the gopher at its native size and the docs' Delphi example, whose else-branch reads "// Alice is sad".
4. A line only this subject could have written: "// Alice is sad" (from Get Started), not a line of mine.
5. A deliberate asymmetry: the role storey is the only band in a second violet, and it bleeds a few pixels past the column on both sides.

## Restraint
Not the direction. Round 1's restraint was not enough: it removed the violet night, the rotating word's character and three pieces of chrome, and put nothing of equal force in their place. Here the live page's character is carried or amplified and a fact is added to the first screen.

## What one piece of real material would most improve it
The owner's own high-resolution hero artwork (the source of `/img/background.png`), to replace the generated plexus.

## Not tested
Real visitors. The claim that developers read the storeys as the model is a hypothesis.
