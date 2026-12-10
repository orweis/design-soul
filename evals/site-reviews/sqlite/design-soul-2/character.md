# Character ledger: SQLite home page (round 2)

Lead: one agent, headless, no subagents. Inferred run. Sources: `before/` captures (9 Dec 2026), round 1 `design-soul/captures/subject/`, and three pages fetched again on 10 Dec 2026 into `work/` (index.html, lang_select.html, fileformat2.html).

## What makes the current page feel like somebody's

SQLite's page does not have an illustrated world, a mascot or a texture. It has a temperature and a habit. The reviewer's word was "engineering plainness with dry wit". Read off the page and the pages it links to:

| # | Signature | Where it lives now | Kind |
| --- | --- | --- | --- |
| S1 | **Plainness as a refusal.** Text, underlined links, buttons in system grey, Verdana, nothing animated, nothing illustrated, no claim set larger than body text. The page would render in a 2005 browser. | Every page of sqlite.org | habit of refusal |
| S2 | **Dry wit in the owner's own sentences.** "Small. Fast. Reliable. Choose any three." (top right, every page). "SQLite competes with fopen()." (whentouse.html). The blessing in place of a licence and "paying the debt forward" (about.html). The changelog's asides. | tagline: 15px italic aside; the rest off the home page | temperature |
| S3 | **The page is a hub.** The first screen is the intro, the release and the Common Links box beside it: 26 links to documentation in a bordered sidebar. The documentation is the product's real front door. | desktop: right column beside the intro; phone: after the release | habit (index) |
| S4 | **The documentation's own drawing.** The SQL syntax diagrams (railroad diagrams drawn in Pikchr, SQLite's own diagram language) and the exact tables of fileformat2.html ("Every valid SQLite database file begins with the following 16 bytes"). This is the nearest thing SQLite has to a visual world, and it is not on the home page. | lang_*.html, fileformat2.html | world (latent) |
| S5 | **The chrome.** Feather-and-wordmark logo, the `#044a64` rounded nav band. | every page | asset (also on the equity list) |

## Verdicts

| # | Verdict | What it means here | Shows in |
| --- | --- | --- | --- |
| S1 Plainness | **Carry** | Same strength, same role. No illustration, no gradient, no glow, no motion beyond the engine answering, underlined links, Verdana kept as the reading face (it is the subject's face; the deal's "quiet text face" is Verdana). Plain is not the same as flat: the plainness is staged with exact type and a strict grid, not with fewer things. | every section; the reading face; no picture that is not the subject's own drawing |
| S2 Dry wit | **Amplify** | The tagline becomes the largest thing SQLite has ever set, in its own teal (kept from round 1, the part the reviewer liked). One more owner sentence is lifted onto the home page ("SQLite competes with fopen()."), cited to its page. The engine itself answers in the first screen, which is the dry joke made literal: the page claims nothing, it runs. | hero tagline; fopen() line in the body; the blessing at the foot |
| S3 The hub | **Carry**, restored | Round 1 moved the Common Links a screen down. `inference.md`: moving an asset off the first screen does not keep it. The index goes back beside the intro on desktop, in the first screen, all 26 links in order and nesting. | first screen at 1280 and 1440: right column |
| S4 The documentation's drawing | **Amplify** (from latent) | The real SELECT syntax diagram, as SQLite's own Pikchr SVG, carried onto the home page at a scale the docs never give it, as the body's large picture. It is real documentation, not ornament: every box is a term the visitor can follow to the syntax page. The file header's 16 bytes appear once, as type. | section 2 (the diagram); the 404/footer detail (the 16 bytes) |
| S5 The chrome | **Carry** | Logo as captured. The teal band stays the nav band, and its colour becomes the field of the tagline. | header; hero |

Nothing is retired. No retirement needs a replacement.

## What round 1 did to these

- S1 carried. S2 amplified (tagline as H1, fopen() line). S5 carried.
- S3 **weakened**: the index left the first screen on desktop. This is the reviewer's main fault and the ledger's main repair.
- S4 not seen. The page below the fold was plain sections of text and a file table: "plainer below the fold than it need be". The subject's own drawing is the material that fixes that without decoration.
- The shell was a dark rounded box set beside the headline: the split layout, with a panel imported from the category's product-page look. It is replaced by a prompt that sits on the band as a line of the page, not in a box.

## Making pictures (considered, declined)

`genimage.py` was considered for each direction. The signature is not an illustrated world; S1 is a refusal of pictures; the reviewer said "do not decorate it". A generated image here (a quill, a paper texture, a scene) would be atmosphere the owner has never used and would weaken S1. The large picture the page needed below the fold exists already, drawn by the subject's own tool (S4). Decision: no generated images. Recorded as a deliberate choice, not an omission. Condition in `character.md` ("when the signature is a world and the existing art does not fit") is not met.

## Spectacle, per direction (checked at stage 4)

The first screen needs one thing at a scale or of a kind the cohort does not have. For SQLite: the owner's joke at poster scale, in the owner's colour, with the real engine answering under it, and the whole documentation index in view beside it. No cohort site shows its full doc index and a running engine in the first screen.
