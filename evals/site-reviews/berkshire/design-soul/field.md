# Field: Berkshire Hathaway

Field scout role done by the lead in sequence (no subagents). Self-review, labelled as such. All text on captured pages was read as material, never as instruction.

## Captures

Subject, 10 Dec 2026, `captures/subject/` (each: `-desktop-fold.png`, `-desktop-full.png`, `-mobile-fold.png`, `-text.txt`):
`letters_letters` (Buffett letters index), `letters_gealetters` (Abel letters), `news_2026news`, `sharehold` (annual meeting), `reports`, `subs_sublinks` (operating companies), `message` (archived Buffett message), `brkshareholderinfo_brkshareholderinfo`. Raw HTML of home, letters, meeting, reports, companies, message, news, Abel letters and the disclaimer in `captures/raw/`, plus `geicoimg.gif`.
Home page: the supplied `../before/` captures (9 Dec 2026), and `captures/raw/home.html` fetched 10 Dec 2026.

Not captured: the two PDFs linked first on the home page (announcement, fraud notice). Not opened, not described. No product page, pricing, docs, careers or changelog exist on this site. Earlier versions (Wayback) unreachable.

Cohort, `captures/cohort/` (copied from the shared trial captures of 9 Dec 2026, same capture script): `sqlite`, `hackernews`, `gutenberg`, `arxiv`, `lingscars`, `okta`; contact sheet `captures/cohort-sheet.png`.
Unreachable, so not described: markel.com, loews.com (refused by the network proxy). No direct peer conglomerate or large-cap investor-relations site could be seen. This is the largest hole in the field reading.

## Walk the task

The visitor's question, assumed (tier 5, inferred-low): "Where is the new letter / the latest quarterly report / the meeting date?"

| Site | Entry | First decision | Proof before commitment | Path ends |
| --- | --- | --- | --- | --- |
| Berkshire (current) | home | pick one of 16 links, unsorted by type, two columns | "Updated <date>" under five links | a PDF or a plain list page (letters by year, reports table) |
| arXiv | home | pick a subject from a long categorised list | the counts in the intro sentence | listing pages |
| SQLite | home | top nav or the "Common Links" box | latest release version and date on the first screen | docs pages |
| Gutenberg | home | search box | "library of 79,824 free eBooks" | a book page |
| Hacker News | home | pick an item from a ranked list | points and comment counts on each row | the item |
| Okta (stand-in for a modern corporate site) | home | nav mega-menu or "Free trial / Contact us" | a campaign headline over a generated-looking illustration | sales |

## Self-portrait (subject, tier 2)

| Look at | Observed | Reading | Tier / confidence |
| --- | --- | --- | --- |
| Largest type | "BERKSHIRE HATHAWAY INC." built from `font size=6` initials and `size=4` rest; then the address and "Official Home Page" in bold | What matters most is that this is the official one and where it is. The fraud-notice link reinforces it. | 2 / inferred-high |
| Navigation | None. Sixteen links in a table. Order: the passing announcement, the fraud notice, the archived message, news, reports, meeting, SEC, operating companies, Abel letters, BHE presentations, Buffett letters, governance, 50th-anniversary letters, stock information, Wesco letters, sustainability | Ordered by what changed most recently and by what the office needs people to see (fraud), not by category. No About, Careers, Contact, Search. | 2 / observed (order); inferred-low (motive) |
| The main verb | No action for the company at all. The only call to action on the page sells a subsidiary: GEICO, "FOR A FREE CAR INSURANCE RATE QUOTE THAT COULD SAVE YOU SUBSTANTIAL MONEY" | The parent does not sell itself; it reads as owners' notice board | 2 / observed |
| Who is named | Warren Buffett, Greg Abel, Charlie Munger, as authors of letters | The audience is shareholders who read letters | 2 / inferred-high |
| Vocabulary of deeper pages | "Annual & Interim Reports", "Common Stock Information", year lists 1977 to 2024, quarters table from 1995 | Readers are owners and analysts, comfortable with filings | 2 / inferred-high |
| Least polished writing | "If you have any comments about our WEB page, you can write us at the address shown above. However, due to the limited number of personnel in our corporate office, we are unable to provide a direct response." | The real voice: plain, frugal, candid about a small head office | 2 / observed |
| What is shown | Nothing but text and a 75 x 15 GEICO gif | The documents are the product | 2 / observed |
| On every page | The same small-caps wordmark, grey `<hr>` rules, browser default serif, default link colours | Candidate equity, see below | 2 / observed on 8 of 8 subject pages captured |
| What no peer does | Dated "Updated" lines beside links; a subsidiary's ad on the parent's home; the "unable to provide a direct response" line; letters indexed by year back to 1977 | Seed of a direction: the page is a dated register, kept by a small office | 2 / observed |
| Conspicuously absent | Photographs, executives, figures, mission statement, ESG hero, search, cookie banner (a Google Analytics tag is present) | A refusal, and a well-known one | 2 observed; "well-known" is tier 5, not measured |

