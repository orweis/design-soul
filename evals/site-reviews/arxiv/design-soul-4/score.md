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

(filled in step 5)
