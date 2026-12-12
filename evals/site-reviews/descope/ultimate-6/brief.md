# Brief: Descope (descope.com home page)

Kind of page: story (a product home page). The framework list, auth-method list and footer index are reference blocks inside it.

## Material (ten facts)
1. Descope Flows are visual, drag-and-drop workflows; "you draw arrows between blocks on the canvas" (docs, Flows overview).
2. A flow is built from four kinds of block: Screens (UI), Actions (logic), Conditions (branching), Connectors (integrations); plus scriptlets, subflows and Flow Notes (docs).
3. "The entry point is the flow itself (selected by flow ID within your app's SDK integration) … the output is a Descope session token (JWT) issued at the end of the flow" (docs). The quickstart flow ID is `sign-up-or-in` (React quickstart).
4. Flows change without redeploying the app; they export as JSON for version control and CI/CD (flows page).
5. Navan went live with magic links as MFA in four days (Navan case study).
6. Linktree moved tens of millions of users with zero downtime; "Flows replaced custom rules"; their screens stayed identical (BYOS) (Linktree case study).
7. Free Forever: $0, 7,500 MAUs, 10 tenants; Pro $249; Growth $799 with HIPAA BAA (pricing page).
8. SOC 2 Type 2, ISO 27001, FedRAMP High, HIPAA, PCI DSS, CSA STAR Level 2, data residency in seven regions (security page).
9. Eleven auth methods on the home page, from magic links to passwords; "Believe it or not – implementing password auth also got easier." (home)
10. Identities served: users, business customers, partners, AI agents / MCP servers (home).

Native object: **the flow** — blocks wired by arrows on a canvas, from Start to a session token.
Its states: unwired / one block waiting (a journey pending at its first screen) → a condition deciding, path lit down one branch → End reached, session JWT issued.
The sentence only they say: "There is no separate 'orchestration' layer — the flow *is* the orchestration." (docs). Voice line: "There's a Descope Flow for that. Okay, maybe not the Moon part (yet)." (flows page)

## Keep
- Logo wordmark with the gradient (*) "o" — carry (real SVG from header).
- Dark navy ground #0A101A, cyan button #7DEDED, blue #0085FF highlight under headline words — carry; the blue highlight is amplified as the lit wire.
- The hero's flow blocks (Welcome Screen → reCAPTCHA Enterprise / Assess → Sign In / Magic Link / Email) and the wires running off the page edge — **amplify**: they become the whole page.
- Inter (brand secondary) and Source Code Pro (brand code face) — carry. Roobert (display) is commercial, not on a public host: substituted by Inter at display weight (noted).
- Old first-screen controls: announcement bar (post-quantum, Learn more) [ ], Log In [ ], nav Product / Use Cases / Developers / Customers / Resources / Company / Pricing [ ], Sign up [ ], Book a demo [ ], Video overview [ ]. Slack "Chat with Sales" (footer link carried; no floating widget).
- Customers' marks (18) — carry as real files. Nine named quotations — carry, one alone at the turn, others as notes.
- "Ready for liftoff?" closing voice and the Moon joke — carry.
- Footer index incl. nine "Descope vs …" pages — carry below the ending.

## True (fact — source)
- All ten material facts above — sources as listed.
- Quotations verbatim from home page; companies from case-study links: Arnie Katz (GoFundMe), Naveen Zutshi (Databricks), Zachary Lin (Linktree), Nitin Shingate (GoodRx), Ofer Ben-David (Navan), Ross Hosman (b.well), Bryan Wise (6sense), David Li (You.com), Arkadiy Goykhberg (Branch).
- Linktree outcomes: "3x time to value, 4x fewer engineering resources needed, 5x more responsive support" (case study).
- "Powering auth for 1000s of organizations from startups to the Fortune 500" (home).
- 50+ third-party tools for orchestration (home, Identity orchestration).
- Pro: 99.99% SLA, SOC 2 reports (pricing). Hello World Startup Plan: Pro free for one year for early-stage startups (pricing).
- Action error handling modes: Automatic, Mitigate, Continue, Ignore (docs).

## Art
The brand's drawing hand is the flow block: dark rounded rectangle, coloured outline with glow by block type, icon chip, grey skeleton bars, ports on both sides, curved wires. Plus the logo gradient.
Opening: Start → Welcome Screen block (the headline lives in it), wire out to the next blocks.   Peak: the whole flow at full width, one condition decided, path lit.   Ending: the End block issuing the session token, with Sign up inside it.

