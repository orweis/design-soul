# Brief: arXiv (arxiv.org home)

Kind of page: mixture. A list (the subject index and search, which regulars use) with a short story laid between the index and the footer (when papers appear, how the number grows, what a paper here is, who pays). List part follows `list-pages.md`; story part follows `core.md`.

## Material (ten facts)
1. Every paper gets an identifier `arXiv:YYMM.NNNNN`, plus `vV` for the version (help/arxiv_identifier).
2. The identifier is printed down the left margin of every PDF as a grey stamp: `arXiv:0706.0001v1 [q-bio.CB] 1 Jun 2007` (same page; seen on real PDFs 0704.0001v2 and 2612.17330v1).
3. "It is not possible to generate or to be provided with the arXiv identifier or DOI in advance." It is given at announcement (help/availability).
4. Announcements: Sunday to Thursday, 20:00 ET; none Friday or Saturday; cut-off 14:00 ET (help/availability).
5. The sequence number went from four digits to five in January 2015 because months were nearing 9,999: 8,871 in October 2014 (help/arxiv_identifier; stats CSV).
6. Monthly submissions since 1991: 28 in August 1991; record 42,152 in October 2026; 17,347 in December 2026 to 11 December; total 3,294,249 (stats/monthly_submissions, read 11–12 Dec 2026).
7. Free to read and free to submit; "Donations have no impact on submission decisions." (about/donate).
8. "Materials on this site are not peer-reviewed by arXiv." Submissions are moderated by volunteers; endorsement may be needed (home; about; help/submit).
9. Founded 1991 by Paul Ginsparg; independent nonprofit since 2026 after decades at Cornell; funded by Simons Foundation International, member institutions and donors (about).
10. Core value "arXiv connects"; the logo's chi has intertwining arms (brand/brand-pillars).
Native object: the identifier stamp in the PDF margin.
Its states: not yet given (submitted, pending 20:00) → given (`2612.17330v1`) → versioned (`v2`) → cited (journal ref, DOI).
The sentence only they say: "It is not possible to generate or to be provided with the arXiv identifier … in advance."

