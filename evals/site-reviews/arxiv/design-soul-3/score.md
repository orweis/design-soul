# Score: arXiv home page (arxiv.org)

Kind of page: list (a directory of archives), with a restraint brief: the density and the bare-link character stay
Copy: fixed as the owner wrote it. Reordered and set, not rewritten. Two short lines added, both from arXiv's own help pages (the announcement schedule and the founding sentence), quoted as found.

## 1. Look

Captured with `look.js` on the live page: `design-soul-3/before-*`. 1.8 screens, two sections by the readings. The squint is one grey mass of blue links on white under a black bar. Type sizes 13/14/22. 112 characters a line. The right half of the first screen is empty (the source has a "special message column" there, unused today).

### Material (ten facts, no adjectives)

1. arXiv is a free distribution service and open-access archive for more than 3.2 million scholarly articles (home page).
2. Eight subject groups, twenty archives and 146 subject categories are linked from the home page (counted from the page source).
3. Every archive has a short code that is part of how researchers name their field: astro-ph, hep-th, cond-mat, math, cs, q-bio, eess.
4. Every archive has the same three doors: new, recent, search.
5. Every subject category has a code of its own under its archive: cs.LG, math.AG, astro-ph.GA (in each link's address on the page).
6. Every paper has an identifier of the form arXiv:YYMM.NNNNN with a version (v1, v2), and the PDF carries a side stamp: "arXiv:0706.0001v1 [q-bio.CB] 1 Jun 2007" (help page, arXiv identifier).
7. New submissions are announced Sunday to Thursday at 20:00 US Eastern; no announcements Friday or Saturday; the cut-off is 14:00 Eastern (help page, availability).
8. "Materials on this site are not peer-reviewed by arXiv." Submissions are moderated by volunteer subject moderators (home page; about page).
9. Founded by Paul Ginsparg in 1991; after decades at Cornell, established as an independent nonprofit in 2026 (about page).
10. There are no fees for submission; it is funded by Simons Foundation International, member institutions and donors (about page).

Native object: the archive code (hep-th), and under it the category code (cs.LG). People say "I read hep-th every evening", "it's on cs.LG".
Its states: new (tonight's announcement), recent (the last few announcements), search (everything ever).
The sentence only they say: "Materials on this site are not peer-reviewed by arXiv." And the button nobody else has: "Catchup".

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The whole directory on one page, every archive and category one click away, no menus | carry: every link kept, at no less prominence |
| Density: the page fits in two screens | carry, with a cost: listing categories by code adds height (about 3.5 screens). Accepted because the codes make the list scannable; recorded |
| The archive codes in bold (astro-ph, hep-th) | amplify: they become the column every row hangs from |
| The three doors "new, recent, search" after every archive | carry, in the same order; "new" gains the one signal colour |
| Blue underlined-able links | carry: links stay blue |
| The logo, grey letters with the red X, on the dark bar | carry: real file `assets/arxiv-logo.svg` from static.arxiv.org |
| The dark header with Search, Submit, Donate, Log in | carry |
| The tagline with "not peer-reviewed by arXiv" | carry, verbatim, made the first thing read |
| Subject search and browse form: select, Search, Form Interface, Catchup | carry, all three buttons, same labels |
| The empty right half of the first screen (a reserved message column) | amplify: it holds the one exception, the announcement clock |
| About arXiv links; funders acknowledgement; footer links incl. Operational Status | carry |
| Plainness: no pictures, no cards, no marketing | carry: no pictures, no boxes |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| "more than 3.2 million scholarly articles", the whole tagline | arxiv.org home | 2026-12-10 |
| The 8 groups, 20 archives, their names, codes and links; 146 categories with codes | arxiv.org home page source | 2026-12-10 |
| Announcements Sunday to Thursday 20:00 ET; none Friday or Saturday; submissions received by 14:00 ET are in that evening's announcement (Mon to Thu; Thu 14:00 to Fri 14:00 goes out Sunday) | info.arxiv.org/help/availability.html | 2026-12-10 |
| Holidays listed there: 2026-12-25, 2027-01-01, 2027-01-18, 2027-02-15, 2027-05-31, 2027-06-18, 2027-07-05, 2027-09-06, 2027-10-11, 2027-11-11, 2027-11-25, 2027-12-24, 2027-12-31 | same | 2026-12-10 |
| "arXiv was founded by Paul Ginsparg in 1991 and, after decades of being hosted at Cornell University, was established as an independent nonprofit organization in 2026." | info.arxiv.org/about | 2026-12-10 |
| "We gratefully acknowledge support from our major funders, member institutions, and all contributors." | arxiv.org home | 2026-12-10 |

Nothing else appears as fact. No counts of today's papers (would need a live feed).

## 2. The idea

The one fact true here and of no rival: researchers name their field by arXiv's codes (hep-th, cs.LG). bioRxiv, SSRN and journals have subject lists; none has a code a physicist would put in an email subject line.

| Candidate (truth → what the page does) | Kind | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. Fields are known by their codes → every row hangs from its code, like the stamp in a paper's margin | layout + material | "It's arXiv's index set like a catalogue: the codes run down the left, each field's name and its doors hang off them." | No: bioRxiv has no codes; a journal list has no "new / recent / search" | 9 (table yes, button yes, quotation the tagline, number the codes and the clock, empty state an archive with no categories is a single line, picture none needed, section break the code column pauses, footer the margin ends on 1991, phone code sits above name, last screen yes) |
| B. Papers arrive in batches at 20:00 → the page is tonight's edition | behaviour | "It's a newspaper front page for tonight's papers." | Partly: any daily feed | 5 (fails at the middle: without live counts the rows are just names; fails table, empty state, phone) |
| C. Every paper is stamped sideways with id, category and date → the page is a stack of stamps | material | "Each field is printed like the side stamp on an arXiv PDF." | No | 6 (decorative: the stamp turned 90 degrees is unreadable as navigation; literal) |

Two-frame sketches made for: A and B (`sketches/a-codes-frame1.png`, `-frame2.png`, `sketches/b-edition-frame1.png`, `-frame2.png`). Middle frame is Computer Science, 40 categories.
Chosen, and what it did with the middle frame: A. In the middle frame the 40 CS categories became a scannable table of codes and names (AI, CL, CV, LG), which the source never showed although the codes are in its links. B's middle frame went flat: a paragraph of names with nothing the edition idea could add without inventing counts. B's one true part, the 20:00 schedule, becomes A's exception.

## 3. The rules

- Shape: the code margin. One right-aligned column of codes; everything hangs to its right from one line. No boxes, no rules between rows.
- Behaviour: every archive offers the same three doors, in the same order: new, recent, search. Every category shows its code before its name.
- Limit: IBM Plex Sans and IBM Plex Mono only (arXiv's own design-system face; mono only for codes and times). Ink, white, link blue, one red. No pictures, cards, icons, gradients, tracked capitals, or dividers where space already separates.
- Signal (colour and its one meaning): arXiv red (from the logo's X, #aa142d) means "new": the "new" door and the next announcement. Nothing else is red.
- Voice, with one sentence in it: arXiv's own, plain and procedural, in the present tense. "New submissions are announced Sunday through Thursday at 20:00 Eastern."
- The one place the rules break: the announcement clock in the first screen's right column. The only thing outside the code margin, the only large numerals, the only red filled shape.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | Tagline in the content column, the form beneath it; the code margin starts with the first group directly below; the clock sits in the reserved right column |
| Section headings | Group names (Physics, Mathematics…) sit in the content column on the hang line; the code margin is left empty beside them, so the margin pauses at every group. (First build put the archive count there; cut after the lint read it as an eyebrow and the "1 archive" repeats said nothing.) |
| Break between sections | Space only: the gap between groups is about six times the gap between rows; the code margin is empty in the gap |
| List or table row | code (mono, right-aligned) / archive name / new recent search; categories beneath as code + name in four columns |
| Buttons and links | The doors are text links; "new" red, others blue; focus ring visible; form buttons set in Plex as plain bordered buttons (the only borders, the form needs them) |
| Numbers and data | Codes and times in mono; the clock's time large |
| Pictures | None. The page has none today; the codes are the picture |
| Quotations and proof | The tagline is the only proof, verbatim; funders sentence verbatim |
| Footer | The margin ends with "1991": the founding sentence quoted; footer links, then the unofficial line |
| Phone layout | Code sits above the name on its own line (still mono); categories wrap inline as code+name pairs; clock moves below the form, compact |
| Last screen | About arXiv links, the founding sentence answering the 3.2 million at the top, funders, footer |

## 4. The score (list page)

### The row

Archive row, desktop:
- Left, in the margin (168px, right-aligned to the hang line): the archive code, IBM Plex Mono 600, 16px, ink. The eye lands here first when scanning.
- Right of the hang line (28px gap): archive name, Plex Sans 500, 17px, link (ink, blue underline on hover? no: blue, as the source); then the doors new / recent / search, 14px, "new" red 600.
- Beneath (6px): if the archive has categories, a four-column list: category code (mono 12.5px, muted) then name (Plex 14px blue). Row gap inside lists 4px. The "detailed description" link carried as "includes (see detailed description):" in muted 13px before the list.
- Gap to the next row: 14px for single-line archives, 22px after a row with categories. Gap inside a unit 4 to 6px. Gap between groups 88px.

Largest: archive name. Smallest: category codes. Where the eye lands: the code column.

### The groups

Eight groups, in the source's order (it is arXiv's order of age and size, and regulars navigate by position). Each group: name 26px Plex 600 in the content column, the margin empty beside it. Physics is dense (13 short rows), Mathematics and Computer Science are tall (one archive, a big table of categories), the last five are short. That variation is the tempo; nothing is added to make it.

### The opening

Header bar as found. Then: tagline at 21px in the content column, 60ch; the form below it on one line. Right column: the clock. Physics starts within the first screen, so real entries are visible at once.

### The one exception

The announcement clock. Large mono "20:00" with "ET" small; above it "Next announcement"; below, the weekday and date computed in the browser from the published schedule and holiday list, the time until it, and the cut-off line. A seven-day strip S M T W T F S where the five announcement days are ink and Friday, Saturday are struck through. Red marks only the next announcement. Without scripting it reads "Sunday to Thursday, 20:00 ET" and the strip.

### The ends

Top: the dark bar and "more than 3.2 million scholarly articles … not peer-reviewed by arXiv."
Bottom: About arXiv (four links) in the same row anatomy; then the founding sentence with "1991" in the code margin where a code would be — the page closes on where the 3.2 million began. Funders sentence; footer links; unofficial line.

First frame and last frame, as a pair: "more than 3.2 million scholarly articles" / "founded by Paul Ginsparg in 1991".

### Space

Grid: container 1312px max, gutter 64. Lines: (1) left gutter, (2) the hang line at 196px (code margin 168 + gap 28), (3) the clock's left edge at about 64% of the width.
Distance tiers: inside a unit 4-6px / between rows 14-22px / between groups 88px (about 6x and 4x).
Type stance: one size for running content (14-17px) with weight and mono doing the work, plus the clock's numerals at 64px as the single exception. Group names 26px.
First screen: figure is the clock numerals (by contrast) with the tagline second and the Physics rows third. Emptiness: the band to the right of the tagline above and below the clock, and the space around the Physics heading.

### Pictures

None. The page has no pictures today and the idea needs none. `pictures.md` not read for that reason.


## Revision 1 (after fresh eyes round 1: "stack") — score changes made before the build

1. Catalogue to about three frames, with rhythm.
   - Container widened to 1440 max with 48px gutters, margin narrowed to 120px plus 24px gap. The four category columns now span the whole content width, so names wrap less.
   - In Physics, the nine one-line archives (gr-qc, hep-ex, hep-lat, hep-ph, hep-th, math-ph, nucl-ex, nucl-th, quant-ph) are set as one compact block in two columns with tight leading. They stay in source order relative to each other. The four archives with categories (astro-ph, cond-mat, nlin, physics) keep their source order around the block. Order change: nlin now comes after the block, not between math-ph and nucl-ex. Recorded as a Keep cost.
   - Single-archive groups (Mathematics to Economics) merge the group head and the archive row. The code sits in the margin on the head's line, and the head carries the doors. Where the archive name differs, it stays as a link (Computing Research Repository (CoRR)). The margin now holds codes at group heads too.
   - Group gaps scale with size: 72px before the three large groups, 48px before the short ones.
2. The ending answers the opening.
   - A closing band, "The week at arXiv", runs full content width in the same mono and red. It draws the cycle as seven day columns: deadline 14:00 ET Monday to Friday, announcement 20:00 ET Sunday to Thursday, Friday and Saturday struck through. The last announcement is marked and the next one is in red.
   - "1991" stays in the margin above it. The page ends on the clock it opened with. True list: the schedule as read; nothing new.
3. One shape of emptiness in the first screen.
   - The opening uses the same four-column grid as the category lists. The tagline and form take columns 1 to 3, and the clock takes column 4, so the clock's left edge is the fourth category column's edge all the way down.
   - The band above Physics is closed from about 100px to 40px.
   - Phone: the deadline sentence is restored, and the date sits on its own line without breaking.

Protected: the clock (size, red 20:00, the time left, the struck Friday and Saturday). It is not boxed, not shrunk on desktop, and not moved below the search.

Declined:
- "detailed description" on Physics. The source has no such link for the Physics archives; adding one would invent a link target.
- A phone header with icons. The four links fit at 390, the Keep list carries them, and an icon menu would hide Submit and Donate.

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| 1 | Two masses of near-equal weight: tagline block and clock; the code margin reads as a dark notch column at left. Physics in the fold | 4.4 screens, one texture; frame 1 different (clock); CS frame densest; last frame thin | Categories switched from a grid (ragged rows) to flowing columns; Catchup no longer wraps; the "in 14 h" line on its own line |
| 2 | Same; on the phone the clock pushed Physics below 1.5 screens | — | Phone clock made compact (34px, note hidden, link kept) |
| 3 | Eight type sizes on the first screen (13 to 17 in 1px steps) | — | Collapsed to six: 13, 15, 17, 20, 26, 68 |
| 4 (after lint) | Same figure; consolidation 0.20, largest quiet 0.14 (the space is a band right of the tagline and around the Physics head, not one region) | density range 0.14: one texture, as a directory should be; the exception lives only in frame 1 | Margin counts cut (lint 54); tokens, 4px steps, focus and states fixed |

| 5 (revision 1) | Clock still the figure, top-right; the tagline block lighter. The first screen now shows Physics through hep-th. Emptiness: one region below the form, to the left of the clock (consolidation 0.15; not chased) | 3.8 screens against 4.5 (draft) and 1.8 (old). Frame 2 now carries Mathematics and CS together; frames 3 and 4 of the draft merged into one; the last frame is the week band, a full-width line of seven days with the next in red, pairing visibly with frame 1's red 20:00. Longest pause : median 2.0 (was 1.3), density range 0.15 (was 0.14) | All of revision 1 |

Readings against the list score: a list page has no turn, so the flat strip is expected; the exception is in frame 1 by design. Consolidation stays low because the first screen is a working form and a directory, not a composed poster; not chased.

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | stack | (1) bring the catalogue to about three frames with rhythm: wider sub-columns, the one-line archives as a compact two-column block, gaps scaled to section size; (2) make the last frame answer the first by redrawing the announcement cycle full width; (3) make the first screen's emptiness one shape: align the clock with a column below, close the band above Physics, restore the deadline sentence on the phone | the announcement clock | 1, 2 and 3 done (see Revision 1). Declined: a 'detailed description' link for Physics (the source has none), and icon navigation on the phone (four links fit; the Keep list carries them). The orphan in the one-liner block (5 + 4) is the real count |
