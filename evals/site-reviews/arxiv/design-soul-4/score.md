# Score: arXiv home page (arxiv.org)

Opens with: a working tool (subject search and browse, then the index itself)
Body: list (the index of 8 groups, 20 archives, 146 subject classes)
Scope: restraint job, with one exception
Copy: fixed as the owner wrote it, except the first-screen sentence pair, which is the owner's tagline set in two lines (words unchanged), and one schedule line taken from arXiv's own help page

## 1. Look

`design-soul-4/before-*` from `look.js` on https://arxiv.org (10 Dec 2026). 1.8 screens, one texture throughout (density range 0.18, value range 0.03), 112 characters a line, the index set as run-on paragraphs of links separated by semicolons. Dark header (new design system) over a 2000s body. Header on the phone is one row (52 px). Two type families (IBM Plex Sans in the header, Lucida Grande / Arial in the body).

### Material (ten facts, no adjectives)

1. The archive holds "more than 3.2 million scholarly articles" (home page).
2. It is classified into 8 groups, 20 archives and 146 subject classes, each with a code researchers type: `astro-ph`, `hep-th`, `cs.LG`, `math.AG` (home page markup: every link carries its class code as its id).
3. Every archive offers the same three verbs: new, recent, search.
4. New listings are announced Sunday to Thursday at 20:00 ET; the submission deadline is 14:00 ET; there are no announcements on Friday or Saturday (info.arxiv.org/help/availability).
5. Every paper gets an identifier `arXiv:YYMM.NNNNN` with a version `vN`; the PDF carries a stamp up its left margin: identifier, version, primary class in brackets, date (help/arxiv_identifier; the real PDF of 0706.0001v1 reads `arXiv:0706.0001v1 [cond-mat.soft] 1 Jun 2007`).
6. "Materials on this site are not peer-reviewed by arXiv." Submissions are moderated by volunteer subject moderators.
7. Founded by Paul Ginsparg in 1991; hosted by Cornell for decades; an independent nonprofit from 2026 (info.arxiv.org/about).
8. No fees for submission; funded by Simons Foundation International, member institutions and donors (about).
9. On 10 Dec 2026 the Computer Science "new" list held 1,466 entries, 866 of them new submissions (arxiv.org/list/cs/new, read 10 Dec 2026). Not used on the page: it changes daily.
10. The brand: IBM Plex Sans as the workhorse, IBM Plex Mono "for code, tables and arXiv identifiers", Repository Brown #1c1a17, Archival Blue #1f5e96, Library Grey #6b6459; the logo's chi is drawn in red #aa142d; "arXiv connects" (info.arxiv.org/brand).

Native object: the class code (`hep-th`, `cs.LG`), which is both how the index is filed and the bracket stamped on every paper.
Its states: a group (Physics), an archive (cond-mat) with new / recent / search, a subject class (cond-mat.soft), a class stamped on a paper ([cond-mat.soft]).
The sentence only they say: "Materials on this site are not peer-reviewed by arXiv."

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The whole index on the home page, every class one click away | carry, at no less density: still the whole page |
| The archive codes in bold beside each name | amplify: the code becomes the column every row hangs from; subject classes get their codes too |
| new / recent / search on every archive | carry, beside every archive, same words, same order |
| Subject search and browse: group select, Search, Form Interface, Catchup | carry, working, first screen |
| Header: logo, Search, Submit, Donate, Log in | carry; Search becomes a real search field in the first screen as well as the header link |
| The tagline paragraph, including "not peer-reviewed by arXiv" | carry, verbatim, first screen |
| "(see detailed description)" links per group | carry |
| About arXiv: General information, How to Submit, Membership & Giving, Who We Are | carry, after the index |
| Acknowledgement of major funders, member institutions, contributors | carry, verbatim, footer |
| Footer links: About, Help, Contact, Subscribe, Copyright, Privacy, Accessibility, Operational Status | carry |
| Plainness, density, no marketing | carry: no new sections, no hero picture, no cards |
| The logo, its red chi | carry, the real SVG from static.arxiv.org |
| Blue underlinable links | carry, Archival Blue |
| The skip link | carry |

