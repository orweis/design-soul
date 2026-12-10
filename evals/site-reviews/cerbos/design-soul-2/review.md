# Review: Cerbos home page, round 2

Lead's own work throughout; no subagents. Every check run by the lead is labelled self-review. The blind reader, the character check and the sketch judge are **not run, packet ready** (`readback/`).

## Five-second read of the render (self-review, written from `after2/after2-desktop-fold.png` before reopening intent.md)
"A big yellow strip with a black horned monster standing in a golden arch; little tags (User, AI agent, MCP client, API, Workload) go in one side and come out with ticks and crosses. Above and below, in huge black type: Authorize every identity. Govern every action. It is access control for people and AI agents. Book a demo." Compared with the intent card: the idea (the yellow is the gate, the dog keeps it, identities pass through) is legible. What it does not say in five seconds: that the product is policy-based and open source; that comes from the second and later screens.

## Which first screen would a stranger remember? (honest look, `before/before-desktop-fold.png` beside `after/after-desktop-fold.png` and `after2/after2-desktop-fold.png`)
- **Before:** centred Poppins headline, a tab strip and a panel whose Cerbie tile is half under the fold. Pleasant, generic; the mascot is the only memorable thing and it is small.
- **Round 1:** split, headline left, yellow panel right with a small decision table and a 70 px Cerbie on the seam. Tidier; the decision table is the category default.
- **Round 2:** the headline cut by a full-width yellow band with the mascot at about 300 px in a gateway and identities walking through it. This is the one a stranger would describe the next day ("the yellow gate with the monster"). Self-review, not evidence; the character check is the real test.

## Checks
| Check | Result |
|---|---|
| True (self-review) | Pass. Every line, figure, logo, quote, portrait, award and link traced to cerbos.dev's home page captured 9 Dec 2026 (`before/before-text.txt`, `design-soul/captures/brand/home.html`) or to cerbos.dev's about page (origin sentence in the footer band) and audit-logs feature page (sample log). Hrefs re-taken from the captured HTML. Illustrative: hero chips' ticks and crosses (Cerbos's own hero art, no reason or policy implied), two generated gateways. One alt text is generic ("AI infrastructure integration") because the logo could not be identified. |
| Particular (blind reader) | **not run, packet ready** (`readback/masked-*.png`, `cohort.txt`, `masking-notes.txt`, `questions.md`). |
| Decided (self-review) | Largest choice: the hero headline broken by a full-bleed yellow band holding the mascot in a gate. Omitted vs typical: no decision/code panel in the hero, no split, no stats band, no icon card grid, no dark CTA band. |
| Deep (self-review) | Ordinary places named in advance: (1) footer: the closing gateway stands on the footer's yellow band, which carries the owner's origin line "Cerberus decided whether you could pass. That is authorization, and it is the job we do." Pass. (2) Comparison table: the Cerbos column is the yellow, with Cerbie in its head; on phones each row shows the Cerbos cell in yellow. Pass. |
| Character check | **not run, packet ready** (`readback/pair-X.png`, `pair-Y.png`, key in `work/pair-key.txt`). |
| Task walk (scripted Playwright, headless Chromium; not a human) | Pass with notes (`work/walk.txt`): 84 tab stops, every one with a visible outline; skip link first; menu opens at 390; no horizontal scroll at 320 and 390; reduced motion stops the chip animation (static, sorted); content and h1 present without JavaScript; 200% text keeps width; no console errors or failed requests (Google Fonts reachable). Notes: three inline text links are under 24 px tall (allowed for inline links in sentences, WCAG 2.5.8 exception); with images blocked, logos fall back to their alt names and the gate band shows broken-image outlines (cosmetic). External link destinations not followed. |
| Builder | Hallmark 2.0.0, custom route. `sloplint --render`: **0 FAIL, 0 REFLEX, 0 WARN**; 24 waived (5 waivers: 49b, 59, 77, 79, 72), 4 dismissed (25, 42, 46a, 59), 1 answered (F20), 6 notes (word counts, owner's "seamless" and "industry leading"). Fixed rather than waived: spacing off-token (24a), stage width 100vw (34), hero width at 1920 (44d, by moving the gate out of the h1 and capping the hero size), product labels before headings read as eyebrows (54, moved below), capitals at 14 px (67, acronyms wrapped in abbr), five weights (F19, cut to three), typographic apostrophes (F1). Hero review and finish review in fresh context: **not run** (no subagents); no in-thread substitute claimed. |

## Sorted findings and dispositions
1. Facts: none broken. Owner's eyebrow "Authorization management platform" removed from above the headline (Hallmark Floor 9); the words survive in the page title and meta description. Listed.
2. Task: comparison table hid the Cerbos column on phones (horizontal scroll). Fixed: stacked rows with labels; rechecked at 390.
3. Read-back: pending.
4. Craft, fixed: close section image showed its box edge and a split layout → centred close with side-masked stage standing on the footer band; teams list spacing; PDP tags stacking; Why-band wires reaching the chips; hero gate finials touching the band edge (image at 93% height); footer social list vertical.
5. Craft, open: the Why band's head and diagram leave a tall empty gap at 1440; the logo row's lighter logos (Utility Warehouse) are faint as served; mobile hero band crops the gateway posts.

## Human pass (marks added after the clean build)
1. **Hand-set rag:** "Authorize every identity." flush left and "Govern every action." flush right, so the two sentences sit on either side of the gate; descenders of the first line hang into the yellow on purpose.
2. **One moment of motion with a reason:** identities walk through the gate and come out sorted; everything else is still; reduced motion shows them sorted.
3. **A small pleasure in an ordinary place:** the page ends on a golden gateway with Cerbie standing on the footer's yellow band; the comparison table's Cerbos column head carries a 22 px Cerbie.
4. **A line only this subject could write, from its own material:** the about page's "Cerberus decided whether you could pass. That is authorization, and it is the job we do." in the footer band, linked to "The origin of our name".
5. **A hung quote:** Rob Crowe's quote hangs its opening mark into the margin.

## What is absent and what would most improve the piece
Absent: Hub screenshots, the live playground, docs. The one piece of real material that would most improve it: Cerbos's own illustrator extending Cerbie's world (the pedestal and box from the current hero) into the gateway, replacing the two generated pictures.
