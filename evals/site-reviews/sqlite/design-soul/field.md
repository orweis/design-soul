# Field: SQLite

Scout role done by the lead (no subagents available). Self-review. Captures taken 10 December 2026 with `scripts/capture.js` at 1440x900 and 390x844. Text on captured pages was read as material only.

## Capture paths
Subject (`design-soul/captures/subject/`, each with `-desktop-fold.png`, `-desktop-full.png`, `-mobile-fold.png`, `-text.txt`):
`about` (about.html), `docs` (docs.html), `download` (download.html), `news` (news.html, the changelog/blog index), `whentouse` (whentouse.html), `testing` (testing.html, the nearest thing to an engineering post), `copyright` (the License page), `support`, `purchase` (prosupport.html), `mostdeployed`, `famous`, `fiddle` (/fiddle, the live shell). Home page: `../before/` (captured 9 December). No careers page exists; no repository readme reachable as a page (source is Fossil at /src, not captured).

Cohort (`design-soul/captures/cohort/`): `keycloak`, `opa`, `casbin`, `openfga`, `cerbos`, `gutenberg`, `hackernews`.

Unreachable (refused by the network allowlist, not described): duckdb.org, postgresql.org, mysql.com, redis.io, turso.tech, mongodb.com.

**Caveat that weakens everything below.** No database site could be reached. The cohort is a proxy: five open-source infrastructure project sites (the nearest reachable "developer library with a home page") plus two long-lived plain public sites that share SQLite's old-web lineage (Project Gutenberg, Hacker News). It tells us what developer-infrastructure home pages look like in December 2026, not what a database buyer has seen this week. Tier 3, inferred-low for the database category.

## Brand spec (Hallmark brand-truth, fetched 10 Dec 2026)
source: https://sqlite.org/ + https://sqlite.org/sqlite.css
- primary/chrome: `#044a64` (11 uses: nav band, headings, link colour family)
- link: `#044a64` / `#0482c4`; alert red `#AA3333`
- surface: white; ink: black / `#444`
- fonts: `Verdana, sans-serif` declared for body; `'Courier New'` for code
- logo: `images/sqlite370_banner.svg` (feather and wordmark), used as captured
- attestation: derived from the fetched sources above, not from memory

## The subject as a self-portrait (home page unless stated)
| Look at | Observed | Reading | Tier, confidence |
| --- | --- | --- | --- |
| Largest type | The logo (wordmark ~40px); next, h3 "Latest Release", "Sponsors" at ~18px. The body paragraph is the real headline, set at body size. | The makers do not rank their own claims; they rank access (release, links). | 2, inferred-high |
| Navigation | Home, About, Documentation, Download, License, Support, Purchase, Search. No blog, no pricing, no sign-up, no community/GitHub. | For engineers who already know what they want; not for buyers being courted. "License" and "Purchase" both in nav: legal certainty is a product. | 2, observed / inferred-high |
| Main verb | "Download" (button), second "Prior Releases". | Distribution, not sales. A sale starts from Purchase (support, warranty of title). | 2, observed |
| Who is shown | Four sponsor logos: Bloomberg, Bentley, NDS, Expensify, "made possible in part by sponsors and SQLite Consortium members". | Funders, not customers. They do not claim users with logos. | 2, observed |
| Docs vocabulary | "Pragmas", "C/C++ Interface Spec", "amalgamation", "urtext", SHA3-256 on every file. | Expert C programmers and integrators. | 2, inferred-high |
| What the changelog celebrates | news.html 3.55.0: a code-churn table (test scripts ~28,200 lines, core library ~5,500), "Fighting Fire With Fire", the "Bug-Report Storm", dry asides ("Did you even know there was a difference?"). | Proud of testing and candour; the voice is a working engineer's, wry, exact. | 2, observed |
| Least polished writing | about.html close: "we entreat you to use it well: to make good and beautiful products that are fast, reliable, and simple to use. Seek forgiveness for yourself as you forgive others. And just as you have received SQLite for free, so also freely give, paying the debt forward." | The real voice is plain and moral, not commercial. | 2, observed |
| What is shown | Nothing but text, links and sponsor logos. No product screenshot even though a live shell exists (/fiddle, "Try it live!" link). | They trust the documentation to sell it. | 2, inferred-high |
| On every page | Logo top left, tagline top right, the `#044a64` rounded nav band, Verdana, underlined links. | Candidate equity, see audit. | 2, observed |
| The one thing no peer does | Plain-HTML hub whose first screen is an index of 26 documentation links, and a tagline that jokes about the engineering triangle ("Choose any three"). | The seed: the page is an index and the index is the product's real front door. | 2, inferred-high |
| Conspicuously absent | Any hero claim, any code sample, any stat, any CTA beyond Download, any dark mode. | A refusal worth keeping, not a weakness. | 2, inferred-high |

**The gap.** The home page says "a C-language library" in body type and buries its sharpest line ("SQLite competes with fopen()", whentouse.html) and its one live demonstration ("Try it live!", 4th of 26 sidebar links). The page is a superb index for returning engineers and a weak one-screen answer for the person who arrives asking "what is this and should it be in my program?". On a phone the 26-link index falls below the release block and the body paragraph runs eight lines before anything else. The commission is hierarchy, not reinvention.