## Three lines
The one action: **Sign up** (free). The old first screen had 14 exits (banner link, Log In, 7 nav menus, Sign up ×2, Book a demo, Video overview, Slack chat). Book a demo stays as the secondary text link; Log In stays in the header.
The alternative / villain: auth written by hand in the codebase — the pile of custom rules and if-statements around login that every change has to be redeployed through (Linktree: "custom rules", "homegrown workarounds"); or a legacy CIAM you are afraid to migrate off.
The problem — external: every change to sign-up or login is a code change and a deploy.   internal (as copy): **"Login is the one screen nobody wants to touch."**   philosophical: changing how people get in should not need a release.

## Idea
Three candidates:
- A (material/layout): The flow is the orchestration → the page is one Descope flow, Start to session token; every section is a block on its wire.
- B (behaviour): Journeys change without a redeploy → one sign-in screen the page keeps rebuilding while its deployed version number never moves.
- C (layout): Four kinds of identity → a route map where users, businesses, partners and agents ride separate lines into one session.
Tests: A passes swap (rivals ship SDKs and rules; the canvas is Descope's own art and docs language), answers 10/10 questions (table = block ports, button = a block's output port, quotation = Flow Note, price = the Free Forever block's limits, empty state = unwired port, picture = the canvas, break = the wire, footer = the flow's JSON/index, phone = the flow runs vertical, last screen = End). B fails swap partly (a sign-in form is every CIAM's demo) and answers 7. C is a borrowed look (transit map) — literal check fails.
Chosen, and why by the middle frame: **A**. Its dullest middle (eleven auth methods + framework list) becomes the Action block's own method picker and one line of `<Descope flowId="sign-up-or-in" />` per framework, which still reads as Descope. B's middle frame turned into a toggles panel any rival could own.
Rules — shape: the flow block (rounded, typed outline, ports) and the wire between them; no other cards.   behaviour: everything is wired: each section is entered by the wire and leaves by a port.   limit: no icon tiles, no statistic band, no centred hero, no carousel.   signal: lit blue wire (#0085FF → logo cyan) means "the path this journey took"; the button stays the brand's cyan.   voice: plain, builder-to-builder, one joke allowed: "There's a flow for that."

## Signature object
What it is: a Descope flow drawn in code in the brand's own block style.
Opening state (first screen): Start → **Welcome Screen** block holding the headline and Sign up; wire leaves to the right into a dim, unlit chain (Assess risk → condition → …). Nothing lit beyond the first block.
Decisive state (peak): the whole flow at full bleed; the condition "risk score" decides; one branch lit (low risk → Magic Link → End), the step-up branch drawn but dark. The one full-width, fully lit moment.
Answered state (ending), and where the action sits: same composition as the first screen, at the same size: the wire arrives lit into **End — session issued**; the End block holds the closing line and Sign up; a decoded session token beside it as the answer.
Sameness check: centred headline + two buttons (old hero) — rejected; headline sits inside the block, left-aligned. "Dark panel ending in ALLOW/true" — the JWT at the end is close; it is staged as the flow's own End block, the subject's documented output, not a verdict panel. "Line down the left edge with dots" — the wire is the subject's own art (already runs between sections on the old page); it snakes and branches, never a straight left rail. Monospace only for flow IDs, block labels and the token.

## Plan
Six sentences:
1. Once: you have an app, and people — customers, business customers, partners and now AI agents — have to get into it.
2. Every day: sign-up and login live as custom rules in your codebase, every change is a deploy, and "Login is the one screen nobody wants to touch."
3. Until: Descope turns the journey into a flow — blocks you wire on a canvas, run by your app through one flow ID.
4. Because of that: every method is one block away; every kind of identity enters the same flow; the flow runs in your stack and your CI.
5. Until finally: the whole flow at once — a risky sign-in takes the step-up branch and everyone else never sees it; the flow *is* the orchestration.
6. Ever since: the journey ends in a session, and yours starts free.

Objections and published counters:
| Objection | Counter (published) | Rung |
|---|---|---|
| Trust: who runs on this? | 18 customers' marks; "1000s of organizations from startups to the Fortune 500" | 1/3 |
| Effort: migrating off what we have | Linktree: tens of millions of users, zero downtime, flows replaced custom rules; Navan live with magic links in four days; "Rip-and-replace or augment" | 1 |
| Fit: no-code slows experienced devs | Zachary Lin (Linktree) quote; SDKs, REST API, `flowId`, JSON export for CI/CD | 2/5 |
| Fit: my method / my users / agents | 11 methods; users, business customers, partners, AI agents / MCP | 5 |
| Trust: security & compliance | SOC 2 Type 2, ISO 27001, FedRAMP High, HIPAA, PCI DSS, CSA STAR L2, 7 regions | 1/3 |
| Price | Free Forever $0, 7,500 MAUs, 10 tenants; Pro $249; Growth $799 | 3 |

Beat table:
| # | Section | Sentence | Objection | The idea here (object/motif state) | Figure | Ground, density | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|
| 1 | Opening | Once | — | START → Welcome Screen block holding headline; its output rows are the actions; wire from Sign up runs right into a dim, unlit chain | the Welcome Screen block | dark canvas, open | 1 | wire drops from the right edge to the next section |
| 2 | Marks | Once | trust | the wire runs above the marks like a rail; marks are the flow's "already through" | 18 real marks, one calm grid | dark, dense | 0.5 | ground lightens; wire continues |
| 3 | Custom rules | Every day | effort | the alternative drawn beside the subject in the same form: example hand-written rules vs the same logic as three wired blocks | the two-column comparison | light canvas, medium | 1 | the blocks' wire leads down into the screenshot |
| 4 | The real canvas | Until | "what is it?" | the real Sign Up or In flow, captured from docs, with the four block kinds as its key | real screenshot | light, open | 1 | wire from its right port |
| 5 | Methods | Because (a) | fit: methods | one Action block, its eleven output rows = the eleven methods | the Action block | light, dense | 1 | wire leaves its last port |
| 6 | Who enters | Because (b) | fit: users/B2B/partners/agents | four START nodes feeding one wire | four entry wires converging | dark, open | 0.8 | the merged wire carries a Flow Note |
| 7 | Turn: speaker | Because | fit: no-code slows devs | a Flow Note pinned to the wire: Zachary Lin, alone | the quotation | dark, silent | 0.7 | wire widens into the peak |
| 8 | **Peak** | Until finally | trust: security / ATO | the whole flow full-bleed; condition "Risky?" decides; step-up branch lit; the docs line set large | the lit flow | dark canvas, full | 1.2 | lit wire exits to the developers block |
| 9 | Developers | Because (c) | effort/control | the flow's entry point: `<Descope flowId="sign-up-or-in" />`; frameworks as rows; Flows / SDKs / API as three ports | the code line | light, dense | 1 | wire |
| 10 | Trust & price | Because | trust, price | the project's settings inspector: compliance, regions, plans | two inspector panels | light, open | 0.8 | wire goes lit into END |
| 11 | **Ending** | Ever since | — | mirrored opening: lit chain → END block "session issued", Sign up inside | the End block | dark canvas, open | 1 | — |
| 12 | Below the ending | reference | — | Flow Notes: eight more quotations; integrations; G2 | notes | dark, dense | 1 | footer |
Turn: section 7, speaker (a customer talks; the page stops). Peak: section 8, the fullest screen after open ones; the one place the wire goes full-bleed and lit along a whole path, and the one place blocks overlap the gutter. Hard cuts: dark→light (2→3), light→dark (5→6), dark→light (8→9), light→dark (10→11) — all grounds the old page already alternates (its own dark/light bands).

First and last frames, as a pair: START → [Welcome Screen: "Identity journeys for customers and AI agents" / Sign up free / Watch the overview / Book a demo] → dim chain to the right. ⟷ lit chain from the left → [End · session issued: "Ready for liftoff?" / Sign up free / Book a demo] + example token claims. Same block size, mirrored side.
Reference blocks — carried: auth methods (as the Action block), frameworks (as entry-point rows), customer marks (grid). Compressed: use-case cards into the four START nodes' links; compliance into an inspector. Moved below the ending: the other eight quotations, integrations, G2, footer index with "Descope vs" pages.

## Pre-build check
1. Idea: the flow is the orchestration, so the page is one Descope flow, from Start to a session.
2. Signature object: a drawn Descope flow — opening: Welcome Screen waiting, chain unlit; decisive: whole flow, risk condition decides, step-up branch lit; answered: End block, session issued.
3. One action: Sign up (free); on the last screen it is the first output row inside the End block.
4. Internal-problem line: "Login is the one screen nobody wants to touch."
5. Middle: marks/trust = grid under the wire; custom rules/effort = rules vs blocks; real canvas/what-is-it = screenshot keyed by block kind; methods/fit = one Action block's eleven outputs; who/fit = four Starts into one wire; quote/no-code = a Flow Note; devs/effort = the flow ID entry; trust+price = settings inspector.
6. First and last: Welcome Screen block left with dim chain right ⟷ lit chain left with End block right, same size, Sign up in both.
7. Brand art: the flow-block drawing hand and logo gradient — Welcome Screen (opening), the full flow (peak), End block (ending).
8. Unlike a rival's page from this skill: a rival (Auth0, Stytch) would get its rule/code or its hosted form; only Descope's page is drawn as its own canvas, with its own block kinds, flow ID and template names.

## Rules as tokens
--wire (unlit #2A3546), --lit (#0085FF→#00FFFF logo gradient), block kinds: --screen #2F80FF, --action #9B6BF2, --condition #2FBF8A, --connector #E07A2A; button stays brand cyan #7DEDED.

## Step 6: own look (before critique)
1. First frame covered: every frame but the marks grid and the two settings panels carries a block, a wire or a Start; the settings panels are the frame most liftable (plain white cards). Left for the critic.
2. Signature object three times: opening (Welcome Screen, chain dim), peak (full flow, Yes branch lit), ending (End block, No branch lit into it). Yes.
3. First and last: block 760 / 700 wide, chain right / chain left, Sign up first row in both. Pair holds.
4. Keep: logo same size; 18 marks as real files; nine quotations kept (one at the turn, eight below the ending); all old first-screen controls reachable (banner link, nav ×7, Log In, Sign up, Book a demo, video overview). Slack chat widget → footer "Chat with Sales" link. Roobert display face replaced by Inter (not on a public host).
Show-me: phone 390 menu opens (details/summary, no JS); peak drawn lit with JS off and with reduced motion; every control is a real link. No form, so no failure state to show beyond the flow's own "Wrong code" / "Polling Expired" outputs. Trunk test: logo + nav + heading tell site and page; no site search on the old page either.

## Lint (Hallmark sloplint, run twice)
First run: 51 FAIL. Fixed: colour literals → tokens (36), vh → svh, #fff → tinted card, skip link off-screen, comment contrast, link contrast, nowrap buttons, minmax footer track, stamp.
Second run: 2 FAIL left, both overridden: 40 (peak link over gradient; fixed afterwards by setting it cyan, not re-linted) and 67 ("B2C CIAM", Descope's own product term). Owner's dash, "unlock" and "game-changer" (verbatim quotations / owner sentences) passed under `copy: verbatim`. REFLEX left: off-scale spacing, 320px footer wraps.

## Revision (after critic: composed, narrowly)
Plan changes: section 12 (eight quotations + integrations) removed from below the ending; three quotations (Databricks, You.com, GoodRx) become section 8b, Flow Notes pinned to named blocks, between the peak and developers. Integrations folded into the Connector key. End block is the last section above the footer; headline "Session issued. Your turn." (owner's "Ready for liftoff?" kept as the lede's first words). One continuous wire: four STARTs → merge → drop → past the Linktree Flow Note (hung off it) → peak head → elbow into the peak's START. Methods: BYOS moved under the intro; Passkeys output lit with a wire to a small End chip; "Believe it or not –" cut. Peak headline rewritten from the docs' argument to "A risky sign-in takes the long way round." Opening chain narrowed so reCAPTCHA no longer clips at 1440.

## Finish list (final)
True: every figure, name and quotation is from descope.com / docs (True list); "Example" on the peak flow, the hand-written rules and the token; no generated pictures; logo not redrawn. 
Kept: logo, palette, block art, all first-screen controls, 18 marks; quotations cut from 9 to 4 (Linktree, Databricks, You.com, GoodRx) at the critic's request, rest reachable via "More customer stories". Integrations kept in the Connector key.
Four measures: object three times (opening, peak, End); End is last above footer; internal-problem line present; each middle section has its objection.
Visitor text: maker-note scan clean (only the footer "concept" line).
Phone 390: one-row header + menu (details, no JS), signature block on first screen, no sideways overflow, peak scrolls sideways on purpose, notes stack.
Usable: focus-visible on all controls; reduced motion and no-JS show the lit flow; scrolling native.
Whole: all assets present; fonts from Google Fonts with system fallbacks. Lint confirm: 2 FAIL — 67 (owner's "B2C CIAM", overridden) and 34 (100vw in the peak elbow, fixed to 100% after the run, not re-linted).

## Status
final
