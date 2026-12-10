# OpenFGA home page: summary (round 3)

Status: one round of fresh eyes run (verdict: composed), revised once. Draft captures kept in `design-soul-3/draft/`.

## Idea

Every answer is a path through relationships → the page is one check, walked from `user:anne` to `document:roadmap`, ending in `allowed: true`.

Rules
- Shape: the edge, a 2px line ending in a round node; the page hangs from one vertical spine, headings sit on nodes.
- Behaviour: things connect; facts are written user, relation, object; links end in an edge arrow.
- Limit: Space Grotesk and JetBrains Mono; no cards, icons, gradients, shadows or third-party logo images.
- Signal: green #79ED83 means allowed / go; coral only for `allowed: false` / no path (user:bob, twice).
- Voice: plain questions and answers, the way a check speaks.
- Break: the peak, where green becomes the whole ground and the answer is set at ~200px.

## Story

1. Once, every app has to answer the same question: can this user do this to this thing?
2. Every day the answer is scattered through application code.
3. Until you write it down once, as a model anyone on the team can read.
4. Because of that, each fact is one tuple, and the question becomes a path you can walk.
5. Until finally the check walks from Anne to the roadmap and answers `allowed: true`, from whichever language you call it.
6. Ever since, teams run it in the open, and the question is yours to ask with one command.

Turn: the lattice returns full width with the path from user:anne through team:product to document:roadmap drawn and labelled (strip frames 3 to 4). Peak: green ground, `allowed: true` (frames 4 to 5); it is also the page's silent screen, since revision 1 cut the separate silent sentence. Ending: the opening grid, labelled the same, now answered: anne's path lit to the roadmap and bob's stopping in coral, beside the Docker command.

## Kept, cut, merged

Kept: logo files (real SVGs), the dot lattice (amplified into the page's one drawing, in three states), brand green (as the signal), dark slate ground, Space Grotesk, Quick start + Join us on GitHub in the first screen, nav links, star count (dated), community links, every feature claim in the owner's words, adopter names, ReBAC resources, the Docker one-liner with copy, the Linux Foundation legal line verbatim.

Cut or replaced: the empty fake terminal (replaced by the real request and response set as text); the icon-card feature grid (each claim placed at the step of the check it belongs to); the sliding grey logo belt (a ruled wall of names in type); the green-to-cyan gradient (decoration); Ask AI (a widget the concept cannot run; Docs link instead). Merged: Adopted by, Built in the open, CNCF, Get involved and ReBAC resources into one open-source beat.

## Pictures

Three SVG lattices drawn in code (unanswered, the check's path, answered) (`after3/assets/lattice-*.svg`, inlined), extending the site's own dot-and-path artwork. No generated pictures.

## Builder

Hallmark 2.0.0, custom route (scaffolded tokens and base). Lint first run 18 FAIL / 15 REFLEX / 4 WARN / 3 NOTE; after revision 0 FAIL, 5 REFLEX, 2 WARN, 3 NOTE. Overrides: 80 drawn illustration (the subject's own artwork is a code-drawn lattice); 77 thin sections (the silent beat is planned; the call section is evidence); 79 space under the hero (planned emptiness); 26b no disabled styles (no disabled controls); 49b link wraps at 320px; WARN 19 "All rights reserved" (legal text, verbatim); F1 straight quotes (inside JSON); NOTE 58 words (owner's sentences kept). Waived in the stamp: "near-black with one neon accent" and mono labels (Keep list / material).

## Fresh eyes

Round 1 verdict: **composed**. Protect: the turn and peak (lit path landing on the green `allowed: true`). Three changes, all made:
1. Make the ending the answer: the closing grid is now the opening grid with anne's path lit and labelled through team:product to document:roadmap, plus user:bob's coral path that stops ("no path"). The hero nodes are labelled user:anne and document:roadmap, and the random stubs are gone.
2. Cut the generic interlude: the centred "Does user U…" sentence and its empty bands are gone; the check drawing follows the tuple table and the spine runs unbroken through it.
3. Compress the open-source beat: one link list under the paragraph, adopters as an unruled run of `org:` tokens beside it, the gap before the ending removed. Page 8.9 → 7.3 screens (18% shorter, not the third asked: going further would have meant shrinking the turn or the peak, which the critic asked to protect).

Faults also fixed: Copy button now inside the ruled command block; path labels placed on their segments; the decisive step "editor implies viewer" set heavier; star count in the body face; no dot bullets in the buttons; phone nav shows Docs, API, Project, Blog, GitHub, Twitter and CNCF Slack with one left edge; phone grids fit the screen; Quick start now jumps to the command.

Declined, with reasons: adopter logo images (pictures.md: a belt of other companies' logos is refused; the names stay, in type); Ask AI (a site widget the concept cannot run); the big OpenFGA wordmark as headline (the logo stays in nav and footer; the first screen's words go to the question, which the critic named as the idea).

## Not checked

- The check API request/response shape was written from knowledge of the OpenFGA API, not re-read this session; the response is shown abridged as `{"allowed": true}`.
- The example model and tuples are illustrations in valid DSL syntax, not validated with the FGA CLI.
- Star count 6,267 read from the live nav on 10 Dec 2026.
- Contrast checked by the Hallmark render lint only; no screen reader pass; the page has no motion beyond hover transitions (base.css handles reduced motion).
- Clipboard copy not tested by hand.
