# Character ledger: OpenFGA (round 2)

Read from `before/` (captured 9 December 2026), the round 1 captures of the docs, the site stylesheet facts recorded in round 1 `intake.md`, and the reviewer's note on round 1. Equity audit: round 1 `design-soul/field.md`, still valid. This ledger adds what that audit could not hold: the parts that are not discrete assets.

## What makes the current page feel like somebody's

Looked at the 1440 fold, the full page and the 390 fold, in that order, before rereading round 1.

1. **A world: the field of dots joined by links.** Twelve rows by ten columns of round dots on the slate ground, some neighbours fused into pills, some joined by diagonal strokes, a few drawn as tear-drops where a link has started and stopped. It is redrawn at random on every load (two captures, two patterns). It is the only picture on the page above the fold and it occupies half of it. It literally draws the product: objects (dots) joined by relations (links). The icon and favicon are the same drawing at 24 px. **No cohort site has anything like it** (Permit: a dog; Cerbos: a mascot; Okta: illustrated people; OPA: code; Casbin: gradient; Keycloak: polygons).
2. **A temperature: a dark, quiet engineering room lit by one gradient.** Slate `#272b33`, thin vertical hairlines of a column grid visible on the ground, white Space Grotesk set large, and colour arriving only as the green `#79ed83` to cyan `#20f1f5` ramp: across the dot field (left green, right cyan), on the Ask AI button, on the 2 px rule across the top of the window. The makers clearly chose the ramp; it is not a theme default.
3. **A habit: generative and a little unfinished.** The field is made by a program and is never the same twice; the dots are not tidy. The "drop" shapes look like links caught mid-draw. It is a page that shows a process, not a composition.

Not signature, but kept equity (from round 1's audit, unchanged): the wordmark `OpenFGA™` as captured; the dot icon; Space Grotesk for heads; the nav order; Quick start and the Docker snippet; the 21 adopter logos; CNCF and Linux Foundation lines; the legal sentence.

## Verdicts

| Signature | Verdict | How, and where it shows |
| --- | --- | --- |
| The field of dots joined by links | **Amplify** | It becomes the whole first screen, edge to edge, at 1440 and at 390 (the current site drops it entirely on the phone: the 390 fold shows no dot at all). It stops being random in one respect only: some of the dots are real objects from the docs (`user:anne`, `team:product`, `folder:planning`, `document:new-roadmap` and others), and the links between them are the docs' real relationship tuples, labelled with their relation. The rest of the field stays generative and unlabelled, so the page still changes on every visit. A check is shown as a path lighting through the field. Down the page the field returns, at smaller scale, in three ordinary places (the quick-start section's model, the section seams, the footer and the 404). |
| Dark room lit by the green-to-cyan ramp | **Carry** | Slate ground for the first screen, the model section and the footer; the ramp kept as the colour of the dots (left to right, each dot a solid colour stepped along the ramp, as the original does) and of the top rule. One section steps to a lighter slate to set the logos, as the current page does. No new light page. |
| Generative, never the same twice | **Carry** | The unlabelled field is drawn by a small script with a fresh seed each load. With scripting off, a fixed field rendered into the HTML shows instead. Reduced motion: the field is drawn whole and still. |

Nothing is retired. Round 1 retired the field and the dark ground and named "the product's own data" as the replacement; the reviewer judged that a code panel is truth, not character, and that the page lost its memory. This round puts the data inside the world instead of in place of it.

## Spectacle

The first screen's spectacle: **the relationship graph at full frame, made of real tuples, alive.** No cohort site's first screen is a picture of its own data model. The category default for round 2 (a real authorization decision in a panel, used by five sites in round 1) is avoided as a panel: the check exists, but as a lit path through the world, never as a card beside a headline.

## The category's obvious demonstration

An allow/deny answer in a panel is the batch's default. It may appear lower on the page; here it appears as the path, and as one line of JSON set inside the field near the object it concerns, at a size smaller than the graph.

## Making pictures (decision)

The signature is a world, so `character.md` asks whether to extend it with generated pictures. The world here is not painted art; it is drawn by code from data, and code can draw it at any frame size, with the real tuples, which an image model cannot do truthfully (a generated graph would show invented nodes and links that look like data). Decision: the hero field is drawn, not generated. One generated image was tried in sketch C as atmosphere (the field receding to a horizon) to test the instruction honestly; see `directions/C/note.md` and the intent card for whether it was kept.
