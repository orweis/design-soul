# Plan: arXiv home page concept

Builder: Hallmark 2.0.0, custom route (`direction.md`), as a build from scratch in new files with the current page as the content inventory. Hallmark's own three-direction step is Design Soul stage 4; it is not run again.

## Storyboard

| # | Question the reader has now | Answer | Evidence shown | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | Where am I? | arXiv | logo as supplied, Search, Submit, Donate, Log in | Repository Brown bar, header search field on wide screens | quiet | what is here |
| 1 | What is this and where is my field? | "Subject search and browse" (the site's own label), the intro sentence and disclaimer, the form, the eight fields as jump links | arXiv's sentence; its form; its eight groups | left rail, sticky on wide screens (the exception) | loud: the headline and the field list | the board beside it |
| 2 | Physics: which archive? | 13 archives, code first | codes, names, new / recent / search, categories | ruled index (the board) | medium, dense | next group |
| 3 | Mathematics | 1 archive with 32 categories | same | same board, the category line long | medium | |
| 4 | Computer Science | CoRR with 40 categories | same | same | medium | |
| 5 | The five smaller fields | q-bio, q-fin, stat, eess, econ | same | same | medium | the end of the taxonomy |
| 6 | Who runs this and how do I take part? | About arXiv: General information, How to Submit to arXiv, Membership & Giving, Who We Are | the four links | a row of four larger links across the board's width | medium, slower | the footer |
| 7 | Who pays for this? | "We gratefully acknowledge support from our major funders, member institutions, and all contributors." and the footer links | verbatim | footer, quiet, no middle dots | quiet | |

Adjacent rows 2 to 5 share one form on purpose: they are one table, and breaking it would break the device. Hallmark's six-to-nine sections are: bar, first screen, Physics, Mathematics, Computer Science, the five smaller fields, About, footer (eight).

Ending: the About row returns to arXiv itself (how to submit, who we are) rather than a sign-up band. No sign-up exists on the current page and none is added.

## Copy (every line)

All copy is arXiv's own. Changed lines:

| Before | After | Why |
| --- | --- | --- |
| "Subject search and browse:" (form label) | "Subject search and browse" as the page's `h1` | the page had no headline; the label is the job in the site's own words |
| (select with `title="Search in"`, no visible label) | visible label "Search in" | the select's own title made visible, since the old label became the heading |
| Footer links joined by "·" | the same links, separated by space | Hallmark Floor 10 (no middle-dot strings) |
| "(astro-ph new, recent, search)" with code in parentheses | code, then new, recent, search in their own columns | the broken code; words unchanged |
| "includes: (see detailed description): …" | "includes:" line kept; "detailed description" kept as a link at the end of the category line | same words, reordered |

Unchanged verbatim: "arXiv is a free distribution service and an open-access archive for more than 3.2 million scholarly articles in the fields of physics, mathematics, computer science, quantitative biology, quantitative finance, statistics, electrical engineering and systems science, and economics. Materials on this site are not peer-reviewed by arXiv." Every group name, archive name, code and category name. "About arXiv" and its four links. The acknowledgement sentence. Footer link texts. "(opens in new tab)" kept as visually hidden text.

Welcome: the intro sentence. Wait: none (static page, no loading state). Recovery: no error state on this page; the header search posts to arXiv's search, which owns its errors.

## Assets

| Asset | Source | Use |
| --- | --- | --- |
| `assets/arxiv-logo.svg` | downloaded from static.arxiv.org design system | bar, as supplied |
| `assets/favicon-32x32.png`, `apple-touch-icon.png` | downloaded from arxiv.org | favicon |
| IBM Plex Sans 400/500/600, IBM Plex Mono 500/600 | Google Fonts (arXiv self-hosts the same family) | text, codes |
| Generated images | none | none |

No picture slots. No generated imagery: the page is an index, and any picture would fail the deletion test.

## States and ordinary places

- Links: default, hover (underline), focus-visible (2px ring), visited (arXiv's Visited Purple #7b2fbe, design-system token), active.
- Form controls: select, three buttons, header search input: default, hover, focus, active, disabled styles.
- The footer goes quiet by design. The ordinary place named in advance for the read-back is **the Economics row**, the smallest archive at the end of the board: its code must hold the same column and weight as hep-th's.
- 404, share card: out of scope for a single-page concept; title, description and favicon are set.
- Print: the board prints as a list (no sticky rail).

## Motion

None. No reveal. The sticky rail is position, not motion.

## Wiring kept

- Header search: `GET https://arxiv.org/search` with `query`, `searchtype=all`, `source=header`.
- Subject form: `GET /multi` with `group`; "Search" goes to the selected option's `data-url`; "Catchup" switches the action to `/catchup`; "Form Interface" submits `name="/form"`. The original inline script is carried over unchanged in behaviour. Relative URLs are made absolute to arxiv.org so the file works from disk.
- Every archive, category, new, recent, search and detailed-description link, with the original `id`s and `aria-labelledby` pairs.
