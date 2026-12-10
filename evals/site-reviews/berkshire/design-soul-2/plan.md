# Plan (round 2)

## Storyboard

| # | Question | Answer | Evidence | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Is this the official page? | The name, the address, "Official Home Page" | the owner's masthead | centred masthead, two sizes of bold capitals | the only loud thing, and only by size | where is my document? |
| 2 | Where is my document? | Sixteen links in the owner's order | the owner's list and five dates | two columns of bullets at 700 px and wider, in the owner's pairing; one column below | medium, even | anything else? |
| 3 | Anything else? | A subsidiary's ad | the GEICO gif and lines | centred between rules | quiet | can I contact them? |
| 4 | Can I contact them? | Write to the address; no direct response | the owner's comment line | flush-left paragraph | quiet | (end) |
| 5 | Ending | Legal Disclaimer, copyright 1977-2026 | the owner's footer | flush left | quiet | — |

Every row is the owner's. Nothing added, nothing removed, order unchanged. The ending is the owner's own: the comment line returns to the address in the masthead, which is the page's idea.

## Copy

No line is written. Every word is carried verbatim from `../before/before-text.txt` and `../design-soul/captures/raw/home.html`, including the straight apostrophes and "Berkshire Hathaway.(including". Changed copy: none.

## Assets

| Asset | Source |
| --- | --- |
| `assets/geicoimg.gif` (75 x 15) | captured from the live site (round 1, `../design-soul/captures/raw/geicoimg.gif`) |
| `assets/favicon.svg` | proposed, drawn as text from the wordmark's own "B" construction (navy bold serif B); the live site serves none (`/favicon.ico` 404). Needs owner approval. |
| Generated images | none in the concept. `directions/C/stack.jpg` exists only in the refused sketch. |

## States and ordinary places

- Visited links: red, as the owner set; now passes AA.
- Focus: 2 px navy outline, offset, on every link.
- 404: `after2/404.html`, masthead + owner's sentence + "Official Home Page" as the way back.
- Print: one sheet, the rules and list as on screen, link targets printed after each title.
- Favicon: proposed.
- No share card: the live page has none and no description; writing one would be new copy.

## Motion

None.

## Builder

Restraint (`builders.md`): the lightest depth that settles the listed changes, in the project's own system. The project's own system is the owner's HTML; I rebuild it as semantic HTML with one stylesheet and every colour and face as a token, and run Hallmark's `sloplint --render` as the outside check, with overrides recorded in the stamp.
