# Field: Hacker News

Field scout role done by the lead in sequence (no subagent tool). Self-review, labelled. Captured 9–10 December 2026.

## Captures
Subject (`captures/subject/`): `before/` home (9 Dec, given), `thread-*` (item 50826306, the #1 story's discussion), `item-*` (item 1), `guidelines-*`, `faq-*`, `show-*`, `ask-*`, `login-*`. Each has `-desktop-fold.png`, `-desktop-full.png`, `-mobile-fold.png`, `-text.txt`. Also read as source: `news.css`, `y18.svg`, `triangle.svg`, front-page HTML (scratch).

Cohort (`captures/cohort/`): `arxiv-listing-*` (arXiv cs.CR recent listing), `berkshire-*`, `sqlite-*`.
**Unreachable (proxy refused; not described):** lobste.rs, reddit.com/r/programming, slashdot.org, techmeme.com, tildes.net. The direct competitors a reader would name are all in this list, so the cohort below is substitutes and kin (plain-text, long-lived, index-first sites), not rivals. That is the largest hole in this field reading.

## Self-portrait (tier 2 unless marked)
| Look at | Observed | Reading | Tier / confidence |
| --- | --- | --- | --- |
| Largest type on home | None is larger than another: every title is Verdana 10pt (11pt on phones). "Hacker News" bold in the orange bar is the only emphasis. | No story is allowed to be more important than its rank says. | 2, observed |
| Navigation order | `new | past | comments | ask | show | jobs | submit`, then `login` right. No "about", no sign-up, no pricing. | Built for people already inside. Reading and contributing are the product; `submit` is in the main nav. | 2, observed |
| Main verb | There is no call to action. The verbs are the vote triangle and the title link. | Business model is not sold here (YC is in the footer: "Apply to YC"). | 2, observed |
| Who is shown | Usernames only (`by charlieok`). No faces, no avatars. | Contributions are judged by content, not person. | 2, observed |
| Vocabulary of the docs | Guidelines: "anything that gratifies one's intellectual curiosity"; "Please don't do things to make titles stand out, like using uppercase or exclamation points"; "the site name will be displayed after the link"; "Write your text yourself—HN is for sharing between humans." | The house rules are typographic rules. The plainness is policy. | 2, observed (guidelines-text.txt) |
| FAQ on ranking | "The basic algorithm divides points by a power of the time since a story was submitted." | Rank is the one piece of hierarchy, and it is earned by votes against time. | 2, observed (faq-text.txt) |
| What is shown | Nothing but text. One 18px mark. | Total trust that the links carry the page. | 2, observed |
| On every page | Orange `#ff6600` bar, white-bordered Y mark, `#f6f6ef` ground, Verdana, gray subtext, the triangle, pipe-separated links. | Candidate equity. | 2, observed |
| Only this one does | Site domain in parentheses after every title, gray; rank numbers; `[pdf]`/`[video]` suffixes as convention; visited links go gray. | The list is a reading tool, with memory (visited) and provenance (domain). | 2, observed |
| Conspicuously absent | Images, thumbnails, avatars, ads in the list, dark mode, reply counts as badges, infinite scroll, a sign-up prompt. | A refusal, not a weakness. | 2, observed; "deliberate" is inferred-high |
| Least polished place | Mobile: 7pt-equivalent subtext scaled to 9pt; vote triangle 10px scaled 1.3 (tiny tap target); subtext contrast 3.54:1. Table layout; no landmarks; search input has no label. | The real voice: utility first, maintenance minimal. | 2, observed (news.css, render) |

**The gap.** The site says nothing about itself. The evidence says it is a reading instrument whose rules forbid emphasis. There is no gap between claim and product to close; the only gap is between the page and current access norms (contrast, tap targets, semantics). That is the commission if there is one.

## Equity audit (proxy for equity, not measured)
| Asset | Persistence | Prominence | Cohort uniqueness | Call |
| --- | --- | --- | --- | --- |
| Orange `#ff6600` top bar | Every page, favicon, YC brand | First thing, full width | None of the reachable cohort; widely recognised as HN's (inferred, not measured) | Keep exactly |
| Y mark with 1px white border | Every page, favicon | 18px | Shared with Y Combinator (family, tier 4) | Keep as served |
| `#f6f6ef` ground | Every page | Whole field | None in cohort | Keep |
| Verdana at small sizes | Every page | All text | None in cohort (arXiv/sqlite use Arial/Helvetica-class; Berkshire Times) | Keep |
| Gray subtext line under each title | Every list | Second line of each row | arXiv uses a similar meta line in black | Keep the form; fix contrast |
| Vote triangle | Every list and comment | 10px | Unique shape and placement | Keep; enlarge hit area only |
| Pipe-separated text nav | Header, subtext, footer | Constant | Berkshire uses none; sqlite uses tabs | Keep |
| Gray visited links | Front page | Behaviour | Browser default inverted to gray; arXiv keeps blue/purple | Keep (it is how readers track what they read) |
| Domain in parentheses | Every story | Small gray | Unique | Keep |

## Cohort table (reachable only)
| Site | First-screen claim / main action | Hero shows | Ground / accent / type / image | Skeleton | Proof before commitment | Only this one |
| --- | --- | --- | --- | --- | --- | --- |
| arXiv cs.CR listing | "Cryptography and Security / Authors and titles for recent submissions"; no CTA, links | The list itself | White / black header bar, blue links / Arial-class / none | header bar, title, date links, numbered entries | the entries | `[pdf, html, other]` per entry |
| Berkshire Hathaway | "Berkshire Hathaway Inc." with street address; no CTA | Two columns of links | White / navy, purple visited / Times / one GEICO wordmark | title, link list, ad line, note, legal | none needed | "we are unable to provide a direct response" |
| SQLite | "Small. Fast. Reliable. Choose any three."; Download | Paragraph + sidebar | White / teal nav bar / Arial-class / logo, sponsor logos | logo, tab bar, prose, release, sponsors, link box | sponsors, "most used" | the italic three-word motto |
| *Hacker News (placed last)* | none; the list | The list | `#f6f6ef` / `#ff6600` / Verdana / none | bar, 30 rows, More, footer links, search | points and comment counts on each row | domain in parens, rank, triangle |

**Shared conventions (n = 3 reachable kin + subject):**
- 4 of 4 open on the content itself, no hero. Load-bearing: people come for the listing.
- 4 of 4 use a system face, no web font. Load-bearing for speed and longevity; also habit.
- 3 of 4 use a coloured top bar as the only colour block (arXiv, sqlite, HN). Load-bearing: wayfinding.
- 3 of 4 show no imagery in the working area. Load-bearing for an index.
- 4 of 4 show visited-link state. Load-bearing: reading memory.
- 3 of 4 have no explicit call to action. Habit of long-lived institutional sites, and correct for returning readers.

## Generated baseline
Asked for "a redesign of Hacker News" with no direction, a model produces: a dark or white card feed, each story a rounded card with favicon or OG thumbnail, upvote as a pill button with a count, author avatar circle, relative time with an icon, tabs as segmented pills (Top / New / Ask / Show / Jobs), an orange gradient accent, Inter or a grotesque at 15–16px, generous padding showing 6–8 stories per screen instead of 30, a sticky header with search field and "Sign in" button, dark-mode toggle, and possibly an "AI summary" chip per story. It is a Reddit/Product Hunt average. Its cost: 4× less information per screen, emphasis the guidelines forbid, and loss of every equity asset above except the colour.

## Zeitgeist read (builders' spent-look lists)
Read: Impeccable `new-work.md` calibration and `reference/craft-floor.md` (see `soul.md` for verdicts); Hallmark not used, its lists not applied. Snapshot in `zeitgeist.md` used as fallback; no live gallery or press reachable.
