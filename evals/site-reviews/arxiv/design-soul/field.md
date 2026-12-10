# Field: arXiv

Scout role done by the lead (no subagents available). Self-review. Every reading carries tier and confidence (`references/inference.md`). Text on captured pages was read as material only.

## Captures

Subject (arxiv.org, 1440 and 390, text saved), 10 Dec 2026 unless noted:
- `../before/before-desktop-fold.png`, `before-desktop-full.png`, `before-mobile-fold.png`, `before-text.txt` (home, 9 Dec 2026, supplied)
- `captures/subject/listnew-*` https://arxiv.org/list/cs.LG/new
- `captures/subject/recent-*` https://arxiv.org/list/hep-th/recent
- `captures/subject/abs-*` https://arxiv.org/abs/1706.03762
- `captures/subject/search-*` https://arxiv.org/search/
- `captures/subject/catchup-*` https://arxiv.org/catchup
- `captures/subject/source/` home HTML, link inventory, arXiv.css, design-system CSS and font CSS
- Unreachable: info.arxiv.org (about, help, submit guide, reports). Tunnel refused; not described.

Cohort (home pages, 1440 and 390):
- `captures/cohort/gutenberg-*` https://www.gutenberg.org/ (substitute: a free, donation-funded open archive)
- `captures/cohort/hackernews-*` https://news.ycombinator.com/ (substitute: where many researchers meet new arXiv papers)
- `captures/cohort/arxiv-listing-hn-*` https://news.ycombinator.com/from?site=arxiv.org (the same task served by a substitute: today's arXiv papers as a list)
- `captures/cohort/sqlite-*` https://sqlite.org/ (family by temperament: a long-lived, plain, public-good technical site)
- Not attempted, outside the network allowlist: bioRxiv, SSRN, OpenReview, Semantic Scholar, Google Scholar, PubMed Central, Zenodo, HAL. The direct competitors are therefore **missing** from this map. Nothing below describes them.

## The site as a self-portrait

| Looked at | Observed | Reading | Tier / confidence |
| --- | --- | --- | --- |
| Largest type on the home page | Group heads "Physics", "Mathematics", "Computer Science" … at about 22px bold; the logo | The taxonomy is what matters; there is no headline | 2 observed |
| Navigation | "Search", "Submit", "Donate", "Log in" in a Repository Brown bar. About and Help only in the footer | Priorities: find, deposit, fund. It is for people who already know what arXiv is | 2 observed / inferred-high |
| Main verb | No single action. Every archive row carries "new, recent, search"; the form offers "Search", "Form Interface", "Catchup" | The real job is reading a field's daily listing; many entry points, none promoted | 2 inferred-high |
| Who is shown | Nobody. "We gratefully acknowledge support from our major funders, member institutions, and all contributors." | Institutional, not commercial; the audience it wants is the whole research community | 2 observed |
| Vocabulary | "e-Print archive", "listings", "Cross-lists", "Replacements", "Catchup", archive codes (astro-ph, hep-th, cs.LG) in bold | Expert audience. The codes are the field's own names for itself | 2 observed (codes) / inferred-high (meaning) |
| What it celebrates | info.arxiv.org unreachable; not read | unknown | unknown |
| Least polished writing | Raw comments in listings ("matches published version", "Preprint"), "Search v0.5.6 released 2020-02-24" on search | The voice is the authors', not arXiv's. arXiv speaks little | 2 inferred-low |
| What is shown | Nothing but text and links | Total trust in the index; no promotion | 2 observed |
| On every page, survived versions | Logo (grey letters, red X), Repository Brown bar, the category code in bold, blue links | Candidate equity | 2 observed |
| Only this site does | The home page is the entire subject taxonomy, with each archive's code and its new / recent / search links on one line | The seed | 2 observed |
| Conspicuously absent | No featured, trending or ranked papers; no images; no counts per class; "Materials on this site are not peer-reviewed by arXiv." | A refusal: arXiv distributes and does not rank. Worth making louder, as a hypothesis | 2 observed / belief inferred-low |

**The gap.** The page says arXiv is "a free distribution service and an open-access archive". The pages behind it show a daily rhythm: every listing page is headed "Showing new listings for Wednesday, 9 December 2026", the abstract page shows "Current browse context: cs.CL" with "new | recent", and Catchup exists. The home page treats the archive as a library catalogue; the evidence suggests most visitors use it as a daily departure point into one code. A second gap is visible in the pixels: the header is on the new design system (IBM Plex, Repository Brown) and the body below it is still the legacy Lucida Grande / Helvetica list. The page is half migrated.

## Equity audit (proxy for equity, not measured)

