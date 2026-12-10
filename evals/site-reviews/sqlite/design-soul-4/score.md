# Score: SQLite home page (sqlite.org)

Opens with: a working tool (the real navigation, search, the download line and the index of common links)
Body: list (a documentation index), with the owner's two-paragraph statement on top
Scope: restraint job
Copy: fixed as the owner wrote it. Reordered and set; no sentence rewritten. The only new words are the footer line the brief requires and a "Menu" label for the phone.

## 1. Look

`design-soul-4/before-*` captured from https://sqlite.org on 2026-12-10. One screen, Verdana (falls back to a Liberation/DejaVu sans here), a teal nav band, the intro running 87 characters a line across 1110px, a boxed "Common Links" sidebar on the right holding 26 links in a two-level bulleted list, a "Latest Release" line with two grey system buttons, and four sponsor marks centred in a 2x2 block that leaves the lower left of the screen empty. Sponsor order is shuffled by a script on every load.

### Material (ten facts, no adjectives)

1. SQLite is a C-language library; it has no separate server process and reads and writes ordinary disk files (about.html).
2. A complete database (tables, indices, triggers, views) is one file on disk; the file is bit-for-bit identical on 32/64-bit and big/little-endian machines (about.html, lts.html).
3. The file format has been read by every release since 3.0.0 (2004-06-18) (fileformat2.html).
4. The latest release is 3.55.0, dated 2026-12-07 (home page).
5. The developers plan to support SQLite through the year 2050 (lts.html).
6. The library is about 155.8 KSLOC of C; the project has 590 times as much test code, 92053.1 KSLOC (testing.html, as of 3.42.0).
7. 100% branch test coverage; four independent test harnesses (testing.html).
8. The code is in the public domain; contributors sign affidavits, kept in a firesafe at Hwaci (copyright.html).
9. It is found in every Android device, every iPhone, every Mac, every Windows 10/11 installation, every Firefox, Chrome and Safari (mostdeployed.html).
10. The home page is a hand-made index: 26 links in a two-level list, a version line, and four sponsors shuffled at random on each load (home page source).

