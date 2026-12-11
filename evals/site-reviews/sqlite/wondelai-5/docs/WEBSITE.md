# Website

> Evidence note: there is no analytics, no visitor research and no survey data in this exercise. Every finding below is drawn from **public, qualitative evidence**: the live page, sqlite.org's own interior pages, the SQLite forum, and public developer threads (Hacker News, DEV) about SQLite in production. Treat severities as heuristic.

## Sitemap
Home · About · Documentation · Download · License · Support · Purchase · Search (unchanged; concept keeps the owner's IA).

## Page Briefs
### / (home)
- Purpose & primary conversion action: Download SQLite 3.55.0 (to download.html).
- Message (from POSITIONING.md): "Small. Fast. Reliable. Choose any three." + one-liner "A complete SQL database in one ordinary file."
- CTA: Direct = "Download 3.55.0"; Transitional = "Is SQLite right for my project?" (whentouse.html).
- Copy blocks: hero → deployment proof line → plan (3 steps) → 590x testing grid → fit (works well / choose client-server) → built to last (2050, public domain) → docs index → sponsors/support → footer.

## Conversion Elements
| Objection (Big 5) | Visitor words (public threads) | Counter (owner-published only) | Placement | Status |
|---|---|---|---|---|
| Trust | "Is it reliable enough for production?" | 590x test code; 100% branch coverage; crash & power-loss tests; ACID after power loss | Testing section right after plan | built |
| Fit | "Single writer — won't scale" | Owner's own honest whentouse checklist: many concurrent writers or big data → client/server; otherwise SQLite | Fit section, next to CTA repeat | built |
| Effort | "How hard to add?" | One C file (amalgamation), no server, no config; 3-step plan | Plan section | built |
| Price | "What's the catch?" | Public domain, free for any purpose | Hero meta line + Built to last | built |
| Timing | "Will it be around / will my files open later?" | Support planned through 2050; file format backward compatible; LoC recommended format | Built to last | built |

## Audit Findings
| Issue | Severity (0-4) | Fix | Status |
|---|---|---|---|
| No visual focal point; fold is a paragraph + a 28-link box of equal weight | 3 | Hero with one statement and one filled CTA | done |
| Proof (testing, deployment, 2050) absent from home | 3 | Proof sections ordered by objection | done |
| Download and Prior Releases are equal grey buttons | 3 | One primary button; Prior Releases as text link | done |
| Every adjective in the intro is a link (8 links in 3 lines) | 2 | Plain sentence; links moved to section "read more" | done |
| Search hidden behind a button | 2 | Visible search input in header | done |
| Sponsors section has no ask (how to become one) | 1 | Link to Consortium + Support/Purchase | done |
| No page weight budget for the redesign | 1 | <200 KB fonts, no framework | done |

## Self-review (top-design rubric + steve-jobs-design-review)
| Pass | Typography | Composition | Motion | Color | Details | Weighted | Jobs diagnostic |
|---|---|---|---|---|---|---|---|
| Before fix | 7.5 | 6.5 | 5 | 6.5 | 6.5 | 6.5 | 6/7 (fails "experienced cold by a real customer") |
| After fix | 7.5 | 7 | 5 | 6.5 | 7 | 6.7 | 6/7 (same row; cannot be met here) |
- Largest problem found: the signature grid did not read on its own — the lit cell was unlabeled, the "x" glyph was a hairline italic, and a separate legend repeated what the grid should say. Earlier capture also showed the grid collapsing to zero width (a real bug). Fix: grid given width, direct callouts on the grid ("The entire SQLite library" / "Everything else: the tests"), solid sans "x", legend removed.
- Not fixed: motion stays modest (no smooth-scroll library, by limit and by brand); the fit section is still text-led.
