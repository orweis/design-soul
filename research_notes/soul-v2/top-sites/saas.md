# Top sites, lens `saas`: best-designed B2B software marketing sites (captured 2026-12-10)

## Source and selection

The galleries named in the brief mostly could not be read from here:
- godly.website now returns a 301 to `recent.design/?ref=godly`, so Godly as a ranking no longer exists in the form the brief assumes.
- Land-book and Lapa Ninja returned about 5 KB shells (JS-only or bot wall).
- Siteinspire returned no listing.
- Awwwards could not be fetched.
- The Webby page needs a login. The 2026 Webby website winners found by search (Exo Ape, Vide Infra) are agency and art sites, not SaaS.
- An Awwwards search found one Mercury Honorable Mention (mercury.com/command, Jul 2026) and no SOTD for Linear, Attio, Raycast or Clerk.
- SaaS Landing Page (saaslandingpage.com) did load, but its current front page is small startups (Baseten, Trustly, Telli…), none of which recur elsewhere.

So the selection rests on studio and vendor "best SaaS websites" lists. I counted how many lists named each site:

| List (URL) | Date | Names among candidates |
|---|---|---|
| gripped.io/b2b-saas/best-saas-websites/ | mod. 2026-11-11 | Stripe #3, Notion #9, Clay #10 |
| colorlib.com/wp/saas-website-examples/ | 2026-12-08 | Ramp, Notion, Linear, Stripe, Figma, Vercel, Attio, Clay, Reflect |
| saasfactor.co/blogs/saas-website-design-examples | 2026 | Stripe #1, Linear #2, Notion #3, Figma, Vercel, Ramp, Framer, Attio |
| azurodigital.com/saas-website-examples/ | 2025-10-28 | Stripe #2, Notion #3, Linear #4 |
| blendb2b.com/blog/the-15-best-saas-website-examples | mod. 2026-07-10 | Ramp, Figma |
| eleken.co/blog-posts/best-saas-website-examples | updated | Reflect #1, Clay, Attio, Claude |
| merge.rocks/blog/best-saas-websites-2026-… | 2026-03-10 | Reflect, Granola, incident.io (none of the usual names) |
| framer.com/blog/best-saas-websites/ + tech-website-design-examples | 2025-10 / 2026-11 | Framer-built startups only (no overlap) |
| wisepops.com/blog/best-saas-websites | 2026 | Ramp (per search snippet) |

Tally: Stripe 4, Notion 4, Ramp 4, Linear 3, Attio 3, Figma 3, Clay 3, Reflect 3, Vercel 2.

I chose **Stripe, Linear, Notion, Ramp and Attio**. They are the top five by count, with Attio taking the tie among the 3s because it is the most cited for craft. They also span the range: one dark product site (Linear), one light site led by a gradient (Stripe), one light site led by painting and photography (Notion), one light site with a single acid accent (Ramp), and one light site built on a ruled frame (Attio). Four of the five are not dark-mode-with-gradient.

Caveat on the lists: most are agency content marketing, and the studio-run ones (merge.rocks, Framer) mostly promote their own clients or platform. The overlap across the generic lists reflects reputation as much as fresh judgement. All five sites were captured live on 2026-12-10, and every homepage has been rebuilt around "agents" in 2026, so older praise refers to different pages.

Captures are in `research_notes/soul-v2/captures/`:
- `saas-<site>-desktop-fold.png`, `-desktop-full.png` (capped at 9000 px), `-mobile-fold.png`, `-text.txt`
- `saas-<site>-s01…sNN.png`: 900 px scroll steps of the whole page. These were needed because Stripe (15000 px), Ramp (13800 px) and Attio (17627 px) run past the cap, and Ramp's scroll-reveal panels capture blank in the full-page shot.

Measurements marked (m) come from computed DOM styles; all others are estimates from the images.

---

## 1. Stripe — stripe.com

