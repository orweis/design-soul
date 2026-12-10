# Field: Project Gutenberg

Scout: the lead, in sequence (no subagents available). Self-review. Captured 10 Dec 2026 unless noted.

## Capture paths
Subject (`captures/subject/`): `home.html` (raw HTML), `about-*`, `book-1342-*`, `top-*`, `categories-*`, `search-options-*`, `new-releases-*`, `license-*`, `help-*` (each `-desktop-fold.png`, `-desktop-full.png`, `-mobile-fold.png`, `-text.txt`). Home: `../before/` (captured 9 Dec 2026).
Cohort (`captures/cohort/`): `arxiv-*`, `sqlite-*`, `hn-*`, `berkshire-*`.
Unreachable (proxy 403, 10 Dec 2026, not described): standardebooks.org, archive.org, openlibrary.org, librivox.org, en.wikisource.org, pgdp.net, fadedpage.com, gutenberg.net.au, hathitrust.org, manybooks.net.

The person and task as understood (assumed, tier 5 + tier 2 inferred-high): someone who needs a particular old book now, often one on the Most Popular list, and wants the text without paying or signing up.

## The subject as a self-portrait

| Look at | Observed (quote / element) | Reading | Tier · confidence |
| --- | --- | --- | --- |
| Largest type | Gold h1 "Project Gutenberg is a library of 79,824 free eBooks" | The size of the collection and that it is free matter most | 2 · observed |
| Nav order, what is missing | Search box first in the blue bar; About ▾, Frequently Downloaded, Main Categories, Reading Lists, Search Options. No sign-in, no account, no app | Finding a book is the whole job; there is no account to make | 2 · observed |
| Verb on the main action | "Go!" on Quick search; "Donate" (twice in the header: PayPal image and button) | Search is the sale; money comes only as donation | 2 · observed |
| Who is shown | No people. Covers of books. A late CEO named in a list item | The books are the customers' face; the organisation is volunteers | 2 · inferred-high |
| Vocabulary of docs | "eBook-No.", "LoC Class", "Release Date", "Credits … Online Distributed Proofreading Team", "Offline Catalogs", "roboting or crawling" | A librarian's and a volunteer's vocabulary; the catalogue record is first-class | 2 · observed |
| What it celebrates | New Releases row on top: ten books released Dec 3, 2026 in Portuguese, Finnish, Swedish, English, German, French; "New this month: we're giving out stickers!" | Proud of the steady making of new eBooks, not of the famous ones | 2 · inferred-high |
| Least polished writing | "WE'RE BAAAACK!!!! … the delay in turning the site back on has been very frustrating for us." | The real voice: candid, volunteer, unpolished, warm | 2 · observed |
| What is shown | Covers only (generated covers for many new releases, scanned title pages for others) | Trusts the books to sell themselves | 2 · observed |
| On every page | Logo (press engraving + blackletter-ish wordmark with gold P and G), blue header with search and Donate, footer links | Candidate equity | 2 · observed |
| Only this one does | Every book has a sequential number, from eBook #1 (The Declaration of Independence by Thomas Jefferson) to #80012 (released Dec 3, 2026); the numbers are in every URL and on every book page ("eBook-No. 1342") | Seed of the direction: the collection is an accession register 55 years long | 2 · observed |
| Conspicuously absent | No sign-up, no app, no reviews, no recommendations engine, no reader photos | A refusal worth making louder: "No fees, no registration" | 2 · observed |

**The gap.** The site says it is "a library of 79,824 free eBooks" and then looks like a generic content portal (icon tiles, a check-mark feature list, card panels). The evidence says it is a 55-year, volunteer-made, numbered register of books, still adding to the end of the list every week. The numbering, its most particular fact, is invisible on the home page: it lives only in link URLs.

## Equity audit (proxy for equity, not measured)

