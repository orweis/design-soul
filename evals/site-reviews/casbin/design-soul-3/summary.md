# Summary: Apache Casbin (casbin.org), round 3

Status: **draft**. Fresh eyes: **not run, packet ready** (`design-soul-3/critique/`).

## Idea

The model is a file you edit → the page edits one `model.conf` from top to bottom, and the same question (`e.Enforce("alice", "data2", "write")`) gets a new answer after each edit (false, true, false) while the code never changes.

Rules:
- Shape: the numbered file line, hung from one gutter hairline that runs the page. No boxes or cards.
- Behaviour: edit. Lines are added (`+`, purple) or struck through. Nothing else moves except one caret at the end.
- Limit: Inter and JetBrains Mono (mono only for file lines, calls, repo names, commands); one light ground, one dark screen; no icons, illustrations, logo belt, gradient, glow, rotating words or centred stacks.
- Signal: Casbin purple means "this line was just edited". Red appears once: the `false` at the peak.
- Voice: plain, second person, in edits and results. "Add a role. Alice is an admin now."

## Story

1. Once you wrote who-can-do-what into your code.
2. Every day a new rule meant changing that code in every service and language.
3. Until Casbin moved the model into a four-section file and left the code one call.
4. Because of that, ACL becomes RBAC by adding a role; every other model is another edit; the same file runs in every language and keeps its policy wherever you keep data.
5. Until finally one changed effect line makes a deny beat a role, and Alice is refused with no code change.
6. Ever since, the file is yours to write.

Beats: 1 the ACL file answering `false` / 2 the four PERM sections / 3 the RBAC edit answering `true` / 4 ledger of eleven models, one changed line each / 5 silent: "Through all of that, your code has not changed." / **6 turn and peak**: hard cut to purple-ink, the deny edit, `false` at poster scale in the only red, crossing the gutter / 7 the same call in eight languages with repos and dated stars, then storage, scale, roles and what Casbin does not do / 8 adopters as a wall of names / 9 ending: "Write yours." over the same four headers, now empty, with the editor, Get started and `go get`.

First and last frames: a full file that answers `false`; the same file emptied, a caret on line 2.

## Kept, cut, merged

Kept: the owl logo (real file, nav and ending), Inter, the purple (now the edit signal and the peak's full-screen ground), "Open-source authorization for web apps / clouds / AI gateway" (static), v3.11.0 release link, OpenSSF passing, Online Editor (now the primary action, twice), Get started, all the old nav links (Docs, Download, Plugins, Authorization Models gallery, GUI policy editor, Blog, Help, GitHub, Discord), the language list and star counts (amplified into a table with each language's real call), adopter names (in type), footer columns, the ASF incubation, copyright and trademark text verbatim.

Cut or merged: the grey logo belt (category uniform; names reappear in beat 8); the rotating-word animation (words kept); the three icon cards and three illustration blocks (merged into beats 1 to 4 and 7, each fact kept); the editor screenshot (replaced by the page behaving like an editor and two links to the real one); language and theme switchers and search (not rebuilt in a static concept).

The purple hero ground was retired from the first screen; its named replacement is the full-screen purple at the peak plus purple on every edited line.

## Pictures

None generated. The only image is Casbin's own logo file (`after3/assets/casbin.svg`, from casbin.apache.org/img/casbin.svg).

## Builder

Hallmark 2.0.0, custom route, scaffold `--custom`. Final lint: **1 FAIL, 0 REFLEX, 3 WARN, 4 WAIVED**.
- FAIL 58 (175 words on one screen): the ASF incubation, copyright and trademark text in the footer, kept verbatim (legal text outranks the budget).
- WARN 58 (953 words on the page; 18-word hero paragraph) and WARN 59 (10 sections): the score sets length; the ledger and language table are real code shown as evidence.
- Waived: 1 (Inter, Keep list, counted twice: base.css and tokens.css), 78 (calm-headline section heads), 77 (the ending is the empty file).
- Fixed on the way: placeholder tokens, off-scale spacing, four weights to three, button height, wrapping nav and repo links, a missing disabled state.

## Fresh eyes

Not run. Packet ready at `design-soul-3/critique/` (fold, full, mobile, squint, strip; `before/` with the same five; `brief.txt`, one line). Self-check, not evidence: frames 2, 3 and 4 share one texture and may read as interchangeable; the peak is not clearly the tallest section (height variation 0.27); beat 8 (names) is the weakest carrier of the idea.

## Not checked or unsure

- The Enforce answers (false, true, false) were worked by hand from the example files, not run in Casbin.
- Star counts are as the site's footer showed them on 10 December 2026, not checked against GitHub.
- Adopter display names were inferred from the site's logo file names (`se` → Schneider Electric, `eth` → ETH Zürich); ambiguous ones (360, JDLT, Musma, Ontario, rSpaceX and others) were left out.
- "Hundreds of projects ... Fortune 500 ..." is the site's own claim, not verified.
- Links with redirects (docs paths) were spot-checked, not all followed. Model gallery and policy editor point at editor.casbin.org as the live nav does.
- Screen readers not tested; focus checked by CSS only. Fonts load from Google Fonts; offline, system fallbacks apply.
- No dark mode (the old site had a theme toggle), no language switcher, no search.
