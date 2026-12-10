# Review: OpenFGA round 2

Concept: `after2/index.html` (+ `after2/404.html`), captures `after2/after2-desktop-fold.png`, `-desktop-full.png`, `-mobile-fold.png`. Unofficial concept built from the live page as content inventory. Builder: Hallmark 2.0.0, custom route.

## Checks

| Check | Result |
|---|---|
| True (lead, against sources) | Pass, with one paraphrase flagged. Every owner sentence on the live home page is on the page verbatim (typographic quotes and one ellipsis changed). Every tuple, object and model line traces to the Configuration Language page or the Direct Access guide (captured in round 1, `design-soul/captures/subject/`). The check `user:anne viewer document:new-roadmap` returning `{"allowed": true}` follows the docs' own statement for that model. The tuples come from two docs examples (team model, folder/document model) plus the Direct Access guide, drawn in one field; the section says where each comes from. "6267" carried as captured (live figure). Paraphrase: the note under the ledger joins two docs bullet lines into one sentence. |
| Particular (blind reader) | **not run, packet ready** (`readback/`) |
| Decided (blind reader) | **not run, packet ready**. Self-review: largest choice is the field at full frame with real tuples in it; a typical page of this kind would have a feature-card grid and a decision panel as the hero, and this one has neither as the hero. |
| Deep | Self-review: the idea is findable in the 404 (named in advance: the field with user:bob and document:meeting_notes.doc and no link between them, "No relationship tuple leads to this page.") and in the tuple ledger (the two tuples of the hero's check are lit there as in the field). Not findable in the footer (named in advance as the second place): the footer carries only the icon. Features and resources carry the device only as a three-dot seam. |
| Character check | **not run, packet ready** (`readback/pair-X-*`, `pair-Y-*`, unlabelled; key: X is new, Y is old, held here, not in the packet). |
| Task walk | Playwright script, not a person (`work/walk.js`): no horizontal scroll at 320, 375, 390, 1280, 1920; primary action above the fold at 1280x800 (bottom 645 px) and 390 (455 px); keyboard order skip link, logo, nav, community links, Ask AI, Quick start, GitHub, Tuples link, pause, all with a visible ring; reduced motion draws the field still and disables the pause control ("Field is still"); no-script renders the static field (`assets/field-static.svg`) and the full page; 200% text, no overflow; no console errors. Copy button writes the snippet with a status message. Not walked: a real touch device, a screen reader. |
| Builder | Hallmark sloplint `--render`, final: **3 FAIL, 0 REFLEX, 0 WARN, 3 WAIVED, 5 NOTE**. The three FAILs are overrides under Design Soul rule 9, recorded in the stamp: 2a twice (the brand's green-to-cyan ramp on the 2 px top rule and the Ask AI button, kept equity) and 54 ("Features", the owner's section name, set as a heading). Waived: 47b, 23, 82 (stamp), 59, 49b, 79. NOTE 58 (661 words, 215 on one screen; owner's copy carried verbatim), NOTE 19 ("All rights reserved", legal line kept). Hero review and finish review: run in-thread by the lead (no subagent), labelled self-review; finish word **fix**, findings below. |

## Lead's five-second read of the render (self-review, written before reopening intent.md)
"A dark developer site. A big field of green-to-cyan dots, some of them labelled `user:anne`, `folder:planning`, `team:product`, joined by thick links with words on them; one white path. It is about permissions as a graph. Open source; Quick start." It matches the intent. It was written by the person who made it.

## Before, round 1 and round 2, side by side (self-review)
- Old (`before/before-desktop-fold.png`): wordmark left, a 12x10 dot grid right, half the frame. Memorable, means nothing, and absent on the phone.
- Round 1 (`after/after-desktop-fold.png`): white page, green panel with one tuple and a toggle. True, forgettable, could be any of five authorization sites in the batch.
- Round 2: the old page's world at full frame, at 390 as well, with the docs' graph living in it. Which would a stranger remember? My answer is round 2, then the old page; I cannot test it on myself. The honest risk: a dark page with a bright node graph is close to the generated baseline for "developer tool" (`field.md`), and a reader may see "glowing graph hero" rather than "OpenFGA's pattern". Solid fills, no glow, the subject's exact grid and the labels are what separate it.

## Finish review (in-thread, self-review): fix
1. Second half of the page is long and quiet (Features is 215 words on one screen). Kept: owner's copy, rule 9. Not fixed; it is where the page goes plain on purpose, but the idea does not reach it beyond the seam.
2. The owner's terminal recording is a drawn window (Hallmark 47a family). Kept as the owner's asset, waived 47b.
3. Field labels at 13 to 14 px mono over a busy field: readable at 1440 and 390 in captures; at 1280 x 800 some labels sit close to dots. Accepted.
4. "Ask AI" on the live site opens the kapa.ai widget; the concept links to the home page. Wiring not reproducible here: flagged.
5. The generated horizon at the close is atmosphere, not evidence; it is captioned and listed. If the owner declines it, the drawn field fills the slot (`field.js` with no nodes).

## Human pass (marks added after the clean build)
1. **Motion with a reason:** the field forms in a diagonal wave and a pulse travels anne's path, viewer then parent_folder, to the roadmap; one unlabelled link dissolves and another forms each second, as the live pattern video does. Everything else on the page is still.
2. **A small pleasure in an ordinary place:** the 404 is the field with `user:bob` and `document:meeting_notes.doc` unjoined and the line "No relationship tuple leads to this page." (the Direct Access guide's false case).
3. **Optical adjustment:** the `{"allowed": true}` line hangs its brace one character into the margin so the quote marks align with `check` above it.
4. **Copy only this subject could write, from its own material:** the ledger's closing sentence, quoted from the docs: "Referencing relations on related objects defines transitive implied relationship."
5. **Deliberate asymmetry:** in the tuple ledger the two rows of the hero's check are lit in ink, the other four left in the ramp, so the ledger reads as the field written down.

## Sorting of findings
No broken fact. No blocked task. Read-back pending. Craft items above.

## What one piece of real material would most improve the piece
The maintainers' own choice of example model for the home page (or the Playground's sample store), so the field shows a graph they chose rather than the lead's pick from the docs.
