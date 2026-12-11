# Website

**Evidence note:** all evidence here is public and qualitative: the live page and its captures, Descope's pricing and case-study pages, and G2 / AWS Marketplace review snippets reached through web search. There is no analytics, no visitor research, no heatmap. Severity and ICE are judgement, not measurement.

## Sitemap
Home only in scope. Links out to: /sign-up (direct CTA), docs quick start (transitional), /pricing, /customers, /contact (sales).

## Page Briefs
### / (home)
- Purpose & primary conversion action: start on the Free Forever plan ("Start free").
- Message (from POSITIONING.md): "Change login, SSO and agent access by redrawing a flow, not shipping a release."
- CTA (direct + transitional): Start free / Read the quick start. Sales: text link only.
- Copy blocks: hero + flow editor; customer logo band; 3-step plan; the 15-minute SSO story + 2 quotes; four kinds of identity; three ways to build (Flows / SDKs / API); stakes + closing CTA with G2 badges; footer.

## Conversion Elements
| Objection (Big 5) | Customer words (public) | Counter | Placement | Status |
|---|---|---|---|---|
| Effort | "a bit difficult to reconcile how their flows translate into standard OIDC" (G2); "some complexity for SSO/Auth configuration" (G2) | Flow editor shows the mental model in 3 seconds; "Flows, SDKs or raw API, pick per screen" block; You.com quote "done in 15 minutes" | Hero; build section; proof | built |
| Trust | (implicit: "is a startup safe for auth?") | Real customer marks (GoFundMe, Databricks, Navan, GoodRx...) directly under hero; named quotes from CIO Databricks, EVP Eng Navan; G2 Spring 2026 badges | Logo band right under fold; closing band | built |
| Price | (implicit: "what does it cost before I talk to sales?") | Microcopy under CTA: "Free Forever plan: 7,500 monthly active users, every auth method, no overages." (pricing page) | Under hero CTA, repeated at close | built |
| Fit | "will it handle my B2B tenants / my agents?" | Four identity types as a compact list (users, business customers, partners, AI agents/MCP) | After plan | built |
| Timing | "why now?" | AI agents and MCP servers need identity now; flow editor chip "+ AI agent consent". No fake urgency. | Hero chip; identities block | built |
| Docs gaps | "needs better documentation" (G2) | Not counterable on the home page; transitional CTA goes to the quick start so the docs are judged early | Hero | partial: backlog |

## Audit Findings
| Issue | Severity (0-4) | Fix | Status |
|---|---|---|---|
| Hero sub is 47 words, ~95ch measure, 4 jargon terms; value not graspable in 5s | 4 | One concrete sentence + flow editor | done |
| Five CTAs above or near fold (Sign up x2, Book a demo, Video overview, Log in) with two filled buttons in the nav | 3 | One filled "Start free"; demo -> "Talk to sales" text link; video cut | done |
| Unique attribute (visual flows) shown only as a decorative blurred diagram | 3 | Make the diagram the interactive signature moment | done |
| 9 testimonials in a carousel, 2 visible; the best one (15 min SSO) is 8th | 3 | Lead with it as a big pull quote; 2 supports; link to all | done |
| Price absent from home page; Free Forever plan never named | 3 | Microcopy under the CTA | done |
| 11 auth methods in a carousel of identical cards | 2 | One line of names inside the flow editor chips + "every auth method" in price microcopy | done (cut) |
| Six use-case cards + four identity cards + three tabs repeat the same idea three ways | 2 | Merge into one "four kinds of identity" list | done |
| Announcement bar about post-quantum crypto above everything | 2 | Cut from home | done |
| Floating Slack chat bubble and cookie icon overlap content on mobile | 2 | Out of scope for concept (third-party widgets); note for owner | backlog |
| Large empty bands in full-page capture (lazy sections) | 1 | Static content, reserved heights | done |
| steve-jobs-design-review: "One Thing" not stateable from the live page | 4 | Headline is the One Thing | done |

### Self-review (top-design rubric + steve-jobs-design-review), 2026-12-11
| Pass | Typography | Composition | Motion | Color | Details | Weighted |
|---|---|---|---|---|---|---|
| Before fix | 7 | 7 | 5 | 6 | 7 | 6.5 |
| After fix | 7.5 | 7.5 | 5 | 6 | 7 | 6.7 |
- Jobs verdict, One Thing: stateable ("your login can change without a release"). Steps to value: 1 (Start free). Removed this cycle: announcement bar, video CTA, demo button, 3 carousels, 6 use-case cards, 11 auth-method cards.
- Largest problem found: "back of the fence is plywood": below the proof the page fell back to generic boxed cards (Flows/SDKs/API) that read as a template. Fix: dropped the boxes, set the three first-person developer lines in display type inside the same ruled column system as the 3 steps; also normalised small customer marks. Recaptured.
- Not fixed, known: no scroll-entry reveals (kept off so full-page captures never show blank sections; motion score stays 5); display:body ratio ~6:1, short of top-design's 10:1; no smooth-scroll library (brief forbids hijacking).