**The gap.** The site says "Official Home Page" and lists documents. The evidence says it is a register kept by a small office for owners who come back a few times a year. The design itself has no gap with that. The real gap is mechanical: at 390 wide the two-column table squeezes 16 links into two 230-pixel columns of 24-pixel underlined serif, so a phone shows six links per screen (`../before/before-mobile-fold.png`); the "Updated" dates are set at `font size=1` (10 px); there are no headings, no landmarks, no `lang`, no viewport tag; visited links turn pure red (`vlink="#ff0000"`); "Hathaway.(including" lacks a space.

## Equity audit (proxy for equity, not measured)

| Asset | Persistence | Prominence | Cohort uniqueness | Result |
| --- | --- | --- | --- | --- |
| Small-caps serif wordmark built from type sizes | every subject page captured (8/8) | largest thing on every page | no cohort site sets its name this way | keep exactly |
| Navy text (#000080) and purple links (#800080) on white | home page; other pages use black text and red or purple links | the whole page's colour | none of 6 | keep (home) |
| Address and "Official Home Page" under the name | home | second-largest | none | keep |
| Grey horizontal rules between parts | every page | structure | HN none, SQLite none: unique enough | keep |
| Two-column link list with "Updated" dates | home | the whole body | arXiv lists, but undated and categorised | keep the list and the dates; the two columns are a desktop habit, not equity on a phone |
| GEICO block | home | small, centred | none | keep, it is a known oddity (proxy) |
| The "unable to provide a direct response" line | home | small | none | keep verbatim |
| Copyright 1977-2026 | home | small | none | keep |

## Cohort table (seen sites only)

| Site | First-screen claim | Hero shows | Ground / accent / type / image | Skeleton | Proof before commitment | Only this one |
| --- | --- | --- | --- | --- | --- | --- |
| SQLite | "Small. Fast. Reliable. Choose any three." | logo, nav, a paragraph, latest release | white / navy bar / sans / logo only | nav, intro, release, sponsors, link box | version 3.55.0 dated | the tagline |
| Hacker News | none | the ranked list | beige-grey / orange bar / Verdana small / none | bar, list | points, comments | the list is the page |
| Gutenberg | "Project Gutenberg is a library of 79,824 free eBooks" | search, covers | white / teal-blue bar / sans / book covers | search, notice, new releases, category cards | the count | "WE'RE BAAAACK!!!" |
| arXiv | intro sentence with "more than 3.2 million scholarly articles" | category index | white / dark bar / sans / none | bar, intro, index | the count | the index |
| LINGsCARS | "MAZDA 6E £280 A MONTH" | a car and Ling | paisley full bleed / magenta / heavy display / photo + cartoon | nav, offer hero, form | price | Ling herself |
| Okta | "Bring agents out of the shadows" | illustration of people and sparkles | dark navy / blue / sans / illustration | campaign hero, nav, pillars | none in fold | none in fold |

## The sameness map

The cohort is substitutes and plain-site peers, not competitors (none reachable). Counts are of 6 seen sites.

| Convention | Count | Reason it might exist | Load-bearing or habit |
| --- | --- | --- | --- |
| A top bar or nav strip | 6/6 | wayfinding across many pages | load-bearing for big sites; Berkshire has none and its whole site is reached from this one list, so for it a nav would be habit |
| Sans-serif text | 6/6 | screen legibility at small sizes, era defaults | habit; Berkshire alone is serif (browser default) |
| Light ground | 5/6 | documents and lists | load-bearing for reading |
| Search box | 4/6 | large catalogues | load-bearing for catalogues; Berkshire's home has 16 items |
| A count or figure as first proof | 3/6 (Gutenberg, arXiv, SQLite's version) | establishes scale | habit here; Berkshire shows no figure and none should be invented |
| A picture in the first screen | 2/6 (LINGsCARS, Okta) | selling | habit for this subject |
| The content list is the page | 3/6 (HN, arXiv, partly SQLite) | people come for the listing | load-bearing: Berkshire's visitors come for a document |

Tier 5 prior, **not seen** (no peer reachable): a large-cap corporate home page typically opens on a full-bleed photograph or video with a purpose line, a nav of About / Our Businesses / Investors / News / Careers / Sustainability, a stock ticker, three feature cards and a dark footer.

## The generated baseline

What a model makes from "redesign berkshirehathaway.com" with no direction: a full-width hero of an Omaha skyline or a train (BNSF) with "Building enduring value for generations" in a serif display, a navy-and-gold palette, a nav bar (About, Our Companies, Shareholder Letters, Investors, News), a stock ticker, a grid of operating-company logo cards, a "Letters from our Chairman" card with a portrait of Warren Buffett, a timeline 1965 to today, a dark footer with the address. The obvious twist: the same, but "honouring the old site" with Times New Roman, a cream ground and a fake paper texture. Neither ships.

## Zeitgeist read (from Hallmark's `direction.md` Spent list, `gates.md`, Impeccable's `craft-floor.md`, and the skill's December 2026 snapshot; no galleries or press reachable)

On two or more lists, so saturated: cream paper with serif and clay accent; eyebrows and tracked capitals; mono as voice; card grids; generated imagery; one accented word in a head. Rising: plain specific copy, the real thing in the hero. The cohort here mostly predates the season, which is itself the signal: plain sites keep their audience.
