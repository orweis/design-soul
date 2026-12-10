# OpenFGA home page: summary (round 3)

Status: **draft**. Fresh eyes: not run, packet ready (`design-soul-3/critique/`).

## Idea

Every answer is a path through relationships → the page is one check, walked from `user:anne` to `document:roadmap`, ending in `allowed: true`.

Rules
- Shape: the edge, a 2px line ending in a round node; the page hangs from one vertical spine, headings sit on nodes.
- Behaviour: things connect; facts are written user, relation, object; links end in an edge arrow.
- Limit: Space Grotesk and JetBrains Mono; no cards, icons, gradients, shadows or third-party logo images.
- Signal: green #79ED83 means allowed / go; coral appears once for `allowed: false`.
- Voice: plain questions and answers, the way a check speaks.
- Break: the peak, where green becomes the whole ground and the answer is set at ~200px.

## Story

1. Once, every app has to answer the same question: can this user do this to this thing?
2. Every day the answer is scattered through application code.
3. Until you write it down once, as a model anyone on the team can read.
4. Because of that, each fact is one tuple, and the question becomes a path you can walk.
5. Until finally the check walks from Anne to the roadmap and answers `allowed: true`, from whichever language you call it.
6. Ever since, teams run it in the open, and the question is yours to ask with one command.

Turn: beat 6, the lattice from the first screen returns full width with the path drawn through it (strip frame 4). Peak: beat 7, green ground, `allowed: true` (frames 5 to 6). Silent beat: beat 5, "Does user U have relation R with object O?". Ending: the same lattice as the first screen, now fully joined, beside the Docker command.

## Kept, cut, merged

Kept: logo files (real SVGs), the dot lattice (amplified into the page's one drawing, in three states), brand green (as the signal), dark slate ground, Space Grotesk, Quick start + Join us on GitHub in the first screen, nav links, star count (dated), community links, every feature claim in the owner's words, adopter names, ReBAC resources, the Docker one-liner with copy, the Linux Foundation legal line verbatim.

Cut or replaced: the empty fake terminal (replaced by the real request and response set as text); the icon-card feature grid (each claim placed at the step of the check it belongs to); the sliding grey logo belt (a ruled wall of names in type); the green-to-cyan gradient (decoration); Ask AI (a widget the concept cannot run; Docs link instead). Merged: Adopted by, Built in the open, CNCF, Get involved and ReBAC resources into one open-source beat.

## Pictures

Three SVG lattices drawn in code (`after3/assets/lattice-*.svg`, inlined), extending the site's own dot-and-path artwork. No generated pictures.

## Builder

Hallmark 2.0.0, custom route (scaffolded tokens and base). Lint first run 18 FAIL / 15 REFLEX / 4 WARN / 3 NOTE; final 0 FAIL, 6 REFLEX, 2 WARN, 3 NOTE. Overrides: 80 drawn illustration (the subject's own artwork is a code-drawn lattice); 77 thin sections (the silent beat is planned; the call section is evidence); 79 space under the hero (planned emptiness); 26b no disabled styles (no disabled controls); 49b link wraps at 320px; WARN 19 "All rights reserved" (legal text, verbatim); F1 straight quotes (inside JSON); NOTE 58 words (owner's sentences kept). Waived in the stamp: "near-black with one neon accent" and mono labels (Keep list / material).

## Fresh eyes

Not run, packet ready. Self-check (not evidence) in the score: the open-source beat (frames 7 to 8) is where the idea is weakest; frames 2 and 3 are close in register; the phone header takes three rows.

## Not checked

- The check API request/response shape was written from knowledge of the OpenFGA API, not re-read this session; the response is shown abridged as `{"allowed": true}`.
- The example model and tuples are illustrations in valid DSL syntax, not validated with the FGA CLI.
- Star count 6,267 read from the live nav on 10 Dec 2026.
- Contrast checked by the Hallmark render lint only; no screen reader pass; the page has no motion beyond hover transitions (base.css handles reduced motion).
- Clipboard copy not tested by hand.