| Asset | Persistence | Prominence | Cohort uniqueness | Call |
| --- | --- | --- | --- | --- |
| Logo: wordmark with gold P/G and engraving of a hand press, on `#ddeaf0` | Every page, favicon (16px "PG") | Top-left, 192×120 | Unique among captured | **Keep as captured** |
| Gold `#9a772b` for the h1, matching the logo's initials | Home h1; logo | Largest type | Unique among captured | **Keep**, as the colour of numbers and the headline |
| Pale blue chrome `#7ebed0` / `#c7dde3` | Every page header | Full width bars | arXiv is black/red, HN orange, SQLite navy | **Keep** as the search band colour |
| Phrase "a library of N free eBooks" | Home h1; breadcrumb on book pages "79,824 free eBooks" | Largest | Phrase is generic in shape, specific in number | **Keep**, shortened to fit 7 words |
| Search first ("Quick search", "Go!") | Every page | Header centre | Common (arXiv, SQLite) | **Keep**, load-bearing |
| Cover rows (New Releases, Most Popular) | Home | Two large panels | Category-generic | Keep the content, change the form |
| Icon category tiles, check-mark list | Home | Mid page | Generic | Content kept, form dropped (no recognition value) |
| Open Sans | All pages | Everywhere | Generic | Drop (no recognition value; on Hallmark's banned list) |

## Cohort table (reachable substitutes; direct peers unreachable)

| Site | First-screen claim, main action | Hero shows | Ground / accent / type / images | Skeleton | Proof before commitment | Only this one |
| --- | --- | --- | --- | --- | --- | --- |
| arxiv.org | "arXiv is a free distribution service and an open-access archive for more than 3.2 million scholarly articles…"; Search, subject select | Nothing; a paragraph and a form | White, black bar, red logo X, system sans, no images | Intro, subject search, long subject index with new/recent/search links | The count; the index itself | Every subject has "new, recent, search" inline |
| sqlite.org | "SQLite is a C-language library that implements a small, fast, self-contained…"; Download, Prior Releases | Logo + "Small. Fast. Reliable. Choose any three." | White, navy bar, Helvetica-like sans, sponsor logos | Intro, latest release with date, sponsors, common links box | Version 3.55.0 (2026-12-07); sponsors | Release number and date as the news |
| news.ycombinator.com | No claim; ranked list | Numbered list of 30 links | Beige `#f6f6ef`, orange bar, Verdana | Ranked list only | Points and comment counts | The ranked, numbered list is the page |
| berkshirehathaway.com | "Official Home Page"; links | Name and street address | White, navy serif, purple visited links | Two columns of dated links, GEICO ad, disclaimer | "Updated December 4, 2026" dates | Refuses design; plainness is the character |

Shared conventions (n = 4 substitutes + subject = 5):
- 5 of 5 put text, not pictures, in the first screen (only the subject shows covers, below the fold). **Load-bearing**: these are reference sites whose visitors come to find something.
- 4 of 5 lead with a search box or an index in the first screen. **Load-bearing**.
- 3 of 5 show a dated or numbered item as the news (SQLite release, Berkshire "Updated", HN rank). **Load-bearing** for a returning visitor.
- 5 of 5 use one coloured bar as chrome. **Habit**, though the subject's blue bar has equity.
- 0 of 5 use photography, testimonials or sign-up. The subject shares this; it is a refusal, not a gap.

Not seen and not counted: the direct ebook-library peers (all unreachable).

## Walk the task: "I need a free copy of Pride and Prejudice"
| Path | Entry | First decision | Proof before commitment | Ends |
| --- | --- | --- | --- | --- |
| gutenberg.org (current) | Home, search box in header or Most Popular cover #1 | Type or click the cover | The book page: "Read online now", "Download for free", EPUB3 23.7 MB, "Public domain in the USA." | A file or reading online, no sign-up |
| arXiv (substitute shape) | Search box | Pick a subject | Abstract page | PDF |
| Doing nothing / a bookshop | n/a | Pay | n/a | n/a |
Guesses about why people prefer one path are not recorded: no evidence.

## The generated baseline
The page a model makes from "home page for a free ebook library": a centred hero over a library-shelves photo or a cream ground, a serif display headline "Discover 79,824 free eBooks" with one italic word, a large rounded search bar, a horizontal carousel of cover cards with shadows, a grid of category tiles with line icons, three feature cards with check marks ("100% free", "No apps", "Since 1971"), a newsletter band, and a dark footer with the wordmark. **The current home page is already most of this** (icon tiles, check-mark list, cover carousels, card panels). That is the commission.

## Spent looks read from the builders
Hallmark `direction.md` Spent and `gates.md`; Impeccable `craft-floor.md` (not opened in full; names only). Saturated for this subject in particular: cream paper + serif + clay accent (the obvious "old books" look), paper grain, an engraving drawn as ornament, mono labels, eyebrows, bento tiles, icon category grids.
