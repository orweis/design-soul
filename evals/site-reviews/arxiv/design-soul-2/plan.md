# Plan

Builder: Hallmark 2.0.0, custom route (bespoke page for a real brand from a live URL, no source; built in new files and delivered as an unofficial concept). `copy: verbatim` for the owner's taxonomy (builders.md precedence table).

## Storyboard

| # | Question now | Answer | Evidence | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Where am I? | arXiv | logo, Repository Brown bar, Search / Submit / Donate / Log in | bar | quiet | — |
| 2 | What is this, and what is new? | arXiv's sentence and peer-review line; the latest announcement and its size in every archive | intro sentence verbatim; twenty counts from /list/<code>/new for Wednesday, 9 December 2026; their sum | full-bleed red field, date at display size, 5 by 4 ledger of code tiles linking to each new listing | loud | "my code is there; what else is in it?" |
| 3 | I want a field, not an archive | subject search and Catchup | the existing form and script | a white band, one row: select, three buttons, field jump list | quiet | the index |
| 4 | What does each archive contain? | the whole taxonomy | every group, archive, category, link | ruled index, field name in a left column, rows of code, name, new (count) / recent / search, categories beneath | medium, reading pace | About |
| 5 | Who runs this? | About arXiv list | four links | two-column list | quiet | footer |
| 6 | End | acknowledgement and footer links | verbatim | footer, goes quiet | quiet | — |

The ending returns to the idea in one line: the footer's last line gives the source and date of the counts ("Counts from each archive's new listing for Wednesday, 9 December 2026."), which is the honest edge of the snapshot.

## Copy (new or changed lines only)

- h1: "New listings for Wednesday, 9 December 2026" (arXiv's listing phrase, "Showing new listings for …", shortened by one word).
- sentence: "2,085 new submissions across twenty archives." (sum of found counts; listed for the owner)
- tile label for screen readers: "<code>: <n> new submissions"
- index row: "new" becomes "new 109" visually; accessible name "new, 109 submissions" via aria-label retaining the code.
- footer source line: "Counts from each archive's new listing for Wednesday, 9 December 2026."
- 404 page: "No archive has that address. Every archive, by its code:" then the twenty codes.
- "Catchup" link in the day sentence goes to https://arxiv.org/catchup (the form button stays too).

## Images
None. Logo SVG, favicon and touch icon as captured. Generated: none (character.md).

## States and ordinary places
404 (`after2/404.html`), focus on red (white 2px ring), visited links on white (Visited Purple), selection colour (red on white), print (red field prints as ruled list, no fill), no-JS (everything visible; only Search button needs JS, carried from live page), long label (eess name wraps), favicon as captured.

## Motion
None.