- **One-line idea:** a ledger on a blueprint. The page is a quiet, ruled, financial document, and one hot ribbon of colour runs through it as the sign of money moving.
- **Theme system:**
  1. **Visible column rules.** Two hairline verticals at about x=88 and x=1352, plus horizontal hairlines between bands, run the full 15000 px. This is the page's skeleton and is present in every one of the 17 screens.
  2. **The silk ribbon gradient** (orange → pink → violet). It is the hero, then recurs as a card fill in the bento (3 cards), the radial "burst" behind the stats, the Startups/Atlas card corners (2), the platforms banner, and the "Annual letter 2025" tile: about 8 times. It never appears as a flat button colour.
  3. **The two-tone sentence headline.** A dark first clause, then a slate-grey continuation in the same size ("Flexible solutions for every business model. Grow your business…"). Used for 6+ section heads.
  4. **Live numerals.** "Global GDP running on Stripe: 1.76389279%" ticks in the hero, then the stat rows "135+ / $1.9T / 99.999% / 200M+" and "500M+ / 10K+ / 150K+": 3 places.
  5. **One indigo** (#635BFF family) for every button and link.
- **Gestalt:** grouping is by enclosure inside the rule grid: cards sit in columns the rules define. About 11 rounded bordered or filled boxes in the first 1800 px (m). Figure and ground are clear: white document, coloured ribbon. Eye order in the first screen:
  1. The ribbon (the only saturated area, top right, cut by the frame).
  2. The headline, because "your revenue" turns violet where the ribbon passes behind it.
  3. The indigo "Get started" button.
- **Negative space:** about 45% of the first screen is empty white. The largest empty region is the left gutter plus the band above the headline, and it sets the "document" margin. Section gaps are about 120–160 px against 24–32 px inside sections, roughly 5:1. The hero is off-centre on purpose: text left, ribbon bleeding off the top right. The page is dense on purpose in the bento and the customer-story rows.
- **Scale and type:** one face, Söhne (sohne-var) at weight 300 (m). Source Code Pro appears only in code. Fold sizes run 48 to 14 px, a ratio of 3.4 (m). The headline is 48 px, 3.3% of viewport width, and its text spans about 70% of the width. No type is used as image. A 48 px light-weight headline is deliberately modest; the ribbon does the shouting.
- **Colour:** about 4 hues do work (indigo, the orange-pink-violet ribbon, and navy for the developer band). The page is about 80% white or near-white. The indigo accent appears on every CTA, roughly 15 times.
- **Story arc:**
  1. Hero: light, open, ribbon.
  2. Logo strip, inside a rule-bounded band.
  3. "Flexible solutions": a dense bento of product UI on gradient cards.
  4. "Backbone of global commerce": stats plus a radial burst. This is the first climax.
  5. Enterprise: Hertz aerial photo plus an accordion of stories.
  6. Experts: three columns.
  7. Startups: a carousel of customer art (Lovable, Gamma, Runway, Supabase).
  8. Platforms: the ribbon banner plus a quote.
  9. **Tempo change:** a hard cut to a navy developer band with a diagram, stats and code cards.
  10. Back to white: "What's happening", the Annual letter, and **"Book of the week"** (Chernow's *Titan*, with the Stripe Press seal).
  11. "Ready to get started?"
  12. A huge footer.

  There is a beginning (the ribbon), a turn (the dark developer band) and a soft ending, but the ending does not call back to the ribbon. The second half reads as a well-made stack.
- **Transitions:** continuous white ground held together by the column rules. One hard cut into navy and one back out. Nothing is pinned.
- **Imagery:** in-house product UI (localised: a German checkout, € prices), the ribbon render, commissioned aerial photography, and customer brand art in the carousel. The treatment is consistent in the first half and looser in the carousel.
- **The human mark:** "Book of the week", a hardback biography of Rockefeller on a payments homepage. Second mark: the headline words turn violet where the ribbon passes behind them.
- **What an AI would have done instead:** a centred 72 px bold headline, a purple-to-blue mesh gradient behind everything, three icon feature cards, and a logo wall. Stripe instead:
  - uses a *light* 48 px headline set flush left and written as a paragraph;
  - keeps the gradient as one object with a direction that is cropped by the frame;
  - exposes the layout grid as visible rules;
  - makes the hero's "proof" a live number rather than a badge.

## 2. Linear — linear.app

- **One-line idea:** the marketing page is itself an application window. It is a single dark rounded panel set 8 px inside a white page, and everything in it is real product UI at full scale.
- **Theme system:**
  1. **The inset dark panel** (≈ #08090A) with rounded top corners. A white announcement strip sits above it and white page edges show around it. It frames the whole page: 1 object across 10 screens.
  2. **Product UI as the only image.** Issue view, agent chat, workbench model picker, review diff, autopilot checklist, automations: about 9 UI panels, each in the same dim-grey hairline card.
  3. **The two-tone heading.** A white first line with a grey second line ("Build on a shared foundation. / Structured context for your software factory."): 6 times.
  4. **The Intake → Plan → Build → Review pipeline.** It is drawn as a diagram in section 3, and the next sections follow it in that order (foundation, build with AI, review, self-driving operations). The page's order is the product's workflow.
  5. **Light testimonial slabs in the customer's own colour.** White (Sierra), pale blue (Coinbase), grey (Scale), and acid yellow-green for Ramp, which is Ramp's brand colour. These appear 2 times, as the only light objects inside the dark panel.
- **Gestalt:** grouping is by hairline enclosure (bento cells share borders) and by alignment to one left edge at about x=85. About 11 boxes in the first 1800 px (m), mostly nested UI. Figure and ground are clear: bright UI text on near-black. Eye order in the first screen:
  1. The headline (the largest white mass).
  2. The light-grey pill "Get started" (the only light fill).
  3. The product window, whose big chat overlay crosses its edge.
- **Negative space:** about 50% of the first screen is empty, mostly the upper third of black above the headline and the whole right half beside it. That space delays the product so the window reads as an arrival. Section gaps are about 200–300 px against 16–24 px within sections, roughly 10:1, the most generous of the five. Everything is flush left except the closing CTA, which is centred. The page is dense on purpose inside each UI mock.
- **Scale and type:** Inter Variable at weight 590 (m), with Berkeley Mono for code. Fold sizes run 44 to 12 px, a ratio of 3.7 (m). The headline is 44 px, 3.1% of viewport width, the smallest headline of the five; its text spans about 38% of the width. There is no display type. The product window is the display element.
- **Colour:** effectively 1 hue plus greys. The only saturated colours are status icons in the UI and the borrowed customer colours on testimonial cards. About 90% of the page is near-black. There is no brand accent colour.
- **Story arc:**
  1. Hero: dark, open, product window.
  2. Logos.
  3. "Shared foundation": a pipeline diagram plus three bento cells.
  4. "Best place to build with AI": workbench and code agent.
  5. Testimonials: a light interruption.
  6. "Review more than code".
  7. "Self-driving product operations".
  8. "A platform you can build on": text only, sparse.
  9. Testimonials again, with the yellow Ramp slab. This is the loudest moment and the climax of colour.
  10. "Built for the future. Available today.": centred, with the same two buttons as the hero.
  11. Footer.

  The ending calls back to the hero buttons exactly. Tempo changes come only from the light testimonial slabs. In between it is a dignified, even stack; its spine is the workflow order, not visual drama.
- **Transitions:** continuous black ground with no section colour changes. Sections are separated only by large empty bands.
- **Imagery:** 100% in-house product UI, rendered as live HTML or crisp shots at the same grey value. It is extremely consistent. There is no photography or illustration.
- **The human mark:** the model picker in the workbench mock lists real-looking future models ("Claude Opus 5.5, GPT-6.2 Sol…"). The page is up to date down to the dropdown. Also, the Ramp testimonial is set in Ramp's own yellow.
- **What an AI would have done instead:** black with a purple radial glow, a 96 px gradient headline, a floating 3D-tilted screenshot with a reflection, and glowing borders. Linear instead:
  - uses no glow and no gradient;
  - sets a 44 px headline;
  - shows the screenshot flat, at 1:1 and nearly full width;
  - puts the page inside a frame like an app;
  - takes colour only from customers.

## 3. Notion — notion.com

- **One-line idea:** a plain white document with windows onto painted, natural texture. The product is calm paper, and the world around it is organic colour.
- **Theme system:**
  1. **Painterly macro-textures** (foliage greens with one red bloom, oil-paint-like blur) as backdrops behind app windows. They appear in the hero, the "Acme HQ" card cover, and every customer card in the carousel (OpenAI, A24, Figma, Ramp, Cursor, each with its own texture): about 8 times.
  2. **A real macOS window plus dock** framing the product. The hero has a dock with Finder, Safari, Notion, ChatGPT and another app; the carousel cards are all windows: 7 times.
  3. **Centred grotesk headlines** in Die Grotesk 500 at 80 px (m): 4 big headlines, all centred.
  4. **Black pill plus grey pill CTA pair:** 3 times (nav, hero, close).
  5. **Small round pause buttons** on every animation (3), a small sign of care for accessibility.
- **Gestalt:** grouping is mainly by space and centring. Only 4 boxes in the first 1800 px (m), the fewest of the five. Figure and ground are very clear: a black headline on white, then one big textured image. Eye order:
  1. The 80 px headline.
  2. The red blob at the top of the texture image.
  3. The black CTA.
- **Negative space:** about 45% of the first screen is empty, split evenly around the centred column. Section gaps are about 160–200 px against 16–24 px, roughly 8:1. The layout is strictly symmetric. It is dense only in the connector diagram and the carousel.
- **Scale and type:**
  - Die Grotesk carries the headlines. system-ui sets the app mock. Termoli (a serif) sets the footer quote. NotionInter is used here and there.
  - That makes 2 marketing faces plus the UI face.
  - Fold sizes run 80 to 12 px, a ratio of 6.7 (m). The headline is 5.6% of viewport width and its text spans about 51% of the width.
- **Colour:** the interface uses 0 brand hues: black, white and grey only. All colour (greens, red, orange, purple) comes from the textures and app icons. The white share is about 85%.
- **Story arc:** 4820 px, the shortest page of the five.
  1. Hero: centred headline plus a textured window with dock.
  2. "Notion knows what your agents don't": an Acme HQ card orbited by AI app icons.
  3. Three benefit columns.
  4. "All your context, in one place": connectors → a hub glyph → a Company OS diagram.
  5. "The smartest teams already work this way": a carousel of customer workspaces on textures.
  6. "Join the new way of working." plus the same CTAs.
  7. Footer with a McLuhan quote.

  The ending repeats the hero CTAs. The turn is weak, and the page is short and even.
- **Transitions:** continuous white with no hard cuts.
- **Imagery:** painterly textures that look photographic or generated, plus product UI and app icons. The treatment is consistent: every product view sits on a texture.
- **The human mark:** the footer quote, "We shape our tools, and thereafter our tools shape us." (Marshall McLuhan), set in a serif that appears nowhere else.
- **Honest verdict:** this is the most ordinary of the five. Notion's famous hand-drawn illustration system is gone from the homepage. What is left is a clean, centred, template-shaped page; the painted textures are its one distinctive device. Its list placings are reputation lag.
- **What an AI would have done instead:** exactly this layout (centred headline, two pills, a screenshot, three columns, a logo carousel), but with a gradient or stock 3D blob behind the screenshot. The only thing that separates Notion is the choice of textures that look like paintings of nature, plus the restraint of zero UI colour.

## 4. Ramp — ramp.com

- **One-line idea:** a finance tool that proves it is fast by showing work in progress. The page is a calm grey-and-white office, live counters tick, and one acid-lime colour marks every place to act.
- **Theme system:**
  1. **Acid lime** (≈ #E4F222) used only on CTAs and the "Stack" glow. Counted about 8 times: nav "See a demo", the hero button, "Switch in days", "Explore Ramp Intelligence", the Stack underglow, the "See what agents can automate" banner, the closing button, and the footer button.
  2. **Live counters in tabular figures.** "US corporate payments processed by Ramp: 1.0356134%", plus a pinned bottom ticker, "Agents at work today: receipts processed 1,991,867 · accounting fields coded…". There are 2 counter systems; the ticker stays fixed during the hero.
  3. **A dot-grid field** (light-grey dots) behind the hero and drifting into several panels: about 4 times.
  4. **Pale-grey rounded "desk" panels** on which product objects animate (invoice drop, card plus receipt chat, policy doc): about 10 panels.
  5. **The two-tone heading** (black clause, grey continuation): 6 times.
- **Gestalt:** grouping is by enclosure in light-grey panels and by a logo grid with hairline cells. About 4 boxes in the first 1800 px (m). There are large soft panels rather than many cards. Eye order:
  1. "Time is money. Save both." at 64 px.
  2. The lime "Get started for free" (the only saturated pixel block).
  3. The ticking counter or the bottom ticker.
- **Negative space:** about 40% of the first screen is empty, since the product panel takes the lower half. Section gaps are about 160–240 px against 16–24 px, roughly 8:1. The hero is flush left, while the mid sections ("Systems that never spoke", "Built on the intelligence…", "We've got the receipts") are centred, so the rhythm alternates between left-aligned and centred sections. The page is dense on purpose in the "Systems that never spoke" collage.
- **Scale and type:** one face, Lausanne at weight 400 (m). Fold sizes run 64 to 10 px, a ratio of 6.4 (m). The headline is 4.4% of viewport width and its text spans about 51% of the width. There is no type as image, apart from the "Stack" wordmark.
- **Colour:**
  - Lime is the one brand hue, plus black. A warm beige appears in the Stack tile.
  - The page is about 85% white or very light grey.
  - The footer is near-black, and the white page card rounds off over it at the end.
- **Story arc:**
  1. Hero: claim plus email field plus a live invoice-capture animation.
  2. "Join 85,000…": a logo grid with one photo-and-statistic cell ("$1M+ saved").
  3. "One platform for all of finance": a 5-cell bento.
  4. "See recommendations for your business": an interactive form on a grey gradient panel.
  5. **"Systems that never spoke"**: a chaotic collage of spreadsheets, receipts, Slack pings and a policy PDF.
  6. **"Now sing together"**: the same objects collapse into one tidy Ramp window. This is the turn and the climax.
  7. "Built on the intelligence of 85k+ finance teams".
  8. Stack, Intelligence and Policy Agents, each a video plus a quote.
  9. "Scale the team. Shrink the paperwork."
  10. "We've got the receipts": a testimonial wall (a pun).
  11. **The callback:** "Time is money. Save both." plus the same email field.
  12. Dark footer.

  This is the clearest beginning, turn and ending of the five.
- **Transitions:** continuous white. The chaos-to-order turn is a scroll-driven morph of the same objects (it captured blank in the static full-page shot, which shows it depends on scroll). The end is a rounded page lifting off a black footer.
- **Imagery:** in-house UI objects (invoices, cards, receipts), filmed customer videos in real offices, one portrait with a statistic. The treatment is consistent and warm-neutral.
- **The human mark:** "We've got the receipts." as the testimonial header for an expense-receipts company. Also the "Now sing together" payoff line.
- **What an AI would have done instead:**
  - Hero: "The all-in-one finance platform" over a dashboard screenshot.
  - Then a feature grid, a testimonial carousel and a CTA band.

  Ramp instead:
  - stages a before-and-after narrative;
  - uses live tickers as proof;
  - limits the accent to actions only;
  - ends on the opening sentence.

  Note that the hero counter is lifted almost exactly from Stripe's GDP counter. One studio's signature is becoming the category's grammar.

## 5. Attio — attio.com

- **One-line idea:** the site is drawn as the CRM's own table. A ruled frame with visible column lines and hairline cells holds the whole page, so reading it feels like browsing records.
- **Theme system:**
  1. **A ruled frame.** Vertical rules at about x=12 and x=1428 run the full 17600 px, horizontal hairlines split sections into cells, and the logo grid is literally a table. It is present in all 20 screens.
  2. **Small blue tag pills as section labels** ("Platform", "Self-building", "Connectivity", "Signals", "Build to scale", "Customer stories", "Changelog"): 7 times, echoing the product's tags.
  3. **The two-tone heading** (black and grey): about 10 times.
  4. **Product UI fragments in situ** (table, kanban, workflow graph, SQL answer, charts, record page): about 12.
  5. **Dark interludes with a single luminous curve.** The "Universal Context™" planet horizon, the signals wormhole, and the light-mode growth curve under "Run at any scale": 3 times.
- **Gestalt:** grouping is by shared-border cells (table logic) and a sticky left index. About 11 boxes in the first 1800 px (m). There is a clear figure (UI) on a faint grey-tinted ground. Eye order:
  1. "Welcome to agentic revenue." at 64 px, centred.
  2. The black "Start for free".
  3. The product window with its typing prompt "How do I win my deal w…".
- **Negative space:** about 50% of the first screen is empty, centred. Section gaps are about 120–200 px against 16–24 px, roughly 7:1. The hero is centred, the platform section is asymmetric (sticky index left, content right), and the closing is centred. The page is dense on purpose in the five-motion Platform section with its sticky index ("Build pipeline / Convert leads / Run sales motions / Forecast revenue / Retain and expand").
- **Scale and type:**
  - Faces: Inter for text, Inter Display 600 for headlines (m), Tiempos Text serif for the one big testimonial, JetBrains Mono for code.
  - That is 3 marketing faces.
  - Fold sizes run 64 to about 13 px for marketing text; the 8 px measured belongs to the UI mock, giving a ratio of about 5 (8 if the mock is included).
  - The headline is 4.4% of viewport width and its text spans about 56% of the width.
- **Colour:** neutral plus one blue (tags, UI accents). Chart colours appear inside the mocks only. About 75% of the page is light; the dark bands total about 25%. The accent appears about 15 times, always small.
- **Story arc:**
  1. Hero: light, centred, live typing in the product.
  2. Logo table.
  3. Platform: a long pinned walk through 5 motions. This is the dense middle.
  4. "Live from day one": a self-building record.
  5. **A cut to black, "The only CRM with Universal Context™"**, with a glowing horizon. This is the climax.
  6. Five dark principle columns.
  7. "Signals" with a wormhole.
  8. "Your whole stack, connected" with app icons.
  9. "SDK. API. MCP."
  10. A cut back to white for one large serif quote.
  11. "Run at any scale" with a growth curve.
  12. Customers: a table plus a billboard photo.
  13. Changelog.
  14. Dark close, "Agentic revenue runs on Attio." with the hero's two buttons.

  There is a clear beginning, a turn (the dark Universal Context band) and an ending that calls back to the hero line and buttons.
- **Transitions:**
  - Inside the light half, cells are continuous within the ruled frame.
  - There are hard cuts to black and back, each marked by a full-width hairline.
  - The Platform section has a pinned index.
- **Imagery:** product UI fragments, abstract line-art (horizon, wormhole, isometric SDK lines), one documentary photo (a Granola billboard in a city). The treatment is mostly consistent; the photo is the one break.
- **The human mark:** the changelog on the homepage with real dates ("November 30, 2026") as the penultimate section. Also, the single serif quote in Tiempos inside an all-Inter site.
- **What an AI would have done instead:** a centred headline over a screenshot, then alternating left-right feature rows, then an icon grid. Attio uses the same centred hero, but:
  - it turns the whole page into a ruled table;
  - it pins a 5-step index for the product tour;
  - it stages one dark "climax" band;
  - it labels sections with product-style tags.

---

## Cross-site findings

### What all five share, lens by lens
- **One idea expressed by structure, not decoration (5/5).** A ruled document (Stripe), an app window (Linear), paper with painted windows (Notion), an office with live counters (Ramp), a CRM table (Attio). In 4/5 the idea is carried by the *layout frame itself*: visible rules (Stripe, Attio), the inset panel (Linear), the dot-grid desk (Ramp). Only Notion carries it through imagery.
- **Real product UI is the main image (5/5).** It sits flat at 1:1, never tilted in 3D, never with reflections. Counted UI panels per page run from about 6 (Notion) to about 12 (Attio). Only Stripe and Ramp add commissioned photography, and in both it serves customer stories.
- **Modest headlines (5/5).** H1 sizes are 44, 48, 64, 64 and 80 px (m), which is 3.1–5.6% of a 1440 viewport. Fold type ratios are 3.4–6.7 for marketing text. The hero is calm, and scale is spent on the product image, not the words.
- **One typeface family does nearly everything (5/5).**
  - 1 face: Stripe, Linear, Ramp.
  - 2–3 faces: Notion, Attio.
  - Where a serif appears (Notion footer, Attio quote) it is used exactly once, as a human voice.
- **One accent, used only for action or reserved (5/5).** Indigo (Stripe), lime (Ramp), blue tags (Attio). Linear and Notion have *no* UI accent and take colour from imagery or customers. Neutral ground covers 75–90% of every page.
- **The two-tone heading (4/5):** a dark first clause with a grey continuation at the same size, about 6–10 times per page. This is now a category convention; treat it as a style, not a principle.
- **Ending calls back to the opening (4/5).**
  - Ramp repeats its hero sentence and email field.
  - Linear, Attio and Notion repeat the hero CTA pair under a short closing line.
  - Stripe ends on generic "Ready to get started?".
- **Generous gaps between sections against tight gaps within them (5/5):** ratios of about 5:1 (Stripe) to about 10:1 (Linear).
- **Proof as data rather than badges (4/5).** Live counters (Stripe, Ramp), metric rows (Stripe, Attio), real changelog dates (Attio). Testimonials are named people with titles, never star ratings.

### Where they differ and still work
- **Dark or light:** Linear is 90% dark; the others are 75–90% light. Attio uses dark only for its climax band. Dark is not the standard; a single deliberate dark band (Stripe's developer band, Attio's Universal Context) is more common.
- **Centred or left:**
  - Stripe and Linear are flush left throughout.
  - Notion is strictly centred.
  - Ramp and Attio alternate.

  Either works if it is held consistently or alternated on purpose.
- **Gradient:** Stripe uses one as its signature object. The other four use none in the UI. Gradient is not the principle; having one signature object is.
- **Page length:** 4.8k px (Notion) to 17.6k px (Attio). Short pages are not worse, but Notion's has no turn.
- **Story strength:** Ramp (before-and-after morph) and Attio (dark climax) have real arcs. Linear borrows its arc from its own workflow order. Stripe and Notion are well-made stacks. Celebrity on the lists does not track arc quality.

### Ten rules a design agent could follow (each testable on a render)
1. **Name the frame.** The page has one visible structural device that persists in at least 80% of scroll screens: rules, an inset panel, a grid field or a texture. *Test: the device is identifiable in at least 80% of 900 px scroll captures.*
2. **The product is the hero image.** The first screen contains real product UI at no more than 5° rotation and with no reflection or glow. It occupies 30% or more of the fold area, or starts within the fold and continues below it. *Test: there is a UI element in the fold, and it is untilted.*
3. **The headline stays at or under 5.5% of viewport width** (≤80 px at 1440) and spans no more than 70% of the width. The scale budget goes to the image. *Test: measure the computed font-size.*
4. **One marketing typeface.** At most one extra face, used at most twice on the page, as a deliberate voice (a quote or an aphorism). Code mono does not count. *Test: the computed font-family census has no more than 2 non-mono families covering more than 95% of characters.*
5. **One accent, reserved for action.** Saturated UI colour appears on CTAs and at most one signature object, and neutral ground covers at least 75% of page pixels. *Test: pixel histogram; every saturated-accent instance is a button, link or the one signature object.*
6. **Section gap at least 5× in-section gap.** *Test: measure the vertical whitespace between section blocks against the gap between heading and body inside sections.*
7. **One tempo change, placed past the midpoint.** Exactly one or two bands invert the ground (light→dark or the reverse), placed between 40% and 75% of page height. *Test: mean luminance per 900 px step shows one or two inversions in that range.*
8. **The ending quotes the opening.** The last content section reuses the hero's sentence, CTA pair or input field verbatim. *Test: string match between the hero and the final section.*
9. **Proof is concrete.** At least one live or specific number in the first two screens (a counter, a stat with units, or a dated item), and no generic "trusted by thousands" badge. *Test: a regex for digits with units or % in the first 1800 px.*
10. **At least one human-specific detail per page:** a quote, joke, date, customer-coloured card or cultural reference that could not be generated from the product category alone (a book of the week, "We've got the receipts", a McLuhan quote, model names in a dropdown). *Test: a reviewer can point to it and it would not survive a find-replace to another company.*

(A non-rule, to warn the agent off: do not copy the two-tone heading or the live-counter hero as signatures. 4/5 and 2/5 of these sites already use them, so they now read as category grammar, not identity.)

### Numbers

| Measure | Stripe | Linear | Notion | Ramp | Attio |
|---|---|---|---|---|---|
| Page height px (m) | 15000 | 8819 | 4820 | 13800 | 17627 |
| Marketing typefaces (m) | 1 (Söhne) | 1 (Inter) | 2 (+UI) | 1 (Lausanne) | 3 |
| H1 px / weight (m) | 48 / 300 | 44 / 590 | 80 / 500 | 64 / 400 | 64 / 600 |
| H1 as % viewport width | 3.3 | 3.1 | 5.6 | 4.4 | 4.4 |
| Headline text span (est.) | 70% | 38% | 51% | 51% | 56% |
| Fold type ratio max/min (m) | 3.4 | 3.7 | 6.7 | 6.4 | ~5 (8 incl. UI) |
| Boxes in first 1800 px (m) | 11 | 11 | 4 | 4 | 11 |
| Empty share of fold (est.) | 45% | 50% | 45% | 40% | 50% |
| Section:in-section gap (est.) | 5:1 | 10:1 | 8:1 | 8:1 | 7:1 |
| Hues doing work | 4 | 1 (+borrowed) | 0 UI (imagery only) | 1 | 1 (+chart) |
| Dominant ground share (est.) | 80% white | 90% black | 85% white | 85% white | 75% light |
| Accent occurrences (est.) | ~15 indigo | 0 | 0 | ~8 lime | ~15 blue (small) |
| Two-tone headings | 6+ | 6 | 0 | 6 | ~10 |
| Dark bands | 1 | whole page | 0 | footer only | 3 + close |
| Ending calls back to hero | no | yes (CTAs) | yes (CTAs) | yes (sentence + field) | yes (line + CTAs) |
| Clear turn/climax | partial | weak | none | strong | strong |
