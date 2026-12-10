# Soul statement: SQLite home page (inferred, headless)

Unofficial concept. Every line carries tier and confidence. Inferred lines may steer emphasis and order; none becomes copy.

## Block shown to the owner (once, for correction; headless, so the run continues on it as written)
> **Who, when.** A programmer who already has SQLite inside something (a phone app, a script, a build) and has come back for one thing: the latest release, or one documentation page. A smaller second visitor: someone deciding whether a database belongs inside their program at all. *(2 subject + 5 prior, inferred-high for the first, inferred-low for the second)*
> **Job.** Get the current release or the right reference page in one move, and, for the newcomer, learn in one screen what kind of thing this is. *(2, inferred-high)*
> **Belief, in their words.** "SQLite does not compete with client/server databases. SQLite competes with fopen()." (whentouse.html) *(2, observed)*
> **Only-ness.** The only SQL database engine that is a single public-domain C library you link into your program, documented and released from one plain page. *(2, inferred-high; cohort substitution: OPA, Keycloak, OpenFGA, Cerbos are servers or services; Casbin is a library but Apache-licensed and not a database. Database cohort not reachable, so DuckDB's in-process engine was not checked by render: the "public-domain" clause is the part a rival could not sign, per copyright.html.)*

## The statement
| Line | Answer | Tier, confidence |
| --- | --- | --- |
| Who, when | As above. They arrive from a search result, a link in a doc comment, or a bookmark; today they use the current page's Common Links box and the browser's find. | 2/5, inferred-high |
| The job | Download 3.55.0 or open one reference page; for a newcomer, decide whether this goes in their program. | 2, inferred-high |
| The belief | "SQLite competes with fopen()." Also: support "through the year 2050" (about.html). | 2, observed |
| The enemy | Not a rival database. The hand-rolled file format, the ad-hoc `fopen()` (their framing, whentouse.html and about.html). | 2, observed |
| The tension | Tiny and everywhere: a library "less than 900KiB" that is "the most used database engine in the world". Plain and rigorous: an old-web page over "100% branch test coverage". | 2, observed facts; the pairing is inferred-high |
| The one detail | "Choose any three." The joke on the fast/cheap/good triangle, on every page since long before this run, small and italic in the corner. | 2, observed |
| Only-ness | above | 2, inferred-high |
| The refusal | No marketing hero, no "Get started" funnel, no stat row, no customer logo wall, no dark product look. Who will miss it: a visitor who measures seriousness by polish; a marketer. | 2, inferred-high (the site already refuses these) |
| The feeling, in order | 5 s: "this is SQLite, and it is the plain one". 30 s: "the release and every link I need are right here". Carry away: "they say exactly what it is and nothing more". | 5, inferred-low |
| Voice | Plain, never terse to the point of rude. Dry, never sarcastic. Exact, never padded. Welcome: "SQLite is a C-language library that implements a small, fast, self-contained, high-reliability, full-featured, SQL database engine." (their line) Error: "No page by that name. Search the documentation, or start from the list below." | 2 for the welcome (observed), the error line is the lead's and is not copy until confirmed |
| Equity | Feather + wordmark, tagline, `#044a64` band, plain sans, underlined links, the Common Links index, the release sentence, the sponsor block. All "proxy for equity, not measured". | 2, observed persistence |
| Absent proof | Benchmarks, named users beyond the site's own pages, testimonials, deployment counts beyond the site's own wording, prices. | n/a |
| Life of the piece | Years. One returning engineer may see it weekly; one newcomer once. | 5, inferred-high |

## Position
1. **Codes kept.** Logo top left; the nav in its order (Home, About, Documentation, Download, License, Support, Purchase, Search); search that posts to the real `search` endpoint; the release sentence with Download and Prior Releases; every Common Link in its order and nesting; the sponsors; underlined links; white ground; no JavaScript needed to read anything.
2. **The code broken.** The category's marketing hero (claim, two buttons, illustration). The current page already refuses it. What is broken here is the page's own *flatness*: the tagline, the most characteristic line SQLite owns, stops being a 15px italic aside and becomes the headline; the 26 links stop being a sidebar and become the page's body, set as an index. Shows in: the first screen.
3. **The claim.** "Small. Fast. Reliable. Choose any three." Their own words; no rival can sign "choose any three" without contradicting the tradeoff they sell.
4. **The demonstration.** The page delivers the three: it is small (no framework, a few kilobytes of HTML), fast (renders without scripts), reliable (every link is the real link). Plus the one real thing to try: SQLite running in the browser (Try it live!).
5. **The device.** The teal band (`#044a64`), already the site's chrome, widened into the field the tagline sits on, carrying the three words. Survives in monochrome as a dark rounded bar with three short words.

The claim, demonstration and device are one idea: *the three words, held in the band SQLite already owns, over an index that keeps the promise.*

## Zeitgeist verdicts (life of piece: years, so only slow currents)
| Current | Stage | Evidence | Verdict | Shows in | Because |
| --- | --- | --- | --- | --- | --- |
| Marketing hero (claim + 2 CTAs + illustration) | saturated | cohort 4 of 7; generated baseline | refuse | first screen has one action set inside a sentence, no illustration | the visitor arrives with a task; the release sentence is the action |
| Real product in the hero | rising | cohort 1 of 7 (OPA); snapshot | ride | "Try it live!" given a real place in the first screen | SQLite runs in the browser already (/fiddle); showing it is true |
| Logo wall / stars | saturated | cohort 5 of 7 | refuse (keep sponsors as sponsors) | sponsors under their own sentence, not "trusted by" | they are funders, the site says so |
| Dark dense product page / near-black + neon | saturated | both lists; OpenFGA | refuse | white ground kept | plainness is the equity |
| Mono as brand voice | saturated | both lists | refuse | mono only on real code and file names | code is code |
| Plain, specific copy with a number | rising | snapshot | keep the convention (already theirs) | the release line with version, date, size | it is how they already write |
| Old-web plainness (Verdana, underlines) | n/a, their own | equity audit | keep | body links underlined | returning engineers navigate by it |
| Reduced motion | expectation | snapshot | ride | no motion authored; base honours reduce | nothing to animate |
| Dark mode | expectation | snapshot | ignore (revised at build) | none | the current site has none and the captured logo sits on a white plate; recorded as a miss |

## The three inferences the direction depends on
1. Most visitors are returning engineers with a task. Overturned by: analytics showing most home-page sessions are first visits that bounce.
2. The tagline is recognised and liked. Overturned by: the owner saying it is a relic they would drop.
3. The owner would accept a larger type scale and a promoted tagline on a site whose plainness is deliberate. Overturned by: the owner saying the page is meant to look exactly like the docs pages.

## Pre-checks (self-review, on paper)
- Only-ness substitution: OPA, Keycloak, OpenFGA, Cerbos (services) fail; Casbin (library, not a database, Apache) fails; Gutenberg, HN not comparable. Passes against the proxy cohort; untested against database rivals.
- Refusal and who misses it: named above.
- The ordinary place chosen in advance: the **404 / no-results line and the footer**.
- Strongest reason this might be wrong: the honest answer for a site whose plainness is its character may be *restraint*. Reopened by: none of the three sketches beating the current first screen at 390.
