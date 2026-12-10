# Summary: Descope home page, round 3

Status: revised once after fresh eyes (round 1 verdict: composed, "only just"). The draft captures are in `design-soul-3/draft/`.

## The idea

At Descope the sign-in journey is a Flow you draw, so the page is one Flow: every section hangs off one connector line that runs from a Start node at the top to an End node at the bottom.

Rules:
- **Shape:** one 2px connector line on a fixed left rail, start to end; sections hang off it as nodes.
- **Behaviour:** things connect: every heading, row and action sits on a port or a short branch off the line.
- **Limit:** Rethink Sans plus mono only for what the Flows editor prints; no card grids, icon tiles, glow, gradients, carousels, tabs or logo belt; two grounds (Descope ink, pale paper).
- **Signal:** Descope cyan means "the path being travelled": the line, the ports, the action that continues the journey.
- **Voice:** Descope's own dry engineer voice: "There's a Descope Flow for that. Okay, maybe not the Moon part (yet)."

## The story and the beats

1. Once, teams built their own sign-in, and it "always started as a sprint and ended in an unwanted marathon."
2. Every day, users, business customers, partners and now AI agents arrive and must be let in, checked, or stopped.
3. Until Descope made the journey a Flow you draw.
4. Because of that, the way in is nodes you drop in and swap, and one Flow branches for every kind of arrival.
5. Until finally one platform carries all your external identities, and named teams run on it.
6. Ever since, the journey that began at Start ends at End: ready for liftoff.

Beats: 1 Start (ink) / 2 the marathon line (paper, quiet) / 3 the drawn Flow with its facts / 4 the node palette (eleven auth methods) / **5 turn**: hard cut to ink, a condition node "Who is arriving?" / **6 peak**: the line splits into four full-width lanes (users, business customers, partners, AI agents / MCP servers) with their use cases; ATO prevention as one check across all four / 7 silent: "One platform for all your external identities." / 8 run log: nine customer quotations / 9 developers: Flows, SDKs, API and frameworks / 10 End node: "Ready for liftoff?" / footer as the flow's exits.

First and last frames pair: hollow Start ring and the headline on the rail; filled End node and "Ready for liftoff?" on the same rail at the same size.

## Kept, cut, merged

Kept: logo (real SVG files), Descope ink and cyan, the hero headline word for word, the hero's flow nodes (amplified into the spine of the page), Sign up / Book a demo / Log in, the post-quantum announcement, all nine customer quotations with names and case-study links, the four identity kinds, six use cases, eleven auth methods, Flows/SDKs/API with their first-person lines, the framework list, G2 link, "Ready for liftoff?", Chat with Sales (anonymously), the full footer including all "Descope vs ..." pages.

Cut or merged: the 17-logo wall (customer logos now sit only beside their quotations); the four identity cards and six use-case cards (merged into the four lanes); Build/Manage/Secure tabs (replaced by the drawn Flow and its annotations); "Why customers choose Descope" (its claims carried by the annotations); the quote and auth-method carousels (everything visible); the integrations band (merged into the drawn Flow's annotations); the Slack "Real person here" bubble (replaced by Chat with Sales at the end). Added: the founders' sentence from /about as the story's opening.

## Fresh eyes

Round 1 critic (`design-soul-3/critique/round-1.md`): **composed, only just**. Protect: the Condition node splitting into four lanes crossed by the ATO bar, and the Start-to-End spine. Three changes and what was done:

1. *Carry the Flow through frames 7-9.* Done, with one part declined. Each lane now ends in the quotation that proves it: Users is GoFundMe, Business customers is 6sense, Partners is Databricks ("user portal for external stakeholders"). The AI agents lane has none, because no agent quotation exists on the page and none was invented. The four lanes merge back into the rail at "One platform for all your external identities". All nine logos moved to one row at the foot of the first screen. Declined: cutting the testimonials to three or four. The Keep list carries all nine, so the other six are compressed into one three-column frame ("Six more teams, in their own words").
2. *Make the Flow the figure of the first screen.* Done. The line leaves the Start ring across the top into a large drawn Flow in the right half, which ends in a filled "Signed in" port. The headline is 72px. The leaked caption is replaced by "Illustration of a sign-in Flow, not a screenshot. The solid line is the path taken." Beat 3 now shows the same Flow after one edit (the magic-link screen struck through and replaced by passkeys, "the app is not redeployed"), and the four facts are cut to two lines.
3. *Finish the ends and fix the phone.* Done. "Ready for liftoff?" sits in an End node box drawn like the Condition box, with a filled port on the rail. "Start" is centred over its ring. On the phone there is a Menu control (native disclosure, with Log in inside), a visible Log in link, the Start label at the text margin, and one vertical Flow with nodes of one width.

Strip comparison against `design-soul-3/draft/`: frame 1, frames 6-7 and frame 11 changed visibly. The 8/9 plateau is gone and the page went from 12.2 to 11.8 screens. On the first screen the quiet-rectangle reading fell from 0.27 to 0.09, because the empty right half is now the drawing. One round only; no second critic.

## Pictures

No generated pictures. The Flow drawings are SVG/HTML in the page's own type, captioned as drawings. Customer and Descope logos are the real files from descope.com.

## Builder and lint

Hallmark 2.0.0, custom route. Final sloplint (`--render`) after the revision: 0 FAIL, 0 WARN, 1 REFLEX (79, dismissed in the stamp: the check does not count the logo row as hero content), 1 ANSWERED (F15), 4 DISMISSED (42, 59, 23 and 41 on the 2px entry line), 9 NOTE (word budgets and stock words on Descope's own verbatim copy). Waived: 64 (mono on node labels in the drawings).

## Not checked, unsure, placeholders

- The risk branch ("Risk high?" to "Step-up / OTP"), the "Signed in" port and the passkeys edit in beat 3 are illustrative; both captions say "Illustration ... not a screenshot". The other three node names come from the live hero.
- Which lane each of the three moved quotations proves is my reading of the quotes, not Descope's labelling.
- "Each one is a node you drop into a Flow" (auth methods): plausible from /flows, not verified per method.
- One Tap links to the passwordless page; its own URL was not found.
- "Video overview" from the old hero is gone (target URL not captured); the Use Cases / Resources / Company menus are reduced to five nav links, with all destinations kept in the footer.
- Lane descriptions are trimmed from the live copy, not reworded in substance.
- No keyboard walk-through or screen-reader pass; focus styles checked in CSS only. No motion besides button colour transitions.
- External links not each checked live.
