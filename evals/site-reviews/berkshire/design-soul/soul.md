# Soul statement: Berkshire Hathaway

Entry: current site, headless · 10 December 2026 · Confidence overall: medium on what the page is, low on why (no owner, no peer conglomerates reachable)

| Line | Statement | Tier | Confidence | Rests on |
| --- | --- | --- | --- | --- |
| Who, when | A shareholder, analyst or reporter who already knows the company, arriving a few times a year (letter in February, results each quarter, the meeting in May, and this month the passing of Warren Buffett) to fetch one document. Today they use this page, the SEC's EDGAR, and news coverage. | 2 + 5 | inferred-high (who), inferred-low (when) | the links offered, the "Updated" dates, the letters archive back to 1977 |
| The job | Find the newest official document, know it is the official one, and get it. | 2 | inferred-high | "Official Home Page", the fraud-notice link second, the dates |
| The belief | Hypothesis only: the head office stays small and the documents speak for themselves. Not to be put in copy. | 2 | inferred-high (that the office is small, they say so) / inferred-low (that this is a belief about design) | "due to the limited number of personnel in our corporate office, we are unable to provide a direct response" |
| The enemy | Not stated by the subject. The only thing the page warns against is fraud: "Fraudulent Claims Regarding Warren Buffett's Endorsements". Not used as drama. | 2 | observed | link text |
| The tension | One of the largest companies in the country, presented by a page a small office could keep by hand. | 2 + 5 | inferred-high (the page); size is tier 5 prior, not on the home page, so not used in copy | the HTML, the comment line |
| The one detail | The dated register: each link may carry "Updated <date>", and the most recent and most important sits first. A ledger of what changed, kept by hand. | 2 | observed | `home.html` |
| Only-ness | "The only large company home page that is a dated list of its own documents, kept by a small office, with a subsidiary's car insurance ad at the foot." Substituted: Markel, Loews, Fairfax (not seen, so unchecked); SQLite, arXiv, HN (no ad, no "Updated", not a company's owners' page). Holds for the seen cohort; unverified against peer conglomerates. | 2 + 3 | inferred-low | field.md |
| The refusal | No photograph, no portrait, no figure, no mission line, no nav bar, no search, no cookie banner. Missed by: a first-time visitor expecting a corporate tour; a journalist wanting a portrait; anyone wanting the stock price. | 2 | observed (current refusals) | home page |
| The feeling, in order | 5 s: this is the official Berkshire page and nothing else is trying to sell me. 30 s: the newest thing is first, and I can see when each item changed. Carried away: it was quick, and it is still the same page. | 5 | inferred-low | hypothesis |
| Voice | Plain, never curt. Candid, never confessional. Old-fashioned, never quaint or costumed. Welcome line (existing): "Official Home Page". Error line (in voice, for a 404; owner to confirm): "That page is not here. Every document we publish is listed on the home page." | 2 | inferred-high | the comment line |
| Equity to keep (proxy) | The small-caps serif wordmark built from type sizes; navy text and purple links on white; the address and "Official Home Page"; the rules; the "Updated" dates; the GEICO block; the comment line; copyright 1977-2026. All proxy, not measured. | 2 | observed persistence | field.md equity audit |
| Absent proof | Every figure, portrait, operating-company logo (other than GEICO's), date of the site's origin, visitor counts. Nothing on the page needs proof, because it makes no claims. | 2 | observed | |
| Life of the piece | Years. Seen a few times a year by each returning reader. | 2 + 5 | inferred-high | generator tag (IE8-era editor), copyright from 1977 |

## Position

- **Codes kept.** Light ground, text links, the documents as the page, the address as the contact, no nav. Everything a returning shareholder uses to find a document stays where it is.
- **The code broken.** The category's codes (photo hero, mission line, nav, ticker, cards) are already broken by the current page, and that refusal is its character. For a buyer of familiarity, here a shareholder of decades, the honest answer for the concept is **none new**: the page keeps its refusal and makes it work on a phone. If a sketch beats the current page for this audience it may break one more: the two-column table becomes a single dated register.
- **The claim.** Not a sentence. The page itself: the official documents, newest first, dated. (No copy line is added; the claim is made by arrangement.)
- **The demonstration.** The "Updated" dates and the order: the page shows what changed and when, which no peer's home page does.
- **The device.** The small-caps serif wordmark built from two sizes of the same capitals, and the dated line under a link. Both survive at favicon size (a "B" in the small-caps cut) and in monochrome.

Claim, demonstration and device are one idea: a dated register kept by a small office.

## Verdicts on the moment

| Current | Stage | Evidence | Verdict | Shows in | Because |
| --- | --- | --- | --- | --- | --- |
| Full-bleed photograph or video hero | saturated for corporate sites (tier 5, not seen in peers) | generated baseline; Okta 1 of 6 seen | refuse | the first screen is the name and the list | there is nothing true to photograph that a document-seeker wants |
| Mobile-first layout, real viewport | expectation | 5 of 6 cohort render a phone layout | ride | single-column register at 390 | the current page fails here |
| Reduced motion, focus visible, landmarks | expectation | both builders' floors | ride | focus ring on every link, `main`, `h1` | access |
| Cream paper, serif display, clay accent | saturated | both builders' lists | refuse | ground stays pure white, ink stays navy, links purple: the subject's own colours, not a paper costume | the obvious "honour the old site" twist |
| Eyebrows, tracked caps labels | saturated | both builders' lists | refuse | dates are sentence case in the body face | the existing "Updated" lines already do the labelling job plainly |
| Plain, specific copy | rising | snapshot | keep the convention (it is theirs) | every link text unchanged | the subject has done this for decades |
| Revival or display faces | rising | snapshot | refuse unless a sketch proves otherwise | wordmark stays a serif small-caps construction | the wordmark is equity |

## The three inferences this depends on

1. Returning shareholders and journalists, not first-time visitors, are the audience. Overturned by: traffic data showing most home-page visits are first visits from search, looking for "what Berkshire owns".
2. The plain look is chosen and valued, not merely neglected. Overturned by: the owner saying the page is unmaintained by policy and they would welcome a modern site; or a peer reading showing shareholders complain about it.
3. Phone use is a real problem for these readers. Overturned by: analytics showing almost all visits are desktop (plausible for analysts).

## Paper pre-check (self-review)

- Only-ness with each cohort name substituted: false for SQLite, arXiv, HN, Gutenberg, LINGsCARS, Okta. Untested for peer conglomerates (unreachable). Labelled inferred-low.
- The refusal and who misses it: no pictures, no figures, no nav; a first-time visitor and a journalist wanting a portrait.
- The ordinary place where the idea must be found: the footer (the comment line and the copyright span), and the 404 line.