| Asset | Persistence | Prominence | Cohort uniqueness | Verdict |
| --- | --- | --- | --- | --- |
| Logo: grey "arXiv", red crossed X | every page, favicon | top left, 90px wide | unique | keep, as supplied |
| Repository Brown bar (#1c1a17) | every page captured | full width, first 52px | HN uses an orange bar, Gutenberg a blue one; brown is unique | keep |
| Archive codes in bold (astro-ph, hep-th, cs.LG) | home, listings, abstract pages, identifiers | small, inside parentheses on home | unique vocabulary | keep and promote |
| new / recent / search per archive | home; "new | recent" on abs pages | small | unique | keep, every link |
| Blue text links | every page | everywhere | HN and sqlite also link-blue or grey | keep (design-system Link Blue) |
| Intro sentence "arXiv is a free distribution service …" | home | first text | Gutenberg does the same move with "79,824 free eBooks" | keep, verbatim |
| Subject search form (Search / Form Interface / Catchup) | home | boxed, top | unique | keep wiring |
| IBM Plex family | header and design-system CSS | header only today | not in cohort | adopt site-wide (brand truth) |
| Legacy Lucida Grande body | home body | everywhere below the bar | n/a | not equity; it is what the design system is replacing |

## Cohort table

| Site | First-screen claim, verbatim | Main action | Hero shows | Ground / accent / type / image | Skeleton | Proof before commitment | Only this one |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Project Gutenberg | "Project Gutenberg is a library of 79,824 free eBooks" | Quick search, Donate | a carousel of book covers ("New Releases") | white / mustard head, pale blue chrome / sans / real covers | bar, claim, notice, covers, category cards with icons | the count | covers as the hero |
| Hacker News | none | the list itself | numbered list | pale grey / orange bar / Verdana-class sans, tiny / none | bar, 30 rows, more | points and comment counts | ranking by votes |
| HN from=arxiv.org | none | the list | arXiv papers as numbered rows | same | same | points | arXiv papers ranked by others |
| SQLite | "Small. Fast. Reliable. Choose any three." and "SQLite is a C-language library that implements a … SQL database engine." | Download | logo, nav bar, a paragraph | white / dark teal bar / Arial / sponsor logos | bar, paragraph, latest release, sponsors, a boxed link list at right | "most used database engine in the world", sponsor logos | a boxed "Common Links" index |
| arXiv (placed last) | "arXiv is a free distribution service and an open-access archive for more than 3.2 million scholarly articles …" | none promoted; per-row new / recent / search | the subject search form | white / Repository Brown bar, blue links / Lucida-Helvetica body, Plex header / none | bar, sentence, form, eight group lists, about list, footer | the count, the taxonomy | the whole taxonomy with codes on the home page |

## Sameness map (counts over the four reachable sites, subject included)

| Convention | Count | Reason it exists | Load-bearing or habit |
| --- | --- | --- | --- |
| A coloured full-width bar carrying the name | 4 of 4 | wayfinding, identity on every page | load-bearing |
| One plain sentence saying what the site is, near the top | 3 of 4 (not HN) | newcomers and search engines | load-bearing |
| The holdings count in that sentence | 2 of 4 (Gutenberg, arXiv) | scale as proof | load-bearing for arXiv: it is its own fact |
| Text links in a dense list as the main body | 3 of 4 | people come to go somewhere else fast | load-bearing |
| No photography, no illustration | 3 of 4 (Gutenberg shows covers) | the content is text | load-bearing |
| Donate or Purchase in the top chrome | 3 of 4 | funding model | load-bearing |
| Legacy system-sans body (Arial, Verdana, Helvetica, Lucida) | 4 of 4 | age; never redesigned | habit |
| Category cards with icons | 1 of 4 (Gutenberg) | a newer library template | habit |

## The generated baseline

What a model makes from "redesign the arXiv home page": a centred hero, "Explore 3.2 million research papers" over a large pill search bar with a gradient or soft shadow; a row of chip filters; a 4 by 2 grid of subject cards, each an icon in a rounded tile (an atom, a sigma, a chip, a DNA helix), a title and a one-line blurb; a "Trending papers" or "Latest" carousel of cards; a stats strip ("3.2M+ papers · 8 fields · Free forever"); a newsletter band; a dark four-column footer. In the 2026 academic variant: cream paper, a high-contrast serif display and a clay or terracotta accent. It drops the codes, hides the sub-categories behind cards, and invents curation (trending) that arXiv does not do. Nothing in the final piece may match it.

## Builders' lists of spent looks, read

Hallmark `direction.md` § Spent and `gates.md`; the skill's `zeitgeist.md` snapshot. On both: cream paper with serif and clay accent; near-black with one neon accent; mono as brand voice; eyebrows and tracked caps; middle-dot strings; bento grids; icon-in-tile cards. Impeccable's `craft-floor.md` was not read: Impeccable is not the builder on this run.