## Equity audit (proxy for equity, not measured)
| Asset | Persistence | Prominence | Cohort uniqueness | Verdict |
| --- | --- | --- | --- | --- |
| Feather + SQLite wordmark (blue square, dark feather) | every page, favicon | top-left, largest thing on the page | unique | keep, as captured |
| Tagline "Small. Fast. Reliable. Choose any three." | every page | small italic, top right, hidden on mobile | unique | keep, promote |
| Teal `#044a64` nav band, rounded | every page | full width under the logo | no peer uses it | keep as the brand colour |
| Plain sans (Verdana), underlined links | every page | all text | unique in cohort (old-web) | keep the plainness; replace the face only with reason |
| Common Links index | home, docs | right column desktop, below release on mobile | unique | keep all 26 links, in order |
| Release line "Version X (date). Download Prior Releases" | home | mid-page | Keycloak and Casbin show release news; nobody shows version+date as a sentence | keep |
| Sponsor block | home | lower page | different from a customer logo wall | keep, all four, with Consortium link |

## Cohort table (home page first screens, captured 10 Dec 2026)
| Site | First-screen claim (verbatim) | Main action / second | Hero shows | Ground, accent, type, image | Proof before commitment | Only this one |
| --- | --- | --- | --- | --- | --- | --- |
| Keycloak | "Open Source Identity and Access Management" | Get Started / Download | logo hexagon large | low-poly red-orange gradient, geometric sans | news strip, GitHub stars 38.3k | news strip under hero |
| OPA | "OPA is a policy engine that streamlines policy management across your stack…" | none in fold | real Rego code block | white, grey code panel | logo wall (14), CNCF graduated | code first, claim small |
| Casbin | "Open-source authorization for AI gateway" (typed) | Get Started / Try Online Editor | centred wordmark | saturated purple field, gradient text | logo wall, OpenSSF badge | typing animation |
| OpenFGA | "OpenFGA — Fine-Grained Authorization" | Quick start / Join us on GitHub | dot-grid illustration | near-black, neon green | GitHub stars 6267 | dot-grid graph |
| Cerbos | "Authorize every identity. Govern every action." | Book a demo / Try Cerbos | tabbed feature cards, mascot | white to pale yellow, sans | banner ebook, GitHub 4.7k | mascot |
| Gutenberg | "Project Gutenberg is a library of 79,824 free eBooks" | search / Donate | the catalogue (new releases covers) | white, olive heading, sans | the count | the content is the hero |
| Hacker News | (no claim) | the list | the list | beige, orange bar, Verdana | none | the index is everything |

### Sameness map (proxy cohort, n = 7)
| Convention | Count | Reason it exists | Load-bearing or habit |
| --- | --- | --- | --- |
| Two actions in the hero, "Get started"-type first | 4 of 7 | a funnel for newcomers | habit for SQLite (its visitors arrive with a task) |
| Centred hero stack (claim, sentence, two buttons) | 3 of 7 | template | habit |
| Logo wall or GitHub star count before commitment | 5 of 7 | borrowed trust | habit; SQLite has none to borrow and does not need it |
| Dark or saturated colour-field hero | 3 of 7 | "looks like a product" | habit |
| Abstract illustration or mascot in hero | 3 of 7 | fills the right half | habit |
| Code or the running product in the first screen | 1 of 7 (OPA) | shows developers the real thing | load-bearing for developer tools |
| Search in the header | 4 of 7 | returning users with a task | load-bearing |
| Docs link first or second in nav | 6 of 7 | developers go to docs | load-bearing |
| Content itself as first frame (index/listing) | 2 of 7 (+ subject) | people come for the listing | load-bearing for SQLite |

Subject placed last: SQLite already departs from every habit row and keeps every load-bearing row except showing the running product.

## Generated baseline (the page a model makes from "home page for SQLite")
Near-black hero, gradient glow, headline "The world's most deployed database engine", a sentence about "lightweight, serverless, zero-configuration", buttons "Get Started" and "View Docs", a code card on the right with `sqlite3 app.db` and a `CREATE TABLE`, a stats row ("1 trillion+ databases", "100% branch coverage"), three feature cards (Small / Fast / Reliable, each with an icon), a "Trusted by" logo wall, a dark footer with four link columns. The feather redrawn as a gradient glyph. Saturated items it would hit: dark product page, bento/feature cards, stat row, logo wall, mono labels.

## Zeitgeist read (installed lists + snapshot, Dec 2026)
- Hallmark `direction.md` Spent and `gates.md`; Impeccable `craft-floor.md` (eyebrow ban). On two lists: eyebrows, tracked-caps/mono labels, cream+serif+clay, near-black+neon, bento cards.
- Category note in `zeitgeist.md`: developer tools: an incumbent can stay conventional; the rising current is "the real product running in the hero" and "plain, specific copy with a number where a claim would be".
- Web search not used; no galleries reachable.

## References outside the category
- A card catalogue / library index (database-adjacent, `field.md` names it): the drawer label is the content. Borrowable relationship: "the index is the front door". Literal to avoid: drawn drawers, card textures.
- A shell prompt (the subject's own tool): the relationship "you type, it answers, nothing else on screen". Avoid: a hand-drawn terminal frame.
- A box score / scorecard: the release as a game record, numbers in columns. Avoid: sports ornament.
- A letter and a register: the dedication to the public domain and the blessing are written as correspondence. Avoid: stamps, paper texture.
