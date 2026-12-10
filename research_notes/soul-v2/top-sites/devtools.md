# devtools: best-designed developer-tool, infrastructure, security and open-source sites (captured 2026-12-10)

## Sources and selection

- **Evil Martians, "We studied 100 dev tool landing pages, here's what really works in 2025"** (Anton Lovchikov, Travis Turner, 8 July 2025): https://evilmartians.com/chronicles/we-studied-100-devtool-landing-pages-here-is-what-actually-works-in-2025. This is not a ranking. It describes the *median* devtool page: a centred hero with a big headline and a product shot or code snippet below it, two CTAs, a logo belt right after the hero ("about half" use an auto-scrolling carousel), then a feature block (bento, chess layout or icon-text), curated testimonials, an FAQ and a big final CTA. Its own conclusion is "most pages avoid flashy interactions… centred layout with a max-width container." **I treat this study as the definition of the generic look we have to beat**, not as a list of good sites.
- **Veza Digital, "Best DevTool Website Design Examples: 14 Sites and Why They Work"** (3 Sept 2026): https://www.vezadigital.com/post/best-devtool-website-design-examples. It lists Stripe, Resend, Clerk, Twilio, Vercel, Supabase, PlanetScale, Railway, Neon, Render, Linear, Sentry, Postman and MongoDB. It singles out PlanetScale for "spending real homepage real estate teaching database branching", Sentry for its "distinctive, self-aware voice… with a real init snippet", and Clerk because it "shows prebuilt UI components, because the product is components".
- **Oxide**: brand and site by Pentagram, with a custom cut of GT America Mono used "for both body typography and realtime illustrations" and an ASCII/TUI-derived pattern language (https://www.pentagram.com/work/oxide). Lapa Ninja lists the site in its development-tools category. I found no formal award citation.
- **PlanetScale**: in-house brand team. Designer Jason Long, interviewed by Anthony Hobday, says they wanted "to exit the hype cycle… more shadows, light beams, animations" because "our target audience isn't dazzled with that."
- **Ghostty**: the open-source terminal by Mitchell Hashimoto. It is regularly cited on Hacker News and in design circles for its animated ASCII hero. This choice is my judgement, not a list entry.
- Godly and Land-book could not be read here (Godly would not resolve; Land-book sits behind a Cloudflare challenge), so I could not use them as sources.

**The five, and why they differ:** PlanetScale (database; light, one monospace size, text as the whole design), Oxide (infrastructure hardware; dark, technical-drawing system), Ghostty (open source; one screen, the product's own medium as the image), Sentry (devtool or observability; illustrated maximalism and comic voice), Clerk (identity and auth; the product component is the hero).

**Captured but rejected, used as foils:** WorkOS, Tailscale and PostHog.
- **WorkOS** is the textbook generic page: a purple-to-blue gradient on "Enterprise Ready.", a 24-cell logo wall, and a navy code panel with a glow.
- **Tailscale** in its Dec 2026 state has lost its old illustrated character. It now has a centred headline, a row of five icon tabs, a logo wall of about 18, a grid of about 100 integration icons and a dark final-CTA slab. The headline line ("Maybe don't put it on the public internet.") has character. The layout does not.
- **PostHog** is characterful (a fake desktop OS with icons, windows and a hedgehog), but I left it out for space. Its folds are in `captures/devtools-posthog-*`.

All captures are in `research_notes/soul-v2/captures/devtools-*`. That includes `devtools-sentry-s01-marketingoff.png`, which shows Sentry's "marketing mode" toggle switched off. Crops I used while looking are not saved in the repo.

---

## 1. PlanetScale (planetscale.com): database

- **One-line idea:** *The page is a README.* One monospace font at one size; the content's own structure (paragraphs, bullet lists, tables, ASCII diagrams) is the layout.
- **Measured:** 246 of 246 text nodes are in `ui-monospace`. Every visible text node in the first screen is 16px, so the largest-to-smallest size ratio is **1:1**. The "headline" ("The world's fastest and most scalable cloud databases") is 16px bold with a 2px orange rule on its left. That is **1.1% of viewport width**. Page height 8101px.
- **Theme system (count of recurrences):**
  1. One typeface at one size. Every section, every time.
  2. A hairline-box grid (1px black borders, no radius). It appears as the logo grid (65 cells), the product tab bar (3 cells), the diagram boxes (10) and the footer link table (5 columns).
  3. Blue underlined-style links inside running text, 40+ of them. Product names are links mid-sentence (Vitess, Neki, PlanetScale Metal), the way a doc page links.
  4. Dotted-rule section dividers: `.......` lines between Performance, Uptime, Cost, Security and Features (5).
  5. Quote blocks with a left bar and "– Name @ Company" set like a code comment, after almost every section (7).
- **Gestalt:** Grouping comes from left alignment on one text column (x≈176) plus enclosure only where the content is itself a table. First two screens: about 65 logo cells, 3 tab cells and 3 nav buttons, so about 70 boxes. That is dense on purpose: the logo wall *is* the hero image. Figure and ground are clear: black type on #fafafa. Eye path: (1) yellow announcement bar, the only saturated band; (2) orange "Get in touch" button and the orange rule at the headline; (3) the logo grid as one big textured block.
- **Negative space:** About 30% of the first screen is empty (estimate). The largest empty area is the right margin past the 1088px text column. Space between sections and within them is about 80px to 24px, roughly 3:1 (estimate). The layout is left-aligned and asymmetric. It is dense on purpose everywhere.
- **Colour:** Three hues do work: orange (#f35815-ish) for CTA and rule, link blue, and yellow for the banner only. About 92% of the page is off-white. Orange appears 3 times, blue about 40 times.
- **Story arc:** announcement bar → plain-text pitch (light, dense, type) → **65-cell logo grid (the climax of proof, placed second)** → one Cursor quote → tabbed Vitess / Neki / Postgres explainer with an **ASCII-style architecture diagram** (VTGate → 3 Primaries → 6 Replicas) → Performance: a *real product chart* (p50/p95/p99 latency dropping off a cliff after migrating to Metal) with a caption → Uptime (bullets) → Cost → Security (compliance bullets, no badges) → Features (long bulleted spec list) → footer table. The tempo hardly changes; it reads like a spec sheet. The turn is the latency-cliff chart, the only curve on the page. The ending does not call back to the opening. It simply runs out, like a document. **It is a stack, but a deliberate one.**
- **Transitions:** continuous ground, dotted rules and section titles underlined like headings in a man page. No hard cuts.
- **Imagery:** No photos, illustrations or 3D. There are two kinds of image: a diagram drawn in box characters (double-line borders for primaries, a dithered fill for VTGate, dashed fan-out lines with ▼ arrowheads), and an un-retouched product screenshot of the Insights chart. The treatment is consistent: everything looks like it came out of a terminal or an admin console.
- **The human mark:** The VTGate box is filled with a stipple/dither pattern while the Primaries get double borders. Somebody chose box-drawing weights to encode hierarchy (router > primary > replica) without colour.
- **What an AI would have done instead:** a dark hero with a 64px gradient headline "The fastest database in the cloud", a glowing 3D database cylinder, an auto-scrolling belt of 8 grey logos, a bento of 6 feature cards with icons, a code panel showing `pscale connect`, and a gradient final CTA. The real page refuses every one of these. Instead it gives one size, no hero visual, full-colour logos in a ruled grid, a diagram made of type, and a real chart with a real caption.

## 2. Oxide Computer (oxide.computer): on-prem cloud infrastructure

- **One-line idea:** *A technical drawing of a machine, annotated in its own terminal.* Every image is labelled like a figure in a spec ("FIG. 1 OXIDE CLOUD COMPUTER", "FIG. 2 OXIDE WEB CONSOLE", "FIG. 3 OXIDE COMPUTE SLED"), and leader lines connect UI to hardware.
- **Measured:** 2 typefaces (SuisseIntl 240 nodes, GT America Mono 284 nodes, so mono is used *more* than sans). Hero headline 65px, which is **4.5% of viewport width**. Smallest text 11px, a **≈6:1** ratio. Ground is `oklch(0.162 0.01 260)` (blue-black). Page height 9860px.
- **Theme system:**
  1. "FIG. n" caption labels in boxed mono caps (3 numbered, plus mono-cap section labels such as ELASTIC COMPUTE ▶ ×4).
  2. Phosphor green as the *only* accent (rack drive bays, RUNNING badges, "SIGN IN WITH SSO", CLI tab underline, quota chart fill). It recurs in every section, about 12 places.
  3. ASCII/isometric line drawings made of `+ - | .` characters (the two-options comparison, the workload visuals, the closing bar pattern ▎▎▎), at least 5.
  4. Hairline 1px leader lines and grid rules (hero CLI → rack, the vertical rule descending from the photo bento, the numbered spec table around the sled), at least 4.
  5. Two-tone headlines: the first clause bright, the rest grey ("One integrated platform. *Compute, storage, networking…*", "For decades, enterprises only had two options for running compute. *Both required compromise.*"), 4 times.
- **Gestalt:** Grouping by enclosure in dark panels about 4% lighter than the ground, with no borders on most panels. First two screens: CLI panel, 2 nav buttons, 2 photo tiles, 4 mini-UI tiles, so about 9 boxes. Eye path: (1) the rack render, large and lit green on the right; (2) the 65px headline lower left; (3) the CLI panel top left, which the leader line pulls you to, typing `oxide auth login` → `oxide instance create`. The hero is deliberately *bottom-left headline, top-left code, right-side object*, not centred.
- **Negative space:** About 45% of the first screen is empty (estimate). The biggest empty area is the column between CLI panel and rack, and the leader line crosses it, so the emptiness becomes a connection. Space between sections and within them is about 220px to 40px, roughly 5:1. The layout is off-centre throughout. It is dense on purpose in the mini-UI tiles and the web-console figure (real-looking tables of instances).
- **Colour:** Two hues: green, plus a rare red used only for failure (`~> STATUS ERROR AB-80` in the "traditional on-prem" drawing) and a tiny purple for role tags. About 95% of the page is near-black. Green is the only colour in about 80% of the screens.
- **Story arc:** hero (CLI + rack, FIG. 1) → "One integrated platform" (photo bento: rack corner, rack in a white room, a "Rack 6 INITIALIZED / SIGN IN WITH SSO" UI chip on the photo) → four mini product UIs (instance list, firewall rules, power readings, disk quota) → **the turn: "two options" ASCII comparison**, with on-prem as a tangle of boxes with red error text and public cloud as a small rented box → "For the first time…" bento (root of trust, API snippet, cost, "2-hour setup") → **climax: FIG. 2, the full web console** → newsletter strip → workloads grid → FIG. 3 compute sled with a numbered spec list on a drafting grid → "Manage your cloud" (multitenancy with **user roles `SILO.COLLABORATOR`, `SILO.VIEWER`, inherited `SILO.ADMIN`** shown on a hovered user, and a quota chart) → three plain cards → "Modernize your infrastructure" CTA with the ASCII bar motif → footer that ends on "**The cloud you own**", the line from section 2. The page has a beginning, a turn and an ending.
- **Transitions:** continuous dark ground. Hairline rules and leader lines physically run from one block to the next (the vertical rule from the photo bento drops into the next section's baseline rule).
- **Imagery:** studio 3D renders of the real rack and sled (photoreal, dark, with green-lit drive bays), real-looking product UI fragments, and ASCII drawings. All three share one palette (black, grey, phosphor green), so render, UI and type-drawing read as one family.
- **The human mark:** The demo project in the web console is called "Maze War", the 1973 networked game. The instance names ("mumble", "cassette-1", "four-star") are not lorem ipsum either.
- **What an AI would have done instead:** a centred "The Cloud Computer" headline with a radial glow behind a floating rack, and a feature bento with Lucide icons. The real page instead annotates everything as a figure, puts real UI states on photos, draws the competitor comparison in ASCII with one red error, and lets green mean "on" and nothing else.

## 3. Ghostty (ghostty.org): open-source terminal emulator

- **One-line idea:** *The homepage is a terminal window running the logo.* One screen and one object. The image is made of the product's own material (monospace glyphs, animated).
- **Measured:** page height is **900px, exactly one viewport**. 2 typefaces (JetBrains Mono for 103 nodes, i.e. the ASCII art; Pretendard for 16, the copy). The only sentence is 16px, the ASCII glyphs about 10px. Ground rgb(15,15,17). The ASCII ghost animates: two captures taken seconds apart show different frames.
- **Theme system:** (1) the macOS window frame with traffic lights and a "👻 Ghostty" title, used once and filling about 60% of the viewport; (2) ASCII density shading (`@ $ % * + = ~ ·`) that builds the ghost, its weight coming purely from character density; (3) one electric blue for the outer ring glyphs and the Download button border, 2 uses; (4) grey on near-black for everything else.
- **Gestalt:** 3 boxes on the whole site (the window and 2 buttons). The figure is unmistakable. Eye path: the moving ghost → the one-line description → Download (blue border) versus Documentation (grey border).
- **Negative space:** About 55% of the first screen is empty outside the window (estimate). Inside, the art is centred with wide margins. The layout is symmetric and centred, the one site of the five that is, and it can be because there is only one object.
- **Colour:** 2 hues (grey and blue). About 95% near-black.
- **Story arc:** none on the homepage. It is a single held frame: title card → one sentence → two doors. The "story" is moved entirely into the docs. This is a valid open-source move (the README-as-site, cut to its minimum), but it does not show how to tell a longer story.
- **Transitions:** none.
- **Imagery:** type as image, generated and animated in the medium the product renders.
- **The human mark:** the blue ring characters change from `+` to `=` to `x` to `o` around the circumference, a hand-tuned edge, and the ghost blinks.
- **What an AI would have done instead:** a hero with "The fastest terminal emulator", a screenshot of a terminal with a gradient glow, a feature grid (GPU accelerated, native UI, cross-platform, ligatures), GitHub-star counters and a testimonial wall. Ghostty cuts all of it and trusts one animated object plus a single sentence. **Caveat:** it is celebrated mostly because it is so radical. As a model it only fits products whose audience already knows why they came.

## 4. Sentry (sentry.io): application monitoring (devtool, observability)

- **One-line idea:** *A comic book about bugs, with the product UI drawn into the panels.* A giant custom display face, hand-drawn creatures, and every object on a hard black offset shadow.
- **Measured:** 3 typefaces (Rubik 427 nodes, custom display "WonkyChonk" 58, ui-monospace 395). Hero "QUIT BUGGIN'" is **300.8px, 21% of viewport width**. Smallest first-screen text 13px, a **≈23:1** ratio. Ground rgb(239,239,239). Height 9396px.
- **Theme system:**
  1. Hard offset black shadow (about 8px down-right, no blur) on every button, code block, product panel and the toggle card: 25+ instances.
  2. WonkyChonk display caps for every section title ("THE PART WHERE WE NAME-DROP CUSTOMERS", "SLOPWARE FACTORY", "GET STARTED IN MINUTES", "FIX IT"), 8 times.
  3. Pink-yellow-lime-purple bug and creature illustrations perching on the edges of product panels, 10+.
  4. Self-mocking copy ("considered 'not bad' by millions", "You didn't read the diff. We're not judging.", "You made it to the footer! Your reward is one last pitch").
  5. Product UI redrawn as dark-purple illustrations: real labels like TypeError, POST /api/checkout, 500 and a stack-trace line in pink, with everything else greeked into bars. 4 panels.
- **Gestalt:** Grouping by alternating left/right (chess) and by the hard-shadow enclosure. First two screens: 3 buttons + toggle card, then a borderless logo wall. **Box count about 5, low.** Eye path: (1) QUIT BUGGIN' (21% vw, black); (2) the pink three-eyed creature, which overlaps the type; (3) the pink "SET IT UP" button beside a 4-line tagline top right.
- **Negative space:** About 25% empty in the first screen (estimate), since type and illustration fill it. Further down the page opens up a lot, roughly 150px to 30px between and within sections. Off-centre: the headline is offset left, the tagline and CTAs sit in the top-right corner, and the "marketing mode" card hangs off the left edge, rotated.
- **Colour:** 5 hues working (pink #ff45a8-ish, yellow, lime, purple, black). Grey ground about 65%. Pink is the primary CTA colour, 6+ times.
- **Story arc:** QUIT BUGGIN' hero → "the part where we name-drop customers" (a logo wall that mocks itself, about 50 logos borderless) → giant marquee "CATCH IT. FIX IT. MOVE ON." (tempo change: type at full bleed) → carousel monitor → "SOFTWARE FACTORY? MORE LIKE SLOPWARE FACTORY" (topical turn to AI-written code) → 3 chess-layout product panels → "FOR HOWEVER YOU MAKE BUGS" (agents) → **GET STARTED IN MINUTES** (a real `pip install` and `sentry_sdk.init()` with a language dropdown, the climax for a developer) → security badges ("built to be secure, designed to not get in your way") → footer pitch → **a full-bleed "FIX IT" in white display type dissolving into the black footer**, the call-back to QUIT BUGGIN'. A clear beginning, turn and ending.
- **Transitions:** continuous grey ground with the giant-type marquee as a hinge. One hard cut, to the black footer.
- **Imagery:** custom illustration (in-house style, grainy fills, consistent palette), plus illustrated product UI. Highly consistent.
- **The human mark:** the "MARKETING MODE ON/OFF" toggle. Switching it off (captured: `devtools-sentry-s01-marketingoff.png`) replaces the hero with "NO MARKETING. NO VALUE PROPS. NO LOGO RIVERS. What's the point? Everyone already uses us." plus a chat box labelled `marketing.js disabled`. The site turns the reader's suspicion of marketing into a feature.
- **What an AI would have done instead:** "Application monitoring for every developer", a dashboard screenshot on a purple gradient, a logo belt, and feature cards for errors, tracing and replays. Sentry keeps the same order (hero → logos → features → code → security → CTA) and rewrites every block in its own voice and drawing hand. **Lesson: the structure can stay standard if every block is authored.**

## 5. Clerk (clerk.com): authentication and user management (identity)

- **One-line idea:** *The product's own component is the hero, set in a quiet lab.* The live, typing sign-in card sits centre stage, with neighbouring components (user profile, org switcher) ghosted around it like specimens.
- **Measured:** 3 families (geist-style sans `geistNumbers` 326 nodes, `soehneMono` 48, system sans 221). Headline 56px, **3.9% vw**. Smallest 9px (labels inside the ghosted components), about 6:1. Ground #f7f7f8 alternating with about #131316. Height 7695px.
- **Theme system:**
  1. **The chamfered notch**: light and dark sections meet along a trapezoid with 45° cut corners, like a card slot or a key blank. 4 transitions.
  2. Real components rendered live (sign-in, "Last used" badge on Google, typing cursor in `chris.walker@example.com`, user button, org switcher, role picker with avatars), in about 6 places.
  3. Monochrome dim 3D "objects" in the dark bento for abstract security ideas: 6 OTP slots, a laptop with Device/Browser/Location rows for sessions, a phone for SMS, a random-string field for magic links. 12 cards.
  4. Monospace command chips (`$ npx clerk@latest init`, `› Require MFA with an authenticator app`), mixing shell commands and natural-language prompts. About 12 chips fading at the edges.
  5. Tiny purple or cyan eyebrow labels ("User authentication", "Multi-tenancy", "Frameworks"), 5.
- **Gestalt:** Enclosure (rounded cards with 1px borders), heavier than the others. First two screens: nav pill, copy-prompt pill, tab bar, demo frame, sign-in card, about 3 ghosted cards and the sub-tab bar, so about 10 boxes. Eye path: (1) the 56px black headline, left-aligned; (2) the white sign-in card, sharp in the middle of a blurred field; (3) the "Copy prompt" pill with agent logos, floated right.
- **Negative space:** About 50% empty in the first screen (estimate), mostly the right half beside the headline, which holds only the copy-prompt pill. Space between and within sections about 200px to 40px, plus the notch. The headline is left-aligned and off-centre over a centred demo.
- **Colour:** neutral plus a very small purple. About 55% light and 45% dark by area. The accent appears in under 10 small places.
- **Story arc:** hero (headline + tabbed live component: User Authentication / Multi-tenancy / Enterprise Authentication / MCP Authentication) → 5 logos only → notch → **dark bento "Auth that keeps evolving"** (12 cards; dense, dark) → notch → B2B multi-tenancy (light: roles and permissions with real avatars and a role picker, auto-join, invitations) → "Agents build faster…" (command-chip marquee) → notch → dark frameworks and integrations grids (line-icon logos in a hairline grid) → notch → FAQ → testimonials wall → footer. There is a light/dark rhythm, but no climax or call-back. **Honest verdict:** the hero is excellent. The dark 12-card bento is close to the generic pattern and is rescued only by the specific little 3D objects. The bottom third (FAQ, tweet wall) is ordinary.
- **Transitions:** the notch is the signature, a shared shape at every light/dark change.
- **Imagery:** the real product UI (the components *are* the product), plus restrained grey 3D renders for invisible concepts.
- **The human mark:** the "Last used" badge on "Continue with Google" and the blinking cursor in the email field. These are product details only someone who builds sign-in forms would think to show.
- **What an AI would have done instead:** "Authentication made simple" on a dark gradient with a lock icon in a glowing circle, a code panel with `<SignIn />`, and a bento of 6 icon cards (MFA, SSO, Passkeys…). Clerk puts the *component itself* on the page, in its real states.

---

## Cross-site findings

### What all five share, lens by lens

- **One idea, named in the medium of the product (5/5).**
  - PlanetScale is a document.
  - Oxide is a spec drawing plus a terminal.
  - Ghostty is a terminal window.
  - Sentry is a comic about bugs.
  - Clerk is a component lab.
  - In each case the idea comes from *what the product is made of or what it does*, not from a style trend. The generic sites (WorkOS, Tailscale) have no such idea that I could name.
- **Monospace as a structural voice, not decoration (5/5).** Mono carries 100% of text at PlanetScale, 54% of text nodes at Oxide, 87% at Ghostty, 48% at Sentry and 13% at Clerk. In every case it marks "this is real machine output" (commands, labels, figure captions, status), so it is never just the body-text font.
- **Code and diagrams are drawn in type, not in pictures (4/5).** PlanetScale's VTGate diagram is box-drawing characters. Oxide's comparison and workload drawings are ASCII isometrics. Ghostty's logo is ASCII. Clerk's chips are mono. Only Sentry *illustrates* its code, and even there the illustrated panels keep real error text in mono.
- **Product truth beats product shots (5/5).** A real chart with a caption (PlanetScale). Real console states with plausible names, RBAC roles and quotas (Oxide). The live component with "Last used" and a typing cursor (Clerk). The product's own rendering (Ghostty). Real `sentry_sdk.init()` with a language selector (Sentry). None uses a polished 3/4-perspective dashboard screenshot on a gradient.
- **One accent colour with one meaning (4/5).** Green means "on/running" (Oxide). Orange means "act" (PlanetScale). Blue means "go" (Ghostty). Purple marks section labels (Clerk). Sentry is the exception at 5 hues, and it holds together because the hard black shadow and the one illustrator's hand unify them.
- **The hero is off-centre or has no "hero" at all (4/5).** Only Ghostty is centred, because it has one object. Evil Martians found centred heroes in "the vast majority" of 100 pages, so off-centre is itself a differentiator.
- **Voice in the headlines (4/5):** "QUIT BUGGIN'", "On-prem that feels like the public cloud", "Maybe don't put it on the public internet" (Tailscale foil), and "The world's fastest…" set at 16px, which is a voice of its own. Clerk's "Everything you need for authentication" is the plainest.
- **Logo walls are either refused, made into the design, or mocked.** PlanetScale turns them into a 65-cell ruled table that *is* the hero image. Sentry captions its wall "The part where we name-drop customers". Clerk shows only 5. Oxide shows 4 in a faded strip. Ghostty shows none. **None uses the grey auto-scrolling belt that Evil Martians found on about half of 100 pages.**

### Where they differ and still work (style is not principle)

- **Light or dark:** PlanetScale and Sentry are light, Oxide and Ghostty dark, Clerk alternates. Dark is not a "devtool" requirement.
- **Type scale:** from 1:1 (PlanetScale, everything 16px) to 23:1 (Sentry, 300px headline). Both extremes work. The 4 to 6:1 middle (Oxide, Clerk) works only because the imagery carries the weight.
- **Length:** 900px (Ghostty) to 9860px (Oxide).
- **Illustration:** none (PlanetScale, Ghostty), photoreal 3D (Oxide), comic (Sentry), dim 3D objects (Clerk).
- **Box count in the first two screens:** 3 (Ghostty), about 5 (Sentry), about 9 (Oxide), about 10 (Clerk), about 70 (PlanetScale). Density is fine when it is *one* structure (a table), not many unrelated cards.
- **Structure:** Sentry keeps the textbook section order and wins on authorship. PlanetScale keeps a flat document order and wins on restraint. Oxide builds a real narrative with a turn and a call-back. So the narrative arc helps but is not required. **Authorship of every block is required.**

### How they show a technical product with character (for authorization, identity and database sites)

1. **Pick the product's native material and build the page out of it.**
   - A database's material is tables, query plans, replication topologies and latency percentiles. PlanetScale draws its topology in box characters and shows a p99 cliff.
   - An authorization product's material is policies, roles, relationships, decision logs and allow/deny results. Oxide already shows the pattern: a user row hovered to reveal `SILO.COLLABORATOR` and an inherited `SILO.ADMIN`, and a firewall rule table with Allow/Disallow.
   - An identity product's material is the sign-in form, the session list and the device. Clerk shows these live.
2. **Show states, not screens.** Status words (INITIALIZED, RUNNING, STOPPED, Last used, 500, ERROR AB-80, Allow/Disallow) in mono badges do more than any full screenshot. For authz, the natural equivalent is a decision trace: `user:alice → viewer of doc:42 → ALLOW (via team:eng)`.
3. **Treat diagrams as typography.** Use monospace boxes, box-drawing weights for hierarchy, dashed fan-out lines and ▼ arrowheads, and label figures "FIG. n". Colour only on failure (Oxide's single red error). That makes a diagram look like an engineer drew it, and it scales with the type system instead of fighting it.
4. **Caption every image like evidence.** "FIG. 2 OXIDE WEB CONSOLE". "The graph above displays the p50, p95, and p99 change after moving a database to Metal." A caption turns decoration into proof.
5. **Make the comparison a drawing, not a table of checkmarks.** Oxide draws the competitors (a tangle of on-prem boxes with an error, a small rented cloud box) and lists costs under each.
6. **Voice comes from naming the reader's suspicion.** Sentry's "marketing mode" toggle and "name-drop customers"; PlanetScale's refusal to use a big headline; Tailscale's "Maybe don't put it on the public internet."

### How they avoid "dark page, gradient, code panel, logo wall"

| Generic element | What the best do instead |
|---|---|
| Dark page by default | Light ground (PlanetScale, Sentry, Clerk hero), or dark that *means* something (Oxide's dark is the data-centre room, Ghostty's is the terminal) |
| Gradient headline or glow | 0 of 5 use a gradient on type. Emphasis comes from two-tone grey/white (Oxide), size (Sentry), weight (PlanetScale bold at 16px) or position |
| Floating code panel in a glow | Code is *inline* and runnable (Sentry's `pip install` with copy button), part of a scene (Oxide's CLI joined to the rack by a leader line), or a list of chips (Clerk). A panel never stands alone as decoration |
| Grey auto-scrolling logo belt | A ruled table (PlanetScale), a self-mocking caption (Sentry), 5 logos (Clerk) or none (Ghostty) |
| Bento of icon cards | When there is a bento, each tile holds a specific product state or object (Oxide's quota bar, Clerk's 6 OTP slots), never a generic icon |

### Ten rules a design agent could follow (each testable on a render)

1. **Name the material.** Before layout, write down what the product is made of (tables, policies, sessions, packets). At least 3 visuals on the page must be built from that material. *Test: for each of the 3 largest images, can you say which product object it depicts? 3/3 must be yes.*
2. **No gradient on text, no glow behind a code panel.** *Test: sample headline pixels for more than one hue; check for blurred halos around dark panels. Both should be zero.*
3. **Monospace is reserved for machine truth.** Commands, IDs, status, figure labels, numbers. *Test: every mono string on the page should be something a terminal, API or log could print.*
4. **Every product image shows a state.** It contains at least one status word, value or decision (RUNNING, ALLOW, 3 ms, Last used). *Test: OCR each product image and count state tokens, at least 1 each.*
5. **Caption figures.** Every diagram or chart carries a "FIG."-style label or a one-sentence caption saying what it proves. *Test: every image larger than 400px has text within 40px of it that is not a section title.*
6. **Diagrams are drawn in the type system.** Use the page's mono font, 1–2 line weights and at most one signal colour (for failure or deny). *Test: diagram colours are within the page palette plus at most 1 signal hue, and diagram text uses a page font.*
7. **One accent, one meaning.** *Test: count saturated hues used on interactive or status elements. At most 2, each mapping to a single meaning (act / ok / fail).*
8. **The logo wall is not a grey belt.** Either at most 6 logos, or a structured table, or captioned in the site's voice. *Test: no horizontally auto-scrolling row of more than 6 greyscale logos directly below the hero.*
9. **Hero is asymmetric, unless the page has exactly one object.** *Test: the headline's bounding-box centre is more than 10% of viewport width away from the page centre line, or the first screen contains at most 3 elements.*
10. **End on the opening.** The last full-width block repeats or answers the first headline (QUIT BUGGIN' → FIX IT; "The cloud you own" → footer). *Test: the final section's display text shares a key word or phrase with the hero or second section.*

(A bonus, harder to automate: **the most opinionated detail should be one a practitioner would recognise.** Examples are the "Last used" badge, the dithered VTGate box, the Maze War project name and the marketing-mode toggle. Test by asking a domain engineer to point at one detail they would not expect from a template.)

### Numbers

| | PlanetScale | Oxide | Ghostty | Sentry | Clerk |
|---|---|---|---|---|---|
| Category | database | infra / hardware | open-source terminal | devtool / observability | identity / auth |
| Ground | light #fafafa | dark oklch(.162 .01 260) | dark #0f0f11 | light #efefef | light #f7f7f8 / dark bands |
| Page height (px) | 8101 | 9860 | 900 | 9396 | 7695 |
| Typefaces (measured) | 1 (mono) | 2 (Suisse + GT America Mono) | 2 (Pretendard + JetBrains Mono) | 3 (Rubik, WonkyChonk, mono) | 3 (Geist-type, Söhne Mono, sans) |
| Share of text nodes in mono | 100% | 54% | 87% | 48% | 13% |
| Largest type, first screen | 16px | 65px | 16px (art ≈10px glyphs) | 301px | 56px |
| Headline as % of viewport width | 1.1% | 4.5% | n/a (no headline) | 21% | 3.9% |
| Largest:smallest type ratio | 1:1 | ≈6:1 | ≈1.6:1 | ≈23:1 | ≈6:1 |
| Boxes in first two screens (est.) | ≈70 (one table) | ≈9 | 3 | ≈5 | ≈10 |
| Empty share of first screen (est.) | ≈30% | ≈45% | ≈55% | ≈25% | ≈50% |
| Between:within section spacing (est.) | ≈3:1 | ≈5:1 | n/a | ≈5:1 | ≈5:1 + notch |
| Hues doing work | 3 (orange, link blue, banner yellow) | 1 (+ red for error only) | 1 (blue) | 5 | 1 (purple, tiny) |
| Dominant colour share (est.) | ≈92% off-white | ≈95% near-black | ≈95% near-black | ≈65% grey | ≈55% light / 45% dark |
| Hero layout | left-aligned text | off-centre (code TL, headline BL, object R) | centred single object | off-centre type + corner CTA | left headline over centred demo |
| Logos near top | 65 in ruled grid | 4 faded | 0 | ≈50, self-mocking caption | 5 |
| Gradient on type | no | no | no | no | no |
| Code/diagram treatment | box-char ASCII diagram + real chart | ASCII isometrics, CLI joined by leader line, FIG labels | ASCII animated logo | illustrated panels with real error text; real SDK snippet | live component; mono command chips |
| Ending calls back to opening | no (document ends) | yes ("The cloud you own") | n/a | yes (QUIT BUGGIN' → FIX IT) | no |

Foils for contrast (not in the five): WorkOS has a gradient headline, a 24-logo grid and a glowing code panel. Tailscale 2026 has a centred headline, 5 icon tabs, about 18 logos, about 100 integration icons and a dark CTA slab. Both are competent, both are the generic look, and both are in identity or security, which is exactly the category our skill has to redesign.