## Keep (amplify or carry; first-screen controls ticked when built)
- Logo, real SVG from the live header, on Repository Brown bar — carry [x]
- Header: Search [x], Submit [x], Donate [x], Log in [x] — carry
- Their opening sentence ("free distribution service … not peer-reviewed by arXiv") — carry verbatim [x]
- Subject search and browse: group select [x], Search [x], Form Interface [x], Catchup [x] — carry
- The full index: 8 groups, 20 archives, every new / recent / search link, every subcategory link, "detailed description" links — carry at density, amplify the archive codes (astro-ph, hep-th) which are the stamp's bracket
- Plain link-blue density, no pictures, the "looks like 1998" oddness — carry as density; colour moves to brand Archival Blue
- Footer links and the funders acknowledgement — carry
- Brand faces IBM Plex Sans / Mono (identifiers) / STIX Two (the stamp is set in a Times face on PDFs; STIX Two is arXiv's own math face) — amplify

## True (fact — source)
- all facts above, with sources
- 0704.0001: v1 Mon 2 Apr 2007, v2 Tue 24 Jul 2007, Journal ref Phys.Rev.D76:013009,2007, DOI 10.48550/arXiv.0704.0001 — arxiv.org/abs/0704.0001
- 2612.17330v1 [hep-th], submitted 10 Dec 2026, Pronobesh Maity, "Instantons in Two-dimensional Yang–Mills from D1-Branes in Dual String Theory" — arxiv.org/abs/2612.17330 (highest id in hep-th/new for 11 Dec 2026)
- all 425 monthly counts — stats/get_monthly_submissions CSV

## Art
No illustrated world, no photographs usable. The art is typographic: the logo, the PDF stamp, the real first pages.
Opening: the stamp (blank) + logo.  Peak: the stamp as the axis of 425 real monthly bars.  Ending: the stamp filled with a real number, + logo in header and footer; the two real first pages just before.

## Three lines
The one action: search (find a paper). Old first screen: 4 header controls + select + 3 buttons + about 150 links, all equal. Submit, Donate, Log in stay in the header, ranked below.
The alternative / villain: the journal queue — months before anyone can read or cite the work; or a PDF emailed around with nothing to point to.
The problem — external: new work is hard to find and slow to reach readers. internal (as copy): "Until it has a number, nobody can cite it." philosophical: science should be readable by anyone, free, the night it is announced.

## Idea
Three candidates:
A (material) Every paper is stamped with one number down its margin → the page is set along that stamp; the search is the stamp's blank.
B (one drawing) One bar a month since August 1991 → the growth chart is the first screen; the index hangs below.
C (behaviour) Nothing appears until 20:00 ET → the page is tonight's announcement, pending.
Chosen: A. In the middle frame (the full index, the dullest thing) A lives in the row — each archive row opens with the stamp's own bracket `[hep-th]`, each group hangs from a small margin stamp. B's middle had nothing to say to the index. B survives as A's peak; C survives as the "current" section.
Rules — shape: a grey stamp line running up the left margin, as on the PDF.  behaviour: things are numbered — every block carries its identifier or its bracket code.  limit: no cards, no icons, no photographs, no boxes; one family (Plex) plus the stamp's serif.  signal: Campus Red marks the number being given (the blank, the new digits) and nothing else; links stay blue.  voice: arXiv's — direct, few words, as on its help pages: "The number is given when the paper is announced."

## Signature object
What it is: the margin stamp `arXiv:YYMM.NNNNNvV [cat] date`, set vertically at screen height.
Opening state: `arXiv:2612._____` — this month's prefix, number blank; the search field is the blank's partner beside it.
Decisive state (peak): the stamp turns horizontal and becomes the axis of 425 monthly bars; the month the number grew a fifth digit is marked. The only full-bleed, horizontal stamp.
Answered state: `arXiv:2612.17330v1 [hep-th] 10 Dec 2026`, a real paper, at the same size; the search sits inside the ending beside it.
Sameness check: (1) "a line down the left edge" — kept because the subject's PDFs literally carry it there; it holds no dots and changes role (label, axis, answer). (2) "page as a file in monospace" — refused: prose in Plex Sans, mono only for identifiers as the brand guide says. (3) "dark cut at the turn" — refused; the only dark is the brand's own header and footer. (4) "one word enormous" — refused; the peak is 425 bars. One habit kept, with the subject's reason.

## Plan (list plan)
Opening: stamp (blank) left; search as the first thing; the kept "Subject search and browse" row; the index starts on screen 1.
The row: `[code]` mono 15px red-brown → name link 17px → "new, recent, search" 14px → subcategory links 13.5px grey-blue wrapping. Inside a row 4px; between rows 14px; between groups 56px. Groups marked only by space and their margin stamp.
The groups: Physics (13), then Mathematics, CS, q-bio, q-fin, stat, eess, econ, in two columns on desktop.
The return: "When it appears" — the week of announcements; stamps in two states: pending (blank) and given at 20:00.
The one exception: the peak chart, full width, stamp horizontal.
The ending: the stamp answered with a real number, search beside it, Submit/Donate as text.

Objections and published counters:
| Objection | Counter (rung) |
|---|---|
| Is it current? | announced Sun–Thu 20:00 ET; schedule (3) |
| Is it big/complete enough? | 425 monthly counts, total 3,294,249 (3) |
| Can I trust it? | "not peer-reviewed by arXiv", moderation, every version kept, real stamped pages (7, 5) |
| Is it free / who runs it? | free to read and submit; donations no impact; nonprofit, funders (3, 6) |

Beat table:
| # | Section | Job / objection | Stamp state | Figure | Ground, density | Height |
|---|---|---|---|---|---|---|
| 1 | Opening | orient; search | blank `2612._____` | the stamp + search | light, open top/dense bottom | 1 |
| 2 | Index | the list | small margin stamps `[physics]` per group; codes in rows | the rows | light, dense | ~2 |
| 3 | When it appears | current? + internal line | pending → given at 20:00 | the week, 7 columns | light, open | 0.8 |
| 4 | PEAK: the number counts | big enough? | horizontal axis of 425 bars | the chart, full bleed | paper-darker, dense | 1 |
| 5 | What a paper here is | trust | real stamps on two real pages | two first pages | light, open | 1 |
| 6 | Free, and who pays | price / who | — (inline identifier-like line) | one sentence | light, compressed | 0.5 |
| 7 | Ending | decide: search | answered `2612.17330v1 [hep-th] 10 Dec 2026` | stamp + search | light, open | 1 |
Turn: section 4 (direction: the stamp that ran up the page runs across it). Peak: section 4, the fullest screen after open ones.

First and last frames, as a pair: left margin stamp at full height, search field right of it. Top: `arXiv:2612._____`, "Search 3.2 million papers". Bottom: `arXiv:2612.17330v1 [hep-th] 10 Dec 2026` (links to the paper), "The next numbers are given Sunday at 20:00 ET" → search + Submit / Donate text links.
Reference blocks: the full index — carried in the stamp's bracket form, at the old place (just under the search). Footer links — carried. Funders line — carried in section 6 and footer.

## Pre-build check
1. Idea: every paper is stamped with one number down its margin, so the page is set along that stamp and the search is its blank.
2. Stamp: blank at the top; the axis of 35 years of months at the peak; filled with a real paper's number at the end.
3. Action: search; on the last screen it sits immediately right of the answered stamp, same place as the first.
4. "Until it has a number, nobody can cite it." — heading of section 3.
5. Index: the list itself, rows opened by `[code]`; When: current? — pending/given stamps; Number: big? — the bars on the stamp axis; Paper: trust? — two real stamped pages; Free: price/who — one compressed line set like a stamp.
6. Opening `2612._____` + search ↔ ending `2612.17330v1` + search, same size and side.
7. Logo + blank stamp / stamp-as-axis / filled stamp + real pages + logo.
8. A rival repository (bioRxiv, SSRN) has no shared margin stamp printed on every PDF, no YYMM.NNNNN count that grew a digit; their page built this way would have nothing to stamp.

## Revision after critique (plan changed first)
- Opening stamp set at figure weight: two lines, `arXiv:2612.` + five red empty boxes large, then `v1 [six boxes] given at 20:00 ET`; on the phone it runs across above the search. Declined: filling the blank with 17,347 as "the next number" — arXiv says the identifier cannot be known in advance, and submissions are not identifiers.
- Index: groups flowed by height (Physics, Statistics, EESS, Economics | Mathematics, CS, q-bio, q-fin); gutter stamps removed; codes in a right-aligned slot so names share one edge; subject buttons as text links; "(see detailed description)" links restored (lost in the draft).
- Beats 5 and 6 merged: versions table cut, versions moved into the page captions; "Free to read. Free to submit." folded into the ending under the search.

## Status
final
