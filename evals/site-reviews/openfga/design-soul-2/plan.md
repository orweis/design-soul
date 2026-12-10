# Plan: OpenFGA home page (round 2)

Builder: Hallmark 2.0.0, custom route (bespoke concept agreed in the trial brief); Design Soul's stage 4 is its "three directions" step. No theme dealt. Built from scratch in `after2/` with the live page as the content inventory (no source; live URL only). Hallmark's two reviews run in-thread (no subagent) and are labelled so.

## Storyboard

| # | Question the reader has now | Answer | Evidence shown | Form | Volume | Leaves open |
|---|---|---|---|---|---|---|
| 1 | What is this? | OpenFGA, Fine-Grained Authorization; the owner's sentence; Quick start | The field: 8 docs objects, 6 docs tuples, one check path; the rest generative | Full-bleed scene with type inside (stage the world) | Loud | "What are those labels?" |
| 2 | How do I try it? | Owner's Quick Start, verbatim | Docker snippet with copy; owner's terminal recording | Text column and recording | Medium | "What would I write first?" |
| 3 | What were the labelled dots? | The tuples behind the hero, written as the docs write them | `type folder` / `type document` model lines and the six tuple objects, each with a small dot-link-dot; the docs' sentence on the check | A ledger of tuples beside the model (rows) | Medium, slows to read | "Who uses this?" |
| 4 | Who uses it? | Adopted by teams at | 21 logos as served | Logo grid on lighter slate, no marquee | Quiet | "What else does it do?" |
| 5 | What else? | Owner's Features, all six blocks verbatim (Model any authorization system; Works with your code; Blazing fast; Built in the open; CNCF Incubation Project; Get Involved) | Owner's text and links | Two-column rows with large heads, a three-dot seam between | Quiet, long | "Where do I learn more?" |
| 6 | Where next? | Owner's ReBAC resources line and three links | Three links | Text set in the sky of the generated horizon: the field continues | Medium (the close returns to the world) | footer |
| 7 | Footer | Owner's footer | Social links, legal sentence verbatim, icon | One row | Quiet | |

Adjacent rows differ in form. The ending returns to the idea (the field to the horizon) and is the owner's own last section.

## Copy (all owner's unless marked new)

- Hero: wordmark "OpenFGA™" (captured SVG), h1 "Fine-Grained Authorization", sentence verbatim, Quick start, Join us on GitHub.
- Hero field caption (new, built from the docs): "check user:anne viewer document:new-roadmap" and `{"allowed": true}`; link "Tuples from the docs" to the Configuration Language page. Pause control: "Pause the field" / "Play the field" (new, functional).
- Section 2: "Quick Start" as the h2 (the owner's label promoted to a heading, since Hallmark bans eyebrows), "Trying OpenFGA is as easy as..." and the rest verbatim.
- Section 3 (new section, docs' words): h2 "The field, written down" (new). Lead: "OpenFGA’s Configuration Language builds a representation of a system’s authorization model..." (docs, first sentence). Model lines from the docs (`type user`, `type folder` with `define viewer: [user, folder#viewer]`, `type document` with `define parent_folder: [folder]` and `define viewer: [user] or viewer from parent_folder`). Tuples verbatim. Closing line from docs: "Referencing relations on related objects defines transitive implied relationship." Link "Configuration Language".
- Section 4: "Adopted by teams at" (owner's label, sentence case as a heading).
- Section 5: "Features" as h2; six blocks verbatim, links kept; "Learn how to get involved" without the glued arrow.
- Section 6: verbatim line and three links, arrows dropped (Hallmark 63). Caption under the picture (new): "Illustration generated for this concept from the openfga.dev pattern."
- 404 (new): "Page not found" / "No relationship tuple leads to this page." / link Home.

## Assets

| Asset | Source |
|---|---|
| `openfga_logo.svg` lockup | captured from openfga.dev (nav) |
| `wordmark-light.svg` | captured wordmark, fill set to the page ink |
| `adopters/*.svg` (21) | captured, unchanged |
| `terminal.mp4`, `terminal-poster.png` | captured from openfga.dev, unchanged |
| `field.js` | new: draws the field; tuples quoted from the docs |
| `field-static.svg` | new: a still of the field written from `field.js`, for no-script |
| `field-horizon.webp` (+768) | **generated** with genimage.py, illustrative, needs owner approval |

## States and ordinary places
Copy button: idle, hover, focus, copied (it really copies). Pause control: playing, paused, focus. 404 page with a field and no path. Favicon: the captured icon. Selection colour: green on slate. Footer: the icon, the legal sentence. Reduced motion, no script, 200% text, 320 px.

## Motion
One authored moment (the field forming and the path pulse). Everything else still.
