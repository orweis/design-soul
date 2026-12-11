# Website

Evidence note: all findings come from public, qualitative sources (the live page, its FAQ, the owner's classic-site "museum" page, public Trustpilot reviews). No analytics, no visitor research.

## Sitemap
Home · Car leasing (personal, business, short-term, poor credit) · Van leasing · Manufacturers · About (about, team, reviews, FAQ, museum) · Your account (LINGO) · Contact. Unchanged by this concept.

## Page Briefs
### / (home)
- Purpose & primary conversion action: Find my deal (finder submit → deal list → deal page → quote).
- Message: "No-nonsense car leasing. Real people. Real prices." (POSITIONING.md)
- CTA: direct = Find my deal; transitional = WhatsApp or call a real person (Mon-Fri 9-5:30).
- Copy blocks: hero + finder · Price Tag (featured deal) · proof strip · this week's deals · 3-step plan · real people / contact · FAQ (5) · browse by make · footer with regulatory text.

## Conversion Elements
| Objection (Big 5) | Counter | Placement | Status |
|---|---|---|---|
| Trust: "the website looks fake / sketchy" | FCA 721481, BVRLA Leasing Broker badge, Newcastle address, founder Ling Valentine, since 2005, Feefo badge + review links, "credit broker not a lender" | Proof strip directly under the hero; repeated in contact block | built |
| Price: "is that the real price?" | Every card shows initial payment, term, miles, inc-VAT; Price Tag stub; deals dated | Hero + every card | built |
| Fit: "is this for me / my business / a van?" | Personal/Business and Car/Van switches in the finder | Hero | built |
| Effort: "I've never leased, it's confusing" | 3-step plan; FAQ in plain words; online paperwork | After deals | built |
| Timing: "how long will it take?" | "In stock" tag only on real in-stock cars; owner's own "most arrive in 4 to 12 weeks" | Deal cards, plan step 3 | built |

## Audit Findings
| Issue | Severity (0-4) | Fix | Status |
|---|---|---|---|
| No headline states what the site is; H1-equivalent text is a small line under the carousel | 3 | H1 with category + promise at top-left | built |
| Deal terms live inside carousel banner images (not readable, not selectable, rotate away) | 3 | One featured deal set in live text (Price Tag) | built |
| Trust credentials only in the footer paragraph | 3 | Proof strip under hero | built |
| Feefo logo renders as broken image at the fold | 2 | Use owner's Feefo badge file with fixed size | built |
| Every card says "Special offer" | 2 | Drop the label; keep "In stock" only where true | built |
| 53 brand logos at full weight | 1 | Text list of makes, small | built |
| Page weight ~6.2 MB, 39 scripts | 2 | See METRICS.md | concept is ~1 MB |
| Self-review (top-design + steve-jobs-design-review) | — | See summary5.json self_review | done |

## Self-review (top-design rubric + steve-jobs-design-review)
| Pass | top-design (T/C/M/Col/D → total) | Jobs Quick Diagnostic | Largest problem |
|---|---|---|---|
| First build | 7 / 6.5 / 5 / 7 / 6 → 6.4 | 5/7 → 7: the Van and Business switches did nothing; pressing Van + Find showed personal car prices inc VAT (back of the fence is plywood, and it breaks the honesty promise) | Finder lies on Van/Business |
| After fix | 7 / 6.5 / 5 / 7 / 7 → 6.6 | 6/7 → 9 (not reviewed cold by a customer) | Below the fold is competent, not memorable (standard card grid) — logged, not fixed |
Fix made: Van or Business now shows an inline status explaining the list is personal car prices inc VAT, with a link to vans / business leasing, instead of silently filtering. Deal names now read as one line ("Aion V", not "V").