Old first screen controls, to tick when built: skip link, logo, Search, Submit, Donate, Log in, group select, Search, Form Interface, Catchup, every archive link with new/recent/search.

Proof on the old page: none as marks; the acknowledgement line is the proof, kept as text. View of the thing: none on the old page (it never shows a paper).

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| Tagline paragraph, verbatim ("arXiv is a free distribution service ... not peer-reviewed by arXiv.") | arxiv.org home | 10 Dec 2026 |
| All group, archive and subject names, codes and links | arxiv.org home markup | 10 Dec 2026 |
| "Submissions received by 14:00 ET ... announced at 20:00 ET, Sunday to Thursday; no announcements Friday or Saturday" | info.arxiv.org/help/availability | 10 Dec 2026 |
| `arXiv:0704.0001v1 [hep-ph] 2 Apr 2007` (stamp on the real PDF); title "Calculation of prompt diphoton production cross sections at Tevatron and LHC energies"; C. Balázs, E. L. Berger, P. Nadolsky, C.-P. Yuan | arxiv.org/pdf/0704.0001v1, /abs/0704.0001v1 | 10 Dec 2026 |
| Identifier scheme in use since 1 April 2007 (0704-) | info.arxiv.org/help/arxiv_identifier | 10 Dec 2026 |
| (not used) `arXiv:0706.0001v1 [cond-mat.soft] 1 Jun 2007`; title "Elastic theory of low-dimensional continua and its applications in bio- and nano-structures"; Z. C. Tu and Z. C. Ou-Yang | arxiv.org/pdf/0706.0001v1 and /abs/0706.0001v1 | 10 Dec 2026 |
| Identifier form `arXiv:YYMM.NNNNN`, version `vN` | info.arxiv.org/help/arxiv_identifier | 10 Dec 2026 |
| Acknowledgement line, verbatim | arxiv.org footer | 10 Dec 2026 |
| Brand colours and faces | info.arxiv.org/brand/colors, /fonts | 10 Dec 2026 |
| Logo file | static.arxiv.org/static/design-system/latest/logos/arxiv-logo.svg | 10 Dec 2026 |

## 2. The idea

The one fact true here and of no rival: researchers know arXiv by its class codes. `hep-th` and `cs.LG` are said aloud, typed into URLs, and stamped in brackets up the margin of every paper. bioRxiv, SSRN and journal sites have subjects; none has a filing code its readers use as a name.

| Candidate (truth → what the page does) | Kind: layout / material / behaviour | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. Readers know arXiv by its codes → the home page is the index of codes; every row hangs from its code. | layout | "It's the subject index, but filed by the codes people actually use, hep-th, cs.LG, each with its name beside it." | No: bioRxiv has no codes | 9: table (the index is a two-column code/name table), button (the three verbs sit on the code's line), quotation (none; the tagline is set as a filed entry), number (3.2 million kept in the owner's sentence), empty state (archives with no subclasses are one line: code, name, verbs), picture (the paper with its class stamped in the margin: the same code), section break (the group name and its "detailed description"), footer (the links filed the same way), phone (code above name, two columns become one), last screen (About arXiv filed as the last group). Fails only "a price". |
| B. arXiv announces once a night, Sunday to Thursday at 20:00 ET → the page is set to the next announcement; every row leads with "new". | behaviour | "The home page tells you when tonight's papers come out, and every subject's 'new' list is the big button." | Partly: bioRxiv posts continuously, so no; but it is a timetable look | 5: number, button, phone, first screen, empty state (Friday). The middle of the page (CS, 40 classes) has nothing to do; the sketch showed it. |
| C. Every paper is stamped [class] in its margin → the index is set as those stamps, one bracketed stamp per subject. | material | "Each subject is shown the way it is printed on the side of a paper." | No | 6: but the stamp is a typographic costume on 146 lines; read as the habit "page as a log in mono". |