Native object: for this page, the index of the documentation. For the subject, the single database file.
Its states: the link unvisited (teal), visited (plum #734559), hovered (wheat background); the release newest and prior.
The sentence only they say: "Small. Fast. Reliable. Choose any three."

### Keep

Old first screen, every link and control, to tick off in the build: logo (home), motto, Home, About, Documentation, Download, License, Support, Purchase, Search; intro links small, fast, self-contained, high-reliability, full-featured, most used, More Information..., source code, public-domain; Version 3.55.0, Download button, Prior Releases button; SQLite Consortium; four sponsor marks; 26 Common Links.

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The feather logo, top left, at about 200px wide | carry, real SVG from the site, same place, same size |
| "Small. Fast. Reliable. / Choose any three." in italic at top right | carry, same place, same italic, a little larger |
| The teal nav band (#044a64) with white links and Search at the right | carry; Search becomes a working field in the same corner, posting to the site's own search |
| One screen; the whole home page fits on a laptop without scrolling | carry: the desktop page stays one screen plus the sponsors |
| The Common Links index, 26 links, nested | amplify: the box is removed and the index gets the width it needs, grouped by space using the owner's own nesting (SQL Syntax heads its functions, C/C++ Interface Spec heads its two, Other bindings heads four) |
| Common Links sits on the right | carry the side (it stays the right-hand mass) |
| The intro statement, the owner's words, with its run of inline links | carry, set at a readable measure (about 70 characters) |
| "Latest Release: Version 3.55.0 (2026-12-07). Download / Prior Releases" | amplify: the one exception, set larger than anything else on the page |
| Sponsors and Consortium line, four real marks, shuffled each load | carry, real files, one even row, still shuffled on load |
| Verdana, underlined teal links, plum visited links, wheat hover (site CSS) | carry all four; wheat hover is theirs and odd, kept |
| Grey system buttons | retire, replaced by the same words as plain teal links with the band's colour as a fill on Download only |
| The box around Common Links | retire, replaced by distance and its own heading |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| Motto "Small. Fast. Reliable. Choose any three." | home page | 2026-12-10 |
| Intro paragraph and public-domain sentence, verbatim | home page | 2026-12-10 |
| Version 3.55.0 (2026-12-07), links to releaselog/3_55_0.html | home page | 2026-12-10 |
| Sponsors: Bloomberg, Bentley, NDS, Expensify, with their hrefs and logo files | home page source | 2026-12-10 |
| "SQLite is made possible in part by sponsors and SQLite Consortium members, including:" | home page | 2026-12-10 |
| All 26 Common Links and their targets | home page source | 2026-12-10 |
| Nav links and their targets; search posts to /search | home page / site nav | 2026-12-10 |
| Colours #044a64, #734559, #0482c4, wheat hover; font Verdana | sqlite.css | 2026-12-10 |
| Facts 1-9 of the Material list | about, lts, testing, copyright, mostdeployed, fileformat2 | 2026-12-10 (used in the score only; none goes on the page) |

## 2. The idea

The one fact true here and of no rival: the home page itself is small, fast and plain, and its visitors come to it as a switchboard to the docs and the download. The library's motto describes the page as well as the code.

| Candidate (truth → what the page does) | Kind | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. Small, fast, reliable → the page stays one plain screen; only the newest release is large. | layout | "It's still the one-screen index, easier to scan, and the new version is the big thing." | No: Postgres and MySQL homes are marketing pages; this one is only true of a page that already is one screen | 8 (table: n/a no table; button: the band's colour, plain words; quotation: none, carried as owner's sentence; number: version is the exception; empty state: n/a; picture: logo + marks only; break: space; footer: one line; phone: one-row header and index; last screen: sponsors row answering the logo) |
| B. A database is one file → the page is laid out as that file: numbered pages, page 1 the header. | material | "The home page is drawn as an SQLite file, page by page." | No, but it needs explaining | 5 (links become cells in boxes; the index read worse; button, footer, quotation forced) |
| C. Built to last to 2050 → every item on the page carries its date, and the newest is marked. | behaviour | "Everything has its date; the newest thing glows." | Half: any changelog page | 4 (the docs links have no dates on the home page; would need invented ones) |

This skill's habits the chosen idea uses: none of file/log, left line with dots, dark cut, struck list. "No pictures at all" is half-true: the page carries only the subject's own logo and its sponsors' real marks, because the old page did and a regular visitor would notice any made picture as the site having changed hands. "One giant word at the peak": the version number is the exception, set at about 56px, not enormous; the subject has such a word, because the newest release is the thing most visitors came for.

Two-frame sketches made for: A and B (`sketches/A-small-page.*`, `sketches/B-one-file.*`).
Chosen, and what it did with the middle frame: A. In B's middle frame the index became 24 equal boxed cells, which read worse than the old bulleted list and needed a sentence to explain why they were boxes. In A's middle frame the index is grouped by the owner's own nesting and reads faster than the old box. A is also the honest scope: the page is already right, the work is repair.

## 3. The rules

- Shape: the teal band (#044a64) and plain columns of text hung on three vertical lines; no boxes anywhere below the band.
- Behaviour: links are underlined teal, turn plum when visited and take a wheat ground on hover, as the site's own CSS does; groups gather by distance, headed by the owner's own parent link.
- Limit: one family (Verdana stack); no cards, icons, shadows, gradients, animation, made pictures or dark grounds; two sizes for text plus the one exception.
- Signal: teal #044a64 means "you can go here"; the only filled teal shape below the band is the Download control. Plum means "you have been here". Wheat means "under the pointer".
- Voice: the owner's, unchanged. "SQLite source code is in the public-domain and is free to everyone to use for any purpose."
- The one place the rules break: the latest release, set at about 56px with the only filled control below the band. Picked by rule: the newest entry of the release log.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | the whole home page: logo, motto, band, statement, the newest release, the index; one screen as before |
| Navigation and its smallest control | the band kept; Search becomes a real field in the band's right end, white on teal, posting to the site's search |
| Where-you-are marker (long pages) | none: the page is one screen; Home carries a lighter band tab (aria-current) |
| Section headings | the owner's parent links (SQL Syntax, C/C++ Interface Spec, Other bindings) head their groups, in the band's teal, at body size and bold |
| Break between sections | distance only: 8px inside a group, 28px between groups, 72px between the index and the sponsors |
| List or table row | one link per line on a 1.6 pitch, no bullets, no rules |
| Buttons and links | underlined teal, plum visited, wheat hover, 2px teal focus ring; Download is the one filled control |
| Numbers and data | the version and its date only; set in the text face, tabular figures |
| Pictures | the feather logo and four sponsor marks; nothing made |
| Quotations and proof | sponsors in one even row, shuffled on each load as before, with the owner's sentence above them |
| Footer | one quiet line: the unofficial-concept notice, in the motto's italic |
| Phone layout | header one row (feather mark, Search, Menu); statement, release and index follow in one column with the same three tiers at smaller values |
| Last screen | sponsors row under the index; the page ends on real marks as it began on the real mark |

## 4. The score

### The story

Not used: this is a list page (score.md section 6).

Source sections cut or merged, and why: none cut. "Latest Release" moved from below the statement to stand opposite it, because it is the most used line on the page. "Common Links" loses its box and becomes the body of the screen. The two statement paragraphs are kept together as one block.

Reference blocks: the Common Links index is the page; it is carried in the idea's shape (grouped by distance by the owner's own nesting). The sponsor wall is compressed to one even row below the index.

### For a list page, in place of the story and the beats

The row: one link, 16px Verdana, teal, underlined, on a 26px pitch. Largest: the group's head link, bold. Smallest: nothing smaller in the index. The eye lands on the first word of the link; there are no bullets to land on first.
The groups: 6 groups. Gap between rows 0 (the line pitch); gap between groups 28px, about three times the leading gap; a group starts with its head link in bold, or with nothing for the two unheaded groups (the owner's own top-level items), which are separated by space only. One way of grouping: space, no rules.
The opening (real entries or real navigation): the band with all seven links and a working search; the statement; the release line; the index. No headline, no promise.
The one exception, and the rule that picks it: the newest release, "Version 3.55.0 (2026-12-07)", set at about 56px with the only filled control, Download. Rule: whatever is newest in the release log.
The ends: the page begins on the real feather mark and ends on four real sponsor marks in one row at the same left edge, then a one-line footer.

### Space

First-screen studies made (three arrangements), and the one chosen: see section 5 below.
Grid: 12 columns in 1328px (56px margins). Three vertical lines: x=56 (logo, band, statement, sponsors), the index's first column, and the release column.
Distance tiers (inside a unit / between units / between sections): 8 / 28 / 72px on desktop; 6 / 20 / 48px on the phone.
Type stance (one size / two far apart / calm headline) and the sizes: one size, 16px for everything (running text 17px), group heads bold; the motto 18px italic; the one exception at 56px.
First screen: figure, where the emptiness is, order of seeing: see section 5.

### What the visitor is shown

The one picture only this subject could have: the feather logo, the site's own artwork, kept at its size. I made no picture. A regular visitor comes to this page for a link, and a drawing would be the first thing on sqlite.org in twenty years that was not text, a logo or a diagram in the docs. Someone could disagree: a to-scale drawing of 155.8 KSLOC of library beside 92053.1 KSLOC of tests would be true and only SQLite's, but it belongs on the testing page, not on the switchboard.
Real views of the thing itself, and where each sits: the thing is the library and its documentation; the page shows the newest release and the real index to the documentation in the first screen. "Try it live!" (the fiddle) stays in the first group of the index.
Proof marks kept (logos, badges, faces), as real files: Bloomberg, Bentley, NDS, Expensify, the site's own files, in one row, shuffled on load.
Medium and line: no made pictures.
Palette: white ground, near-black text, teal #044a64, plum #734559, wheat hover.
Crop and frame: logos at true proportions, even visual height, no frame.
Never in them: anything made.

## 5. Build

First-screen studies made (three arrangements), and the one chosen (`studies/s1-*`, `s2-*`, `s3-*`, side by side in `studies/studies-fold.png` and `studies/studies-squint.png`):
- S1: statement left, release right, index across the screen below in four columns. Squint: four masses, the index a grey carpet under two blocks; no one figure.
- S2: index as the large left mass, release and statement in a right column. Squint: one mass, but the figure is the index carpet and the release is squeezed into a narrow column; also reverses the side regulars know.
- S3 (chosen): statement and the newest release on the left, the index on the right where the old Common Links box stood. Squint: the version number is the one dark figure; the index is a calm grey column; the quiet sits right of the release and below it.
First screen: figure "Version 3.55.0"; emptiness the field between the release and the index (about 420 x 260px) running down into the space above the sponsors; order of seeing: the version, the logo and band, the index column.

Rough pass (whole page, real headings, blocks at true size): `studies/rough-*`. The page is 1.1 screens. The strip showed one frame, as the old page has. What moved: the statement measure was too narrow (44 characters, hyphen breaks in the owner's link words), so the left column was widened to about 72 characters; "The CLI (Command-Line Interface)" wrapped, so the index columns became two source-order columns sized to their longest entry; the sponsors were pulled back into the first screen, as on the old page.

Builder: Hallmark 2.0.0, custom route (`theme.mjs scaffold --custom`; the scaffold's tokens and base rules were folded into the page's single inline stylesheet and the two scaffold files removed). Brand inherited: Verdana, #044a64, #734559, wheat, white. Stamp, critique line and waivers at the top of the CSS.

| Builder finding | Why the subject wins |
|---|---|
| 58 (Floor) 154 words on one screen | The first screen is the owner's statement and the 26-link index, verbatim. builders.md: budgets apply to written copy. The waiver is rejected by the lint as a Floor gate; recorded here as a kept FAIL/NOTE. |
| 7b pure #fff paper and band ink | The site's own ground and band text (sqlite.css). Waived with `surface: absolute`. |
| 78 section heads at 16px, ask for ~52px | One-size stance of the old page; the only large thing is the newest release. Waived. |
| 77 three sections, "thin" sponsors section; asks for six to nine sections | Restraint job: the home page is one screen and stays one. Waived. |
| 59 gaps between sections under 120px | One-screen page; tiers are 8 / 28 / 72px. Waived. |
| F2 three-period ellipsis | "More Information..." is the owner's text. Left. |
| 26b no :disabled styling | There are no disabled controls. Left. |
| fonts: Verdana is not a web font | The site's face; no public host serves it. Fallback DejaVu Sans named. |
Fixed from the lint: select edge contrast (1.00:1, now a white border), Go button contrast (4.2:1, now white on #044a64), index links wrapping at 1024/1280 (columns sized to content, layout stacks below 1180), phone search field overflowing at 375, raw spacing lengths moved to tokens, :active states, meta description, band text colour.

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| rough | version number the figure; index a light column; gap between columns read as a gutter | one frame | widened statement, index columns to content, sponsors back above the fold |
| build 1 | index grid laid groups row by row, leaving a hole under "Features" | 1.2 screens, sponsors below the fold | two explicit source-order columns; sponsors back in the first screen |
| build 2 (final) | one figure (the version), two masses, quiet field right of and below the release | one frame, 1.1 screens; ground never changes, as on the old page | mid widths (921-1180) put the release beside the statement; phone index links padded to 44px targets |

Readings, read as a list page: left edges 1 to 2 per screen; 0 boxes below the band (was 1); no ruled rows; no dead gaps; phone header 60px with a menu; no sideways overflow. Consolidation 0.20 and quiet rectangle 0.13 are low; readings.md says a list or index page reads low there by nature, and the squint shows one quiet field. Characters per line 52 is an average over phone and desktop; the desktop statement runs about 72.

Self-check (not fresh eyes; questions 2, 3, 6, 7 read cold from the strip and squint):
- 2 Reach: the idea (one plain screen, only the newest release large) is the whole page; there is no lower frame for it to fail in. The intro paragraph could be lifted onto any page unchanged, but it is the owner's.
- 3 Figure: the version number; nothing else competes.
- 6 Tempo (list page): rows are calm and even, groups read by space, the one exception is unmistakable. Weakness: the two index columns are of unequal length and "Other bindings:" begins level with "Features", so the right column starts a line high against the left.
- 7 Ending: the page opens on the feather mark and ends on four real marks in a row at the same left edge. The ending is lighter than the opening; on a one-screen page that is a footer, not an answer.

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | restrained (overall 5; better than the old page, not much better) | 1. Rebuild the index as one grid: one head style, plain labels for the two unheaded groups, column 2 on column 1's rows, drop the duplicate Prior Releases. 2. Finish the bottom: close the gap under Download, restore a "Sponsors" heading, logos at one optical height across the measure, disclaimer in a real footer row. 3. One figure and a finished surface: quiet the search to one field, load a real face, thinner underlines, bind "high-reliability". | the release block | see "Revision 1" below |

### Revision 1

Draft captures kept in `design-soul-4/draft/`. Changes, first screen first:
- **Index (change 1, taken in part).** One rule for every group instead of four: the owner's own nesting, shown as the old page showed it, with children indented one step under their parent (SQL Syntax, C/C++ Interface Spec, Other bindings) and no bold anywhere. The critic also said the old page's visible nesting was lost; this restores it. Groups sit in a grid with shared rows ("Features" beside "Other bindings", "SQL Syntax" beside "The CLI"), on one 28px row pitch with one-row gaps. The duplicate "Prior Releases" left the index; it stays beside Download.
  *Declined:* new labels such as "Help" and "Project" for the two unheaded groups, and turning "SQL Syntax" and "C/C++ Interface Spec" into plain bold text. The copy is fixed as the owner wrote it; these are the owner's top-level items, and both parents are links on the old page. Making them plain text would add words the owner never wrote and drop two links.
- **Bottom (change 2, taken).** The sponsors moved into the left column directly under the release, closing the 145px gap. They have their own "Sponsors" heading back, as on the old page. The four marks are set to one optical height (Bloomberg 46, Bentley 38, NDS 34, Expensify 28px tall) in one row across the column, still shuffled on load. The disclaimer is now a footer row under a full-width hairline. Spreading the marks across the full 1328px measure was declined: under the index column they would sit apart from their sentence.
- **First screen (change 3, taken in part).** The search is one white field: the scope choice is joined to its left end and "Go" is gone (Enter submits; a visually hidden submit button remains for assistive tech). The version is now bold, so it is the darkest mass after the band. Underlines in the statement are thinner in tone and offset further. Inline links in the statement no longer break, so "high-reliability" stays whole.
  *Declined:* dropping the Documentation/Changelog scope, because it is a working control on the old page (Keep list); it was quieted instead. *Declined:* loading a different web face. Verdana is the site's own face (sqlite.css), it renders on the platforms most visitors use, and no public font host serves it. The capture machine lacks it, which is why the critic saw a DejaVu fallback. Replacing it with a hosted look-alike would retire a Keep item to fix a property of the test machine. *Declined:* a "Release notes" link, because "Version 3.55.0" already links to the release notes.
- **Not changed:** the teal band still outweighs the version in the squint. The band is the site's oldest mark and is kept at its height and colour; the version was made heavier instead.
- **Mid widths and phone:** at 921 to 1180px the release stands beside the statement, then the index, then the sponsors. On the phone the order is statement, release, index, sponsors, footer.

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| revision 1 | band first, bold version second, index a calm two-column block with indented children; one mass (masses 1) | one frame, 1.1 screens; footer row under a hairline | as above |


## 8. Finish and summary

True / Kept / Readable / Whole, with what was found:
- True: every sentence on the page is the owner's (statement, motto, release line, sponsor line, link labels) plus the required footer and the phone "Search"/"Menu" labels, which the old phone page also had. The version and date are as read on 2026-12-10 and are the release's own date. No made pictures; logo and sponsor marks are the site's files.
- Kept: logo, motto, band with seven links, search (documentation and changelog on desktop; documentation only on the phone), the statement with its nine inline links, the release line with Download and Prior Releases, the Consortium link, four sponsor marks (still shuffled each load), all 26 Common Links in the owner's nesting, the site's link colours and wheat hover. Retired: the box around Common Links (replaced by distance), the grey system buttons (replaced by one filled Download and a plain link).
- Readable: text contrast is near-black on white and white on #044a64 (above 9:1); focus ring on every link and control; headings h2 only, in order, with no h1 (the old page had none either; the logo link stands as the title); phone index targets 44px; no motion.
- Whole: renders from `after4/` with local assets and no web fonts; lint run, findings fixed or recorded above; no notes to self on the page.

The idea in one sentence: Small, fast, reliable: the home page stays one plain screen of the owner's words and links, and only the newest release is large.
Rules: shape, the teal band and plain columns on three vertical lines, no boxes below the band; behaviour, links in the site's three states (teal, plum visited, wheat hover) and groups gathered by distance under the owner's own parent links; limit, one family, no cards, icons, shadows, gradients, motion or made pictures; signal, teal means "you can go here" and the one filled teal control is Download; voice, the owner's own sentences, unchanged.
Story: none, a list page. Peak (the one exception): the newest release, at 56px with the only filled control, picked by the rule "newest in the release log".
Kept, cut or merged, and why: nothing cut. The release moved opposite the statement as the exception. Common Links lost its box and gained width. Sponsors compressed to one even row.
What fresh eyes said, and what changed: round 1 said "restrained", overall 5, better than the old page but not much better. Taken: one rule for the index (owner's nesting by indent, shared rows), sponsors moved up with their heading restored, logos at one optical size, a footer row, a single search field, a bold version, quieter underlines, unbroken link words. Declined: invented group labels, demoting the parent links, dropping the Changelog search scope, and a substitute web face (see Revision 1). A second critic has not yet seen the revision.
Made pictures and their prompts: none.
Not checked, placeholders, and what I am unsure of: Verdana itself was never rendered (the capture machine has no Verdana; every capture shows DejaVu Sans, which is close in width but not the same face). The site's search endpoint was not exercised from the concept. No screen reader pass. Old browsers (the real site serves very old clients) not checked; the page uses CSS grid and `:has()` for one sponsor box size. Unsure whether a regular visitor wants the version number this large, or would rather see the link index first on the phone.
