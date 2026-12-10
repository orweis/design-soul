# Score: Berkshire Hathaway Inc., official home page

Opens with: the content itself (the letterhead, then the first entries of the index)
Body: list (sixteen links in the owner's two-column table)
Scope: restraint job
Copy: fixed as the owner wrote it. Reordered and set, never rewritten. The owner's own oddities (".(including", "our WEB page", the capitals of the GEICO line) are kept word for word.

## 1. Look

`design-soul-4/before-*` from the live page, 10 December 2026. One screen, one section, Times New Roman throughout, navy text (#000080), purple links (#800080), red visited links (#ff0000), three grey `<hr>` rules. Readings: empty share 0.74, consolidation 0.23, 6 left edges in the one frame, footer note runs 206 characters a line. On the phone the page is the desktop table squeezed: two columns of 1.9 words a line, the "Updated" notes stranded, the header fine.

### Material (ten facts, no adjectives)

1. The page is headed by the company's name, its street address (3555 Farnam Street, Omaha, NE 68131) and the words "Official Home Page".
2. It holds sixteen links in a two-column table, and nothing else above the rule: no search, no menu, no picture, no script beyond analytics.
3. Four links carry a dated line, "Updated <date>": News Releases (1 Dec 2026), Annual & Interim Reports (7 Nov 2026), Annual Meeting Information (4 Dec 2026), Greg Abel's letters (28 Feb 2026), Warren Buffett's letters (22 Feb 2025).
4. The first link, top left, is the announcement of Warren Buffett's death, published 1 December 2026, with a tribute from Greg Abel (news release list, 1 Dec 2026).
5. Five of the sixteen links are letters: Greg Abel's, Warren Buffett's, the 50th Anniversary letters from Buffett and Munger, Charlie Munger's Wesco letters, and an archived message from Buffett.
6. Its one advertisement is for a subsidiary: GEICO's logo (a 75 × 15 GIF) and, in capitals, "FOR A FREE CAR INSURANCE RATE QUOTE THAT COULD SAVE YOU SUBSTANTIAL MONEY", with a phone number.
7. It tells visitors to write to the address above and that, "due to the limited number of personnel in our corporate office, we are unable to provide a direct response."
8. The copyright line reads 1977-2026.
9. The 2027 shareholder meeting is on 1 May 2027 ("More details to follow"), per the Annual Meeting page. (Not used on the page: not on the home page; restraint.)
10. The links point at plain HTML pages and PDFs on the same site, plus one long EDGAR query URL for SEC filings.

Native object: the letter, and the home page as the letter's letterhead with its enclosures listed below.
Its states: an entry with a date ("Updated …") and one without; unread (purple) and read (red, the owner's `vlink`); the one notice the office has put first.
The sentence only they say: "due to the limited number of personnel in our corporate office, we are unable to provide a direct response."

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The centred letterhead: name in large-and-small capitals, street address, "Official Home Page" | carry, centred, at greater size; it is the figure of the first screen |
| Times New Roman, navy ink, white ground | carry. Times New Roman named first, Tinos (metric twin) loaded as the fallback so it is the same face on machines without it |
| Purple links, red visited links | carry. Purple = a document to open; red = one you have opened. No other colours |
| Underlined links | carry |
| The owner's order of the sixteen links, row by row | carry, with one change: the first two (the announcement and the fraud warning) are lifted into one notice block above the table; every other link keeps its row and column |
| The "Updated <date>" lines | amplify slightly: set as a proper second line in the row, with a `<time>` element |
| The announcement of Buffett's passing, top left | amplify: the page's one exception, set larger directly under the letterhead |
| GEICO logo and the capitalised rate-quote line with phone number | carry, real GIF file, between the table and the note, centred as the owner has it |
| The note about writing to the address and not replying | amplify a little: set at reading measure as the page's closing line, answering the letterhead |
| Legal Disclaimer link, copyright 1977-2026 | carry |
| Three grey rules | carry two (under the letterhead, above the closing note); the third is replaced by distance |
| Bullets before each link | retire, replaced by distance: rows on an even pitch in two columns; bullets added nothing a gap does not |
| Working controls | there are none on the old first screen except the links themselves; every link kept and ticked (16/16, plus GEICO, disclaimer) |
| Analytics script | retire: not a visitor-facing thing, and an unofficial concept must not report to the owner's analytics |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| All sixteen link labels, verbatim | home page HTML | 10 Dec 2026 |
| The five "Updated" dates | home page HTML | 10 Dec 2026 |
| "December 1, 2026" as the date of the announcement | news/2026news.html, first entry | 10 Dec 2026 |
| Address 3555 Farnam Street, Omaha, NE 68131 | home page | 10 Dec 2026 |
| GEICO line and 1-888-395-6349, 24 hours a day | home page | 10 Dec 2026 |
| The comment note, verbatim | home page | 10 Dec 2026 |
| Copyright © 1977-2026 Berkshire Hathaway Inc. | home page | 10 Dec 2026 |
| All link targets (absolute URLs on berkshirehathaway.com, and the EDGAR URL) | home page HTML | 10 Dec 2026 |
| geicoimg.gif, 75 × 15 | https://www.berkshirehathaway.com/geicoimg.gif | 10 Dec 2026 |

## 2. The idea

The one fact true here and of no rival: Berkshire speaks to its owners in signed letters from one address in Omaha, and says on its own home page that it will not answer back. No other company of its size has a home page that is a letterhead over a list of documents.

| Candidate (truth → what the page does) | Kind: layout / material / behaviour | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. Berkshire writes letters from one address → the page is a letterhead with its enclosures listed below, in the owner's order | layout | "It's their letterhead, and under it the list of what's enclosed." | No: a rival's home page is a brand site with a hero; none is a letterhead | 9 (table: two-column enclosure list; button: an underlined title; quotation: the owner's own note; number: a dated line; empty state: an entry with no date simply has no second line; picture: the GEICO mark, the only one the owner prints; section break: the letterhead's rule; footer: the note pointing back "to the address shown above"; phone: one column in the owner's reading order; last screen: the note answering the letterhead. Price: none) |
| B. Every link says when it was last updated → the page is a dated register, date column first | material | "It's a register: date, then document." | Partly: any news index is a dated register | 5 (fails on the eleven undated links, which become a column of dashes) |
| C. A small office that will not reply → the page only goes somewhere: no menus, no scripts, one click to each document | behaviour | "Every word is a door; there is nothing else." | Partly: a plain link list fits any minimal site | 4 (says what the page lacks, decides little about how it looks) |

This skill's habits the chosen idea uses: "the page is a file or a record" in a softer form (a letterhead and a list of documents). The subject's reason: the page already is one, and has been since the 1990s; the restraint job keeps it. No mono, no left line with dots, no dark cut, no giant word, no struck list. No pictures beyond the owner's one GIF: the subject's reason is that Berkshire publishes text and its home page has never shown a photograph; adding one would be adding a device to a restraint job.

Hallmark's "Spent" list names "cream, off-white or beige paper with a high-contrast serif". This page is pure white with Times New Roman because the owner's page is; Keep wins (builders.md: a colour or face on the Keep list).

A deal.json in the site folder offers three sketcher directions (nature study, physical practice, the subject's own documents). It is for sketcher subagents; I had none, so it was not used beyond noting that candidate A matches its first line.

Two-frame sketches made for: A and B (`design-soul-4/sketches/A-open`, `A-middle`, `B-open`, `B-middle`, `.html` and `.png`).
Chosen, and what it did with the middle frame: A. The middle frame (letters, governance, stock information, the GEICO line and the note) is still a letterhead's enclosure list and ends on the note that points back up to the address. B's middle frame was eight dashes in a date column: the idea died on the undated links.

## 3. The rules

- Shape: the letterhead, centred, and under it the enclosures in the owner's two columns; nothing boxed.
- Behaviour: each entry is a title that goes straight to its document, with its date line under it when the owner gives one.
- Limit: one face (Times New Roman / Tinos); navy ink, purple link, red visited, grey rule, and nothing else; no bullets, icons, boxes, cards, pictures other than the GEICO GIF, menus, motion, or new words.
- Signal (colour and its one meaning): purple means a document you have not opened; red means one you have (the owner's own `vlink`). These are conventions the owner set and they stay in their territory; there is no other accent.
- Voice, with one sentence in it: the owner's, verbatim and unchanged: "If you have any comments about our WEB page, you can write us at the address shown above."
- The one place the rules break: the announcement of 1 December 2026, set larger than every other entry and alone under the letterhead. The rule that picks it: whatever the office puts first in the table (top left). Today that is the announcement.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | letterhead as the figure, the notice under it, the first rows of the enclosure list |
| Navigation and its smallest control | the list is the navigation; the smallest control is the underlined title, with a 2 px navy focus outline |
| Where-you-are marker (long pages) | not needed: about 1.3 screens on desktop |
| Section headings | none added. Groups are made by distance only (copy is fixed; no new labels) |
| Break between sections | a hairline under the letterhead and above the closing note, as the owner had; between groups, a larger gap |
| List or table row | title at 19 px, its "Updated" date at 14 px 4 px below, 26 px to the next row; two columns 96 px apart |
| Buttons and links | underlined purple; red once visited; hover thickens the underline; focus a navy outline |
| Numbers and data | the dates, in `<time>` with the owner's wording ("Updated November 7, 2026") |
| Pictures | the GEICO GIF at its true 75 × 15, shown at 2x size crisp-edged? No: shown at true size ×1.6 with `image-rendering: auto` would blur; shown at native size, centred |
| Quotations and proof | the owner's closing note is the only quotation; it is the page's ending |
| Footer | Legal Disclaimer, copyright 1977-2026, then one quiet line: "Unofficial design concept. Not affiliated with Berkshire Hathaway Inc." |
| Phone layout | letterhead stays centred and fits on one screen with the notice; table becomes one column in the owner's row order |
| Last screen | the note "write us at the address shown above" set at reading measure under a hairline, answering the letterhead |

## 4. The score

This is a list page and a restraint job; the story and beats sections do not apply. Section 6 of `references/score.md` (lists) is used.

Source sections cut or merged, and why: none cut. The announcement and the fraud warning (row 1) are lifted into one notice block; the rest keep their rows.

Reference blocks: the whole page is a reference block; carried in the owner's shape.

### For a list page, in place of the story and the beats

The row (largest, smallest, where the eye lands, gap to the next): the underlined title at 19 px is largest and where the eye lands; the "Updated" date at 14 px is smallest, 4 px under the title; 26 px to the next row (inside-unit 4 : between-rows 26, about 1 : 6).
The groups (gap between groups against gap between rows; what starts a group): three groups by distance, following the owner's rows. (1) the notice: announcement and fraud warning. (2) rows 2 to 4 of the old table: the archived message, news, reports, meeting, SEC, operating companies (the company's records). (3) rows 5 to 8: the letters on the left (Abel, Buffett, 50th Anniversary, Wesco) beside BHE, governance, stock, sustainability. Between groups 64 px against 26 px between rows (about 2.5 ×); between letterhead and notice, and table and GEICO, 96 px. No labels; nothing starts a group but the gap.
The opening (real entries or real navigation): the letterhead, then the real notice and the first two rows of the table on the first desktop screen.
The one exception, and the rule that picks it: the announcement of Warren Buffett's passing, 26 px against 19 px, alone under the letterhead, with its date. Rule: the first item the office lists.
The ends: starts with the letterhead and address; ends with the owner's note "write us at the address shown above", which points back up to it, then the disclaimer and copyright.

### Space

First-screen studies made (three arrangements), and the one chosen: see section 5.
Grid: a 1040 px measure centred on the page; two columns of 472 px with a 96 px gutter. Lines: the left edge of column one, the left edge of column two, and the centre axis (letterhead, GEICO, note).
Distance tiers (inside a unit / between units / between sections): 4 px / 26 px / 64 px between groups, 96 px between the letterhead, the notice, the table and the closing.
Type stance (one size / two far apart / calm headline) and the sizes: one size for the list (19 px), with the name in the letterhead the only large thing (60 px capitals over 46 px small capitals); 26 px for the one exception; 14 px for dates and the GEICO line.
First screen: figure = the letterhead; emptiness = the field around it (above and to both sides, the top third of the screen); order of seeing: the name, the announcement, the two columns.

### What the visitor is shown

The one picture only this subject could have: none made. The page is better without one because Berkshire's home page is a document and its visitors come for documents; a photograph or drawing would be the first in the site's history and would be a new device in a restraint job. The letterhead set in type is the subject's own mark.
Real views of the thing itself, and where each sits: the documents are the thing, and every one is one click away; no thumbnail is shown.
Proof marks kept (logos, badges, faces), as real files: the GEICO logo, `after4/assets/geicoimg.gif`, downloaded from the site.
Medium and line: none made.
Palette: n/a.
Crop and frame: the GIF at its true pixels.
Never in them: n/a.
