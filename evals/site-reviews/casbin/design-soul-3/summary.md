# Summary: Apache Casbin (casbin.org), round 3

Status: revised after one round of fresh eyes (verdict: **composed**). Draft captures kept in `design-soul-3/draft/`.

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

Beats: 1 the ACL file answering `false` / 2 the four PERM sections / 3 the RBAC edit answering `true` / 4 ledger of eleven models, one changed line each / 5 silent: "Through all of that, your code has not changed." / **6 turn and peak**: hard cut to purple-ink, the deny edit, `false` at poster scale in the only red, crossing the gutter / 7 the same question in eight languages, Go first, with the PyCasbin result and a footnote of repos and dated stars / 8 adopters as a wall of names / 9 the whole final file with storage, filtered loading, role managers and "not authentication" pinned to its lines / 10 ending: "Write yours." over the same four headers, now empty, with the editor, Get started and `go get`.

First and last frames: a full file that answers `false`; the same file emptied, a caret on line 2.

## Kept, cut, merged

Kept: the owl logo (real file, nav and ending), Inter, the purple (now the edit signal and the peak's full-screen ground), "Open-source authorization for web apps / clouds / AI gateway" (static), v3.11.0 release link, OpenSSF passing, Online Editor (now the primary action, twice), Get started, all the old nav links (Docs, Download, Plugins, Authorization Models gallery, GUI policy editor, Blog, Help, GitHub, Discord), the language list and star counts (amplified into a table with each language's real call), adopter names (in type), footer columns, the ASF incubation, copyright and trademark text verbatim.

Cut or merged: the grey logo belt (category uniform; names reappear in beat 8); the rotating-word animation (words kept); the three icon cards and three illustration blocks (merged into beats 1 to 4 and 7, each fact kept); the editor screenshot (replaced by the page behaving like an editor and two links to the real one); language and theme switchers and search (not rebuilt in a static concept).

The purple hero ground was retired from the first screen; its named replacement is the full-screen purple at the peak plus purple on every edited line.

## Pictures

None generated. The only image is Casbin's own logo file (`after3/assets/casbin.svg`, from casbin.apache.org/img/casbin.svg).

## Builder

Hallmark 2.0.0, custom route, scaffold `--custom`. Final lint after revision: **1 FAIL, 0 REFLEX, 3 WARN, 5 WAIVED** (the fifth waiver, 72, is the closed language menu measured while hidden). WARN counts now: 1110 words, 11 sections.
- FAIL 58 (175 words on one screen): the ASF incubation, copyright and trademark text in the footer, kept verbatim (legal text outranks the budget).
- WARN 58 (953 words on the page; 18-word hero paragraph) and WARN 59 (10 sections): the score sets length; the ledger and language table are real code shown as evidence.
- Waived: 1 (Inter, Keep list, counted twice: base.css and tokens.css), 78 (calm-headline section heads), 77 (the ending is the empty file).
- Fixed on the way: placeholder tokens, off-scale spacing, four weights to three, button height, wrapping nav and repo links, a missing disabled state.

## Fresh eyes

Round 1 (one critic, screenshots only). Word: **composed**. Protect: the running diff from frame 1 to 6 and the emptied file at the end.
Three changes and what I did:
1. Make frames 7 and 8 continue the file. Done: the languages section is now Alice's same call in each language, Go first and larger, stars and repos in a footnote, no row rules. The fact list became "The whole file, as it stands", with notes pinned to the lines they concern. The ledger lost its hairlines and its ACL row is marked as the starting file.
2. Repair the 5 to 6 joint. Done: the silence is halved, the gutter rule runs unbroken through the dark band behind `false`, `false` has 96 px of band below, and elided lines show as `…` with correct numbers. Declined one part: moving `false` off the rule. The crossing is the planned rule break; the collision came from the rule restarting under the `f`, and that is fixed.
3. Restore nav habits and fix the phone. Done: search (a link to the docs, where Ctrl K search works), a language list linking to the site's 16 real translations, the owl moved beside `# end of model.conf`, OpenSSF and release lines moved to the footer on the phone so the file starts on the first screen, and wrapped code lines with a hanging indent and no number. Declined: working search and a dark-mode toggle (a static concept cannot host them), and calling Go "the reference implementation" (no source for that word on the True list).

Also fixed from the critic's faults list: line numbering. Beat 3 now numbers the new RBAC file 1 to 10, with deleted lines unnumbered. Beat 6 diffs against that file. Running the answers showed the draft's deny diff was wrong: it lacked the `, allow` column on the four allow lines, which PyCasbin rejects ("invalid policy size"). The page now shows that edit.

Strip compared with the draft: the dark band fills one whole frame instead of being split across two, the annotated file replaced the fact list, and the sticker owl is gone. Phone: the file now begins on the first screen.

## Enforce answers

Run, not worked by hand: PyCasbin 1.43.0 in a scratchpad venv, with the exact model and policy text the page shows. `alice, data2, write` gives ACL False, RBAC True, deny-override False. The other seven languages were not run, and the page says so.

## Not checked or unsure

- Only PyCasbin was run; the Go, Java, Node, PHP, .NET, Rust and C++ calls are copied from each repo's README and were not executed.
- Star counts are as the site's footer showed them on 10 December 2026, not checked against GitHub.
- Adopter display names were inferred from the site's logo file names (`se` → Schneider Electric, `eth` → ETH Zürich); ambiguous ones (360, JDLT, Musma, Ontario, rSpaceX and others) were left out.
- "Hundreds of projects ... Fortune 500 ..." is the site's own claim, not verified.
- Links with redirects (docs paths) were spot-checked, not all followed. Model gallery and policy editor point at editor.casbin.org as the live nav does.
- Screen readers not tested; focus checked by CSS only. Fonts load from Google Fonts; offline, system fallbacks apply.
- No dark mode and no working on-page search (the Search link goes to the docs). The language list links to the translated home pages; the translations were not checked.
- Second round of fresh eyes not run.