This skill's habits the chosen idea uses, and the subject's reason for each:
- Mono for the codes. arXiv's own brand sets "code, tables and arXiv identifiers" in IBM Plex Mono, and the codes are identifiers typed into URLs. Everything else (names, prose, headings, navigation) is Plex Sans. Hallmark's Spent list names "mono labels"; the Keep list (the brand's own face for identifiers) wins, and the codes are not labels but the filing key.
- No line down the left, no dark cut, no giant word, no struck list. Pictures: one, real.

Two-frame sketches made for: A (code index) and B (next announcement). `design-soul-4/sketches/A-open.png`, `A-middle.png`, `B-open.png`, `B-middle.png`.
Chosen, and what it did with the middle frame: A. On the least promising frame, Computer Science with 40 subject classes, A turns a 6-line run-on paragraph into a scannable two-column table of `cs.AI Artificial Intelligence` pairs, which is exactly how CS researchers think of their field. B's middle frame was one blue "new" button beside a grey paragraph: the idea had stopped. B's one true thing (the 20:00 ET schedule) survives as a single line under the browse form.

## 3. The rules

- Shape: the code column. Every entry is a pair, code then name, hung from two fixed vertical lines (the code line and the name line), at three scales: archive, subject class, and the stamp on a paper.
- Behaviour: things are filed. Each subject sits under its code; pointing at a pair lights its code; the archive's three verbs sit on the archive's own line.
- Limit: IBM Plex Sans and IBM Plex Mono only (the brand's). White ground, Repository Brown ink, Archival Blue links, Library Grey for codes at rest. No boxes, no cards, no icons, no shadows, no rules: grouping is by distance alone (the header bar and footer are the site's own and stay). No new sections.
- Signal (colour and its one meaning): the logo's red (#aa142d, the chi) means "this class": the code under the pointer or keyboard focus, and the bracketed class in the paper's stamp. Nothing else is red. Links stay the brand's Archival Blue (convention).
- Voice, with one sentence in it: arXiv's own (conversational, professional, direct, few words): "New submissions are announced at 20:00 ET, Sunday to Thursday."
- The one place the rules break: the first screen shows one real paper, the top of its first page, with its stamp `arXiv:0704.0001v1 [hep-ph] 2 Apr 2007` running up the margin. The rule that picks it: the first paper filed under the identifier scheme still in use (`0704.0001`, April 2007). It is the only picture, the only rotated line, and the only place a code appears outside the index. Its `[hep-ph]` is lit red and links to the `hep-ph` row below.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | The tagline and the tools on the name line; the real paper with its class stamp to the right; the index starts on the fold with `astro-ph` |
| Navigation and its smallest control | Header carried; under the tools, the eight groups as a jump row; the group select keeps its own codes as values |
| Where-you-are marker (long pages) | the group jump row sticks under the header on scroll and marks the current group in ink (not red: red is for classes) |
| Section headings | the group name on the name line, with "detailed description" beside it; the code line left empty for the group, so groups read as the level above codes |
| Break between sections | a larger gap and the group name; no rule |
| List or table row | code (mono) on the code line, name (sans) on the name line; archives in 20 px, subject classes in 14 px, in two or three columns |
| Buttons and links | new · recent · search on the archive line; hover/focus lights the code red and underlines the name |
| Numbers and data | the codes are the data; 3.2 million stays in the owner's sentence |
| Pictures | one real page, cropped flat at true proportion, captioned as an example |
| Quotations and proof | the acknowledgement line, verbatim, in the footer |
| Footer | the footer links set as one filed row; the unofficial line |
| Phone layout | code above name (not beside); subject classes one column; header one row; the paper crop shrinks to the margin strip beside the tagline |
| Last screen | About arXiv set as the last filed group, then the acknowledgement: the index ends by filing arXiv itself |

## 4. The score

This is a list page that opens with a tool, and a restraint job. `references/score.md` section 6 (lists, archives and tools) is used; sections 1 to 2 (the six-sentence story, the beat table, the turn and the silent beat) are left out on purpose: the visitor drives, and an index has no turn.

### The story

Not used: list page.

Source sections cut or merged, and why:
- The "Subject search and browse" box and the header's Search link are merged into one tools block on the name line: a full-text search field (to arxiv.org/search) and, under it, the owner's group select with Search, Form Interface and Catchup, unchanged in behaviour.
- The eight group headings stay, in the owner's order (Physics, Mathematics, Computer Science, Quantitative Biology, Quantitative Finance, Statistics, Electrical Engineering and Systems Science, Economics).
- Nothing is cut. "About arXiv" moves from a loose bulleted list to the last filed group.
- Added, one line, from arXiv's help page: the announcement schedule, under the browse form, because "Catchup" and "new" mean nothing without it.

Reference blocks: the index is the page; it is carried in the idea's shape (code column). The acknowledgement and footer links are compressed into one calm block below the ending.

### For a list page, in place of the story and the beats

The row (largest, smallest, where the eye lands, gap to the next):
- Archive row: code in Plex Mono 20 px ink on the code line (where the eye lands, because the code is how readers know it); archive name in Plex Sans 20 px/600 on the name line; new · recent · search in 15 px blue right after the name on the same baseline. Smallest: nothing smaller than 13 px.
- Subject class row: code in Plex Mono 13 px Library Grey, name in Plex Sans 15 px blue, in a grid of three columns (desktop) under the archive name, each pair hung from its own code line. Row pitch 26 px; gap inside a pair 12 px.
- Gap to next archive: 28 px; archives with no subject classes sit tighter (14 px) so the run of hep-* reads as one family.

The groups (gap between groups against gap between rows; what starts a group): a group starts with its name at 30 px/600 on the name line, the "detailed description" link beside it, 96 px above, 24 px below. Gap ratio group : archive : class = 96 : 28 : 0 (classes are on a pitch). Space only; no rule.

The opening (real entries or real navigation): logo bar (the site's own dark header, carried); then the tagline verbatim, the search field, the browse form and schedule line on the name line; the real paper top-of-page on the right; the group jump row; `astro-ph` begins above the fold.

The one exception, and the rule that picks it: the paper, arXiv:0704.0001v1, the first identifier of the scheme still in use. Its stamp is set again beside it in type, with `[hep-ph]` linked to its row. On a list page the exception may sit in the first screen; it does.

The ends: the top files the subjects; the bottom files arXiv itself ("About arXiv" set as a group, its four links in the same code/name pairs with the code line holding short words: about, submit, give, people), then the acknowledgement and footer. The first and last frames are the same composition, the index pair, at the same weight: a group name at 30 px over pairs.

Tempo across groups (carried by density, as the brand has no dark band of its own beyond the header): Physics is the longest, with 13 archives (dense run), Mathematics and Computer Science are one archive each with a large class grid (32 and 40 classes: the fullest screen), then five short groups (open), then About.

### Space

First-screen studies made (three arrangements), and the one chosen: `studies/study-1-paper-right`, `study-2-paper-left`, `study-3-paper-in-index` (each with fold, squint, strip). Study 2 (paper at the left screen edge, its stamp where a paper's margin would be; tools on the right) had the highest consolidation (0.36) and two masses; studies 1 and 3 read as four and three lumps. Chosen: 2. In the build the paper was then narrowed from 520 to 420 px so that the index (Physics, astro-ph and its classes) is back above the fold, as on the old page; that cost consolidation (0.36 to 0.16). Recorded as a trade: the old page's habit of "the index on the first screen" outranks the squint.
Grid: container 1440, gutter 48. Lines: the code line (48), the name line (208), the tool line (612, which is also the second column of every subject-class grid; the third column starts at 1018).
Distance tiers (inside a unit / between units / between sections): code to name 0 (same baseline, two columns) and row pitch 26 / archive to archive 28 (10 for one-line archives in a run, so hep-ex, hep-lat, hep-ph, hep-th read as one family) / group to group 104.
Type stance (one size / two far apart / calm headline) and the sizes: near one size, as an index should be: 30 (group), 20 (archive code and name, tagline), 15 to 16 (subject names, body), 13 to 14 (subject codes, captions, controls). Display : body 1.5.
First screen: figure, where the emptiness is, order of seeing: intended figure is the tools block (tagline, the dark Search button); the paper is the support at the left edge; emptiness is the band right of the caption and under the browse form. Order of seeing: Search, the paper's stamp, astro-ph. The squint shows two masses of near-equal weight (tools and paper), not one figure: open, for the critic.

### What the visitor is shown

The one picture only this subject could have (real view, drawing from its data, or its own artwork): the top of the first page of a real paper, arXiv:0704.0001v1, with arXiv's own stamp `arXiv:0704.0001v1 [hep-ph] 2 Apr 2007` running up its margin. Rendered from the real PDF at arxiv.org/pdf/0704.0001v1 (pdftoppm, 200 dpi), cropped above the footnotes so no author email addresses show.
Real views of the thing itself, and where each sits: the same paper, first screen, at the left edge; on the phone, a crop of the same page centred on the stamp, after the search.
Proof marks kept (logos, badges, faces), as real files: the old page has none; the acknowledgement line is kept verbatim. The arXiv logo is the real SVG from static.arxiv.org.
Medium and line: a real document, flat, at its own proportions, with its own hyperref link boxes left as they are.
Palette: the paper's own black on white; the page's caption repeats the stamp in Plex Mono with the class in the signal red.
Crop and frame: cut at the screen's left edge and above the footnotes; a 1 px rule on its right and bottom edges as the sheet's edge; no shadow, no tilt.
Never in them: nothing generated, no faces, no made pictures. No picture was generated (pictures.md: declining is a result; the subject's own material serves).

## 5. Build

Rough pass (whole page, real headings, blocks at true size): `studies/rough.html`, `rough-strip.png`. The strip showed six frames, the index as one texture from frame 2 to 5 with density changing by group (Physics dense, Mathematics and CS fullest, the short groups open), the paper only in frame 1, no dead gaps. What moved: the sheet had a fixed 560 px height that left a blank band above its caption (removed); the paper was narrowed so the index starts above the fold; the phone header measured 100 px because the skip link sat before the header (moved inside it); on the phone the paper was moved between the search and the browse form and cropped on the stamp so the first phone screen holds the native object; on the phone, long subject codes (`cond-mat.quant-gas`) broke mid-code, so subject lists became a two-column subgrid sized to the longest code.

Builder: Hallmark 2.0.0, custom route (`theme.mjs scaffold custom --custom` in `after4/`, writing `tokens.css` and `base.css`; the stamp, the critique line and waivers head `page.css`). Its "Spent" list was read before the rules (see step 2). Hallmark's own direction step, deal, hero review and log were not run: Design Soul's steps 2 to 4 replaced the direction, and step 7 is the review.

| Builder finding | Why the subject wins |
|---|---|
| 58: 856 visible words, 234 on one screen (budget 450 / 80) | copy: verbatim. The index of 146 subject classes is the page; budgets apply to copy we write (builders.md). |
| 59: gaps between sections 89 to 106 px (wants 120+) | A list page: the group gap is set by the score's ratio to the archive gap and row pitch (104 : 28 : 26). Larger gaps would push the index off the first screen. |
| 78: section heads at 30 px (wants about 52) | The codes carry the page; a 52 px group head would make an index into a landing page. |
| 77: three sections (wants six to nine) | One index, by design; a restraint job adds no sections. |
| 64 (answered): mono labels | The codes are identifiers, not labels; arXiv's brand sets identifiers in IBM Plex Mono. |
| Floor 10, middle-dot strings | Obeyed, not overridden: the old footer's middle dots became spacing, and new/recent/search keep the old page's commas. |
| 7b, pure #fff | Fixed: paper is #fffefc, near the brand's white. |

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| Rough (studies/rough) | paper and tools as two masses; jump row floating mid-screen | 6 frames; index frames 2 to 5 one texture, density 0.4 to 0.1; no gaps | sheet height, index pulled up, skip link into header |
| Build 1 | paper 520 wide, index starts at y 767 | 5.7 screens; density range 0.32 | paper to 420 wide, tools top-aligned: Physics now at y 687, astro-ph classes on the first screen |
| Build 2 (lint fixes) | unchanged: two masses, consolidation 0.16 (centred-stack range) | unchanged | spacing to tokens, controls 44 px, Log in nowrap, meta description |
| Build 3 (phone) | phone: header 52 px, one row, four links; stamp visible in the first phone screen after the search | unchanged desktop | subgrid for phone codes, verbs on their own line, crop on the stamp |

Readings, read as a list page (readings.md): left edges per screen [5,2,1,2,1,1]. The worst is frame 1: picture edge 0, code line 48, name line 208, tool line 612, third class column 1018. The last two are the columns of a table; left as they are. Characters per line 67. Phone overflow 0. Faces: IBM Plex Sans and Plex Mono, both loaded (`document.fonts.check` true). "Lists with a rule on every row: 1 list, 4 rows": there are no rules in the index; the reading probably counts the header's four links, whose last carries the site's own divider. Not changed.

Keyboard: skip link appears on focus; every link and control has a visible 2 px outline; `:target` on an archive or class lights its code red (checked at `#hep-ph`). Reduced motion: the page has no motion. With scripting off: everything is visible; only the browse form's Search button (which, as on the old page, needs JavaScript) and the jump row's "you are here" marker stop working.

Self-check, since fresh eyes are not run yet (critique.md, questions 2, 3, 6 and 7, answered cold from the strip and squint; this is not evidence):
- 2, reach: the code column is visible in every frame from the bottom of 1 to 6, and in frame 6 it holds arXiv's own paths. Frames 2 to 5 could only be arXiv.
- 3, figure: the squint has two masses, tools and paper, of near-equal weight. Later frames: each group head dominates its frame; frame 4 (Computer Science) is the fullest.
- 6, tempo: no turn, as a list. Rows and groups are well made; the exception (the paper) is in frame 1. Frames 2 and 3 could swap without notice.
- 7, ending: the last frame (About arXiv over pairs, then the acknowledgement) answers the index's own opening (Physics over pairs) at the same weight. It does not answer frame 1's paper; the paper is never seen again.

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | poster (overall 6; against the old page: better, not much better) | 1. Draw the margin idea, don't caption it: recrop the paper to its left half at about twice the scale so the stamp reads, soften the PDF's link boxes, set the codes down the page in the stamp's face and grey at one size, put a stamp-style mark beside About in place of the wrapping URL paths. 2. Cut the index toward the old density: collapse the doubled group/archive heads, set sub-codes in front of their names, group the one-line archives as a compact list, aim for Physics and Mathematics in about 1.5 screens. 3. Fewer first-screen edges (align the group row with the intro); on the phone put the browse form under Advanced search and the paper below it with its title; end by answering the top at section weight, using only facts already on the page. | The first paper, arXiv:0704.0001, and its caption | See "Revision 1" below |

Packet: `design-soul-4/critique/` (fold, full, mobile, squint, strip; `before/` with the same five for the live page; `what-it-is.txt`). Critic's answers: `design-soul-4/critique/round-1.md`. Draft captures kept in `design-soul-4/draft/`.

### Revision 1

The idea is restated so that it can be drawn: **the class is stamped up the margin of every paper, so the home page is that margin.** The paper's margin and the page's margin are now the same column.

Changed, first screen first:
- The paper is re-rendered from the same PDF with `pdftoppm -hide-annotations`. This drops the viewer's red and cyan link boxes (hyperref annotations, not printed content). Every word and mark printed on the page is unchanged. On desktop it is cropped to the left 1000 of 1700 px, from the title to the PACS line, and shown 368 px wide (0.37 of the 200 dpi render, against 0.25 before). The stamp glyphs went from about 10 px to about 14 to 17 px, and the stamp reads at a glance. On the phone it is the full-width page, title included.
- One page grid, margin and body: a 320 px margin column (48 to 368) and a body that starts at 392. The paper sits in the margin column at the screen edge. The tagline, search, browse form, the group row (now link blue) and every group head and archive name start on the body line. First-screen left edges went from 5 to 3. Consolidation 0.16 to 0.24, largest quiet rectangle 0.11 to 0.16. The empty area is now one block: the lower right of the first screen, under the browse form.
- Every code is set in the stamp's way: IBM Plex Serif (arXiv's own serif; the PDF stamp is a Times-style serif), Library Grey, one size (15 px). Archive codes sit in the margin in brackets, `[astro-ph]`, right-aligned against the body, as on the paper. Subject-class codes sit directly before their names (`astro-ph.GA Astrophysics of Galaxies`) under a hanging indent, in three columns. Plex Mono is gone. Families: Plex Sans and Plex Serif.
- Doubled heads are collapsed. The seven single-archive groups have one head (Mathematics, linked to the archive) with `[math]` in the margin on its baseline, then new, recent, search and detailed description on one line. Computer Science keeps "Computing Research Repository" as a small line, because that name differs from the group's. Physics keeps its group head over its 13 archives.
- One-line archives (gr-qc to math-ph, nucl-ex, nucl-th) are a compact list: 16 px regular, rows 2 px apart. Archives with subject classes are 18 px semibold, so the two are no longer read as peers.
- Tiers tightened: group gap 96 to 64, archive gap 28 to 16. Page length went from 5.7 to 5.1 screens.
- Phone: the browse form is back under Advanced search, then the schedule line, then the paper with its title, then the caption. In the index the bracketed code sits beside each archive name, and subject lists use the full width.
- The ending. "About arXiv" is now the footer's head at group weight (30 px), with one sentence at the tagline's size: "Every paper is announced with an identifier of the form arXiv:YYMM.NNNNN and its class, as arXiv:0704.0001 [hep-ph] was." The four About links are at 20 px. The stamp's form, `arXiv:YYMM.NNNNNv1 [class] date`, runs up the left screen edge in the stamp's serif and grey, where the paper's stamp ran in the first screen. The URL paths, and their mid-word wrap, are gone.

Declined, in writing:
- **Four columns of sub-codes and "the old page's density" (Physics and Mathematics in about 1.5 screens).** Not met. The page is 5.1 screens against the old 1.8. Physics runs from y about 880 to about 2050, and Mathematics ends about 2500. Showing a code beside each of 146 subject names costs width, and four columns in a 1000 px body wrap most names. I kept three columns and cut the gaps instead. The density the old page got from run-on paragraphs is what hid the codes, and the codes are the idea.
- **Using the stamp's own face (Times).** Plex Serif is used instead, because it is arXiv's brand serif and avoids a third, unbranded family.
- **Anything new in the ending.** No new fact was added. The sentence uses the identifier form from arXiv's help page and the identifier and class already shown in the first screen.
- **The remark about the "Unofficial design concept" line.** The trial brief requires the line, so it stays.

Not done: the critic's note that the group row "has no clear sign it can be clicked" is answered only by colour (it is now link blue), not by underlines.

Self-check of the revision (not evidence): the strip is 5 frames; the margin column is visible in each; frame 5's vertical stamp mirrors frame 1's paper stamp at the same screen edge. Frames 2 to 4 are still one texture (density range 0.15); a list page.

## 8. Finish and summary

True / Kept / Readable / Whole, with what was found:
- True: every name, code and link on the page is from the live home page's markup (10 Dec 2026). The tagline and acknowledgement are verbatim. The schedule line is from info.arxiv.org/help/availability. The paper, its stamp, title and authors are from arxiv.org/abs and /pdf/0704.0001v1. "The first paper given the kind of identifier arXiv still uses" rests on the identifier help page (scheme from 0704, sequence from 0001). The 3.2 million is the owner's sentence, unchanged. No numbers added. No placeholders.
- Kept: every first-screen control of the old page is on the new first screen: skip link, logo, Search, Submit, Donate, Log in, group select, Search, Form Interface, Catchup, plus a working full-text search field and Advanced search. Every archive's name, new, recent and search; every subject class; every "detailed description" link; About arXiv's four links; the acknowledgement; all eight footer links. The old page showed no proof marks. The old "includes:" word before subject lists was dropped: the grid under the archive does its job.
- Readable: contrast on #fffefc, computed: ink #1c1a17 17.2:1, links #1f5e96 6.7:1, codes at rest #6b6459 5.8:1, red #aa142d 7.3:1; header links #faf9f7 on #1c1a17 16.5:1. Focus visible. Headings in order: a visually hidden h1 ("arXiv e-Print archive", the old page's title), then one h2 per group. Phone: header one row 52 px, no overflow, controls 44 px or more; subject links on the phone are 26 px rows (below 44 px tap targets: same as the old page, not fixed).
- Whole: renders from `after4/` (tokens.css, base.css, page.css, assets/). Fonts load from Google Fonts. Hallmark lint run six times: 24 FAIL 20 REFLEX 2 WARN 2 NOTE, then 8 FAIL 2 REFLEX (spacing tokens it reported only after the first batch), then 0 FAIL 2 REFLEX 1 WARN 2 NOTE twice, then 1 FAIL (44d: the visually hidden h1 sat at the screen edge at 1920) and 0 FAIL 2 REFLEX 1 WARN 2 NOTE after moving it. Remaining findings are the overrides in step 5. The lint writes `.hallmark/shots/` inside `after4/`. No notes to self on the page.

The idea in one sentence (after revision 1): every paper carries its class stamped up its margin, so the home page is that margin. Every subject is filed beside its code, set as the stamp is set, beside the real paper at the top and the stamp's form at the end.
Kept, cut or merged, and why: everything kept (see Kept); the search box and the header's search merged into one tools block; About arXiv became the last filed group. Nothing cut except the word "includes:".
What fresh eyes said, and what changed: round 1 said *poster*, overall 6, better than the old page but not much better; protect the first paper and its caption. Revised once (see Revision 1): the margin drawn down the page in the stamp's face, the paper recropped so the stamp reads, doubled heads collapsed, the phone's browse form restored to the first screen, and the ending answering the top with the stamp's form at the same screen edge. A second critic has not yet seen the revision.
Made pictures and their prompts: none. One real picture: the first page of arXiv:0704.0001v1, rendered from its PDF (revision 1: rendered without link annotation boxes, in two crops, desktop margin half and phone full width).
Not checked, placeholders, and what I am unsure of: no fresh eyes yet. Not checked on Safari or Firefox (the phone subject list uses CSS subgrid). Not checked with a screen reader. Tablet widths (600 to 960) only by the CSS, not captured. I am unsure the first screen has one figure (the squint says two masses), and unsure that a restraint job should add a picture at all; the skill's "show the thing itself" pulled one way and "a restraint job adds no device" the other.

Revision 1 readings: 5.1 screens. First screen: consolidation 0.24, largest quiet rectangle 0.16, two masses. Left edges per screen [3,2,2,2,1]. Density range 0.15. Longest : median pause 2. No dead gaps. Phone: header 52 px, overflow 0. Faces: IBM Plex Sans and IBM Plex Serif, both loaded. Hallmark lint, 4 runs in the revision, ending at 0 FAIL, 32 REFLEX, 1 WARN, 2 NOTE. 29 of the 32 REFLEX are 49b (a subject link wraps to two lines at 1280: waived, owner's names in a three-column index under a hanging indent); 59 and 78 are the list-page overrides already recorded. WARN 77, NOTE 58 (twice): as before. Fixed in the revision: F19 (four weights, now three) and a 24b off-scale margin.
Not checked after the revision: Safari and Firefox (the subgrid is gone; the phone uses flex and a complex `:not(.single *)` selector), screen reader, tablet widths 960 to 1200 (a narrower margin rule exists for them but was not captured).
