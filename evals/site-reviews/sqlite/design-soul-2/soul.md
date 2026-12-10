# Soul statement and position: SQLite home page (round 2)

Unofficial concept, inferred, headless. The statement is round 1's (`../design-soul/soul.md`), re-read against the reviewer's note and the character ledger. Lines that did not change are carried with their tiers; the position is new.

## The statement (carried, tiers unchanged)

| Line | Answer | Tier, confidence |
| --- | --- | --- |
| Who, when | A programmer who already has SQLite in something and comes back for one thing: the latest release or one reference page. Second: someone deciding whether a database belongs inside their program. | 2/5, inferred-high; second visitor inferred-low |
| The job | Download 3.55.0 or open one documentation page in one move; for the newcomer, learn in one screen what kind of thing this is. | 2, inferred-high |
| The belief | "SQLite does not compete with client/server databases. SQLite competes with fopen()." (whentouse.html) | 2, observed |
| The tension | Tiny and everywhere; plain page, rigorous engineering ("100% branch test coverage", about.html). | 2, observed facts; pairing inferred-high |
| The one detail | "Choose any three." | 2, observed |
| Only-ness | The only SQL database engine that is a single public-domain C library, documented and released from one plain page. | 2, inferred-high; database rivals not reachable on this network (round 1) |
| The refusal | No marketing hero, no "Get started" funnel, no stat row, no customer logo wall, no dark product look, no illustration. Missed by: a visitor who reads polish as seriousness. | 2, inferred-high |
| Voice | Plain, never curt. Dry, never sarcastic. Exact, never padded. Welcome (theirs): "SQLite is a C-language library that implements a small, fast, self-contained, high-reliability, full-featured, SQL database engine." Error (engine's own): "no such table: t". | 2 observed; the 404 line is the lead's and not copy until confirmed |
| Equity | Feather + wordmark; tagline; `#044a64` band; Verdana and underlined links; the Common Links box **beside the intro**; the release sentence; the sponsor block. Proxy, not measured. | 2, observed persistence |
| Absent proof | Benchmarks, users beyond the site's wording, testimonials, prices. | n/a |
| Life | Years; weekly for a returning engineer. | 5, inferred-high |

## Position (new)

1. **Codes kept.** Everything round 1 kept, plus the one it lost: the Common Links beside the intro in the first screen on desktop. The page keeps its own composition: a main column and the index at the right.
2. **What is broken.** Not the page's layout this time. What is broken is its *volume*: the tagline goes from a 15px aside to the largest thing on the page; the documentation's own drawing (the SELECT syntax diagram) comes onto the home page as its one large picture; the running engine sits on the band as a line of the page. Round 1 broke the layout to gain volume and lost the hub. Round 2 keeps the hub and turns the volume up inside it.
3. **The claim.** "Small. Fast. Reliable. Choose any three." Their words.
4. **The demonstration.** The engine answers a query in the first screen (`select sqlite_version();` → `3.55.0`), from a real 3.55.0 WebAssembly build. Lower down, the language itself, drawn by SQLite's own diagram tool.
5. **The device.** The teal band, which today carries the nav, grown downward to carry the tagline and the prompt. At the foot it shrinks back to a nav band. At favicon size: the captured feather.

One idea: **SQLite's own front page, with its volume turned up: the joke at poster size in its own teal, the engine answering on the band, the index where it always was.**

## Three inferences the direction depends on

1. Returning engineers use the index from the first screen. Overturned by: analytics showing the index is rarely clicked.
2. The owner would accept the tagline at poster scale. Overturned by: the owner wanting the home page to look exactly like the docs pages.
3. The syntax diagram reads to a newcomer as "this is the language" and to a returning engineer as theirs. Overturned by: a blind reader calling it decoration.

## Pre-checks (self-review, on paper)

- Only-ness substitution: unchanged from round 1; passes against the proxy cohort.
- The ordinary place named in advance: **the 404** (built this round) and **the footer**.
- Strongest reason this might be wrong: restraint. Round 1's answer was more than restraint and the reviewer kept it. Restraint alone (the old page with a larger tagline) would carry S1 and S3 but not amplify S2 or S4; it is put beside the sketches at stage 4 as the fourth option.
