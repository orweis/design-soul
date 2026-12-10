# Top sites, key `fwa`: The FWA, CSS Design Awards, Webby Awards

Analyst key: `fwa`. Captured 10 Dec 2026. All captures are in `research_notes/soul-v2/captures/fwa-*`.

## Sources and how the five were picked

| Source | List URL | Date read | What it gave |
|---|---|---|---|
| CSS Design Awards, Website of the Year 2025 | https://www.cssdesignawards.com/blog/2025-website-of-the-year-winners/430/ | posted 12 Feb 2026, read 10 Dec 2026 | Overall WOTY 2025: **Dropbox Brand** (Daybreak Studio, 9.03; also Best UX). Best UI: Exat Typeface. |
| CSS Design Awards, Website of the Month 2026 | https://www.cssdesignawards.com/blog/website-of-the-month-2026-november/440/ (and earlier months) | read 10 Dec 2026 | These posts list only the **nominees** (the month's daily winners). I could not find the monthly winners named anywhere on the site. |
| Webby Awards 2026, Features & Design | https://winners.webbyawards.com/winners/websites-and-mobile-sites/features-design/best-home-page (also `best-visual-design-aesthetic`, `best-visual-design-function`, `best-user-experience`) | winners announced 21 Apr 2026, read 10 Dec 2026 | Best Home Page Webby: **Shopify, The Renaissance Edition** (it also won the People's Voice award for Visual Design, Aesthetic). Best UX Webby: **Pentagram Archive** (AREA 17 and Pentagram). Nominee in Visual Design, Function: **Fondation Cartier** (AREA 17). Visual Design, Aesthetic Webby: Igloo Inc. Visual Design, Function Webby: FOLLOW.ART. |
| The FWA | https://thefwa.com/ (no separate list URL) | read 10 Dec 2026 | The redesigned FWA site shows a feed of daily "verified" winners with jury percentages. It has no FWA of the Month or FWA of the Year list I could reach: the "THE YEAR" filter reads **(0)**, and `thefwa.com/awards/fotm` returns 404. WebFetch cannot reach the domain, so I read it with Playwright. **HUMO** comes from this feed: FWA of the Day, 25 Nov 2026, 90% jury yes. Strictly, it is not a FWA of the Month winner. |

**The five, chosen to be different kinds of site:**

1. **HUMO**, https://drinkhumo.it/. A one-product launch site for an Italian savoury protein drink (FWA, Nov 2026). Consumer product, one long scroll.
2. **Shopify Editions Winter '26, "The Renaissance Edition"**, https://www.shopify.com/editions/winter2026. A SaaS release-notes site with 12 chapters and 60 screens (Webby 2026 Best Home Page).
3. **Fondation Cartier pour l'art contemporain**, https://www.fondationcartier.com/. The home page of a cultural institution (Webby 2026 nominee, Visual Design, Function).
4. **Dropbox Brand**, https://brand.dropbox.com/. A brand-guidelines hub, home page plus the Color page (CSSDA WOTY 2025 overall winner).
5. **Pentagram Archive**, https://www.pentagram.com/archive. A design firm's searchable archive: a single-screen tool, not a page (Webby 2026 Best UX).

**Replacements and overlap risk.**
- Exat Typeface (CSSDA Best UI) was my first type-foundry pick. `exat.hottype.co` returned "upstream request failed" and then failed to connect, so I replaced it with Dropbox Brand.
- I skipped Igloo Inc (Webby Aesthetic winner) because it was Awwwards Site of the Year 2024, so another analyst is likely to cover it.
- Dropbox Brand is the one pick that may also show up on Awwwards lists. I could not confirm that either way.

**Capture method.** The shared `capture.js` went missing from `skills/design-soul/scripts/` partway through the session; `look.js` replaced it. So:
- `-desktop-*` files come from `capture.js`, before it disappeared.
- `-fold`, `-full`, `-mobile`, `-squint`, `-strip` and `-readings.json` come from `look.js`.
- `-sNN.png` files come from my own step-scroll script: one viewport per step, mouse-wheel scrolling, 1.5 s settle.

Three sites only render properly that way:
- **HUMO and Shopify** are scroll-driven. Their full-page shots are half blank.
- **Pentagram** is a canvas app. I drove it: entered the archive, dragged the canvas and searched "red posters" (`s02` to `s05`).

The look.js "display : body" and "type sizes" readings understate HUMO and Shopify, because their biggest type is an SVG wordmark or sits over WebGL. Where the two disagree, I use my own DOM measurements below.

---

## 1. HUMO, drinkhumo.it

Captures: `fwa-humo-s01`…`s14` (s14 shows the loop back to the start), `fwa-humo-fold/full/mobile/strip`.

**One-line idea.** A savoury drink dressed in the sweet-drink costume (fat rounded letters, orange, stickers, a wobbly edge), and the copy keeps saying "not sweet". The look is the joke, and the words deliver the punchline ("Le pause hanno quasi sempre lo stesso sapore. Dolce. / HUMO no.").

**Theme system.** Recurrences counted over the 13 screens of one pass:
- **Fat rounded display type** (snPro, heavy and all caps; the wordmark is SVG). It is the type on every screen with text: 11 of 13 (the two bottle-only screens are the exceptions).
- **One orange**, about #FF6400, on cream about #FFFBF1. It carries the wordmark, every headline, the grid rules, the stickers, the 4.5-screen orange field and the FAQ pills. On screen in 13 of 13.
- **Thin orange ruled grid**, a 1 px frame of columns and rows like a packaging dieline. Present in screens 1–4 and 12–13 (6). It disappears in the loud middle and comes back at the end.
- **Wavy edge.** Every ground change is a scalloped wave, never a straight line: cream→orange, orange→cream (FAQ), cream→yellow, yellow→cream. 4 of 4 ground changes.
- **The bottle.** A 3D render that tumbles and rotates on scroll, in 8 of 13 screens. It also comes back as a pictogram: in the rating meters (4 rows of 5 mini-bottles: umami 5/5, dolcezza 2/5…), as stars on the 3 testimonial cards, and as a faint watermark pattern across the whole orange field.
- **Stickers.** A scalloped "HUMO" seal, a smiley, a flower and a bottle-shaped badge, scattered at angles. About 9 placements.

**Gestalt.**
- First two screens: 0 cards. The only enclosure is the ruled grid, which splits the fold into 4 cells (wordmark band, empty left cell, copy cell, bottom band). Groups are made by those cells and by the shared column edge at x≈770.
- Figure and ground are very clear: orange figure on cream ground.
- Eye path on the first screen:
  1. The wordmark, 1208 px wide, 84% of the viewport (measured).
  2. The bottle cap poking in from the top edge, cut by the frame.
  3. "LE PAUSE… DOLCE." at 29 px, in the right-hand cell.
  4. The yellow "Scopri di più" pill: the only yellow, low and small.

**Negative space.**
- The first screen is 68% empty (look.js).
- The largest empty region is the left grid cell below the wordmark, about 600×470 px, roughly 22% of the screen. It is left empty because the bottle falls into it on the first scroll: a reserved landing zone, not leftover space.
- Space between sections (one 900 px screen of pinned travel) against space within them (about 40–100 px): roughly 10:1, estimated. look.js longest:median pause is 6.5.
- Off-centre: copy hangs from the right half, the bottle sits left, centre of mass x = 0.43.
- Dense on purpose: the FAQ band, where tilted pills overlap and run off both edges like a pile of labels.

**Scale and type.**
- 1 text family (snPro), plus the custom wordmark.
- First-screen ratio: wordmark cap height about 265 px against the 12 px button label, about 22:1. Among DOM text only it is 29:14, about 2:1. The page leans entirely on the logotype.
- Headline: the wordmark is 84% of viewport width. Later DOM headlines reach 128 px ("NUTRIRSI MEGLIO…"), 8.9% of width.
- Type as image: yes. The wordmark, the curved "HUMO HA GUSTO." ring text, and the "SENZA ZUCCHERI" claims set on outlined pill paths.

**Colour.**
- 3 hues do work: orange, cream, and egg-yolk yellow (#FFC400-ish).
- Orange is dominant at roughly 50% of the page area (estimate: 4.5 of 13 screens fully orange, plus orange type and rules elsewhere). Cream is about 35%, yellow about 15%.
- The yellow accent appears 3 ways: the CTA pills (2), the testimonials ground (about 1.5 screens), and the stickers (about 4).

**Story arc.** One pass is 13 screens.
1. Hero: the wordmark, plus "sweet, nearly always. HUMO no." Cream, open, type.
2. The bottle arrives: "La nuova bevanda umami". Cream, open, product render.
3. Ingredients: tomato water, chicken stock, saffron, Timut pepper. Cream, medium density, label close-up.
4. Flavour profile with bottle rating meters and a "Comprala ora" button. Cream, densest cream screen. Ends on a wave.
5. **Tempo change, hard.** The ground floods orange: floating claim pills ("Senza zuccheri", "Ricco di proteine"…). Orange, open, type as object.
6. Manifesto: "Nutrirsi meglio non dovrebbe avere il sapore di un compromesso." Orange, 128 px type, the loudest type on the page.
7. **Climax:** "Dal brodo abbiamo preso l'eredità…" set on a curve, with a ring of 12+ bottles orbiting it. Orange, dense, image.
8. A bottle falls through an empty orange screen, with one sticker. The breath after the climax.
9. FAQ: tilted overlapping pills. Cream, dense.
10. Testimonials on yellow, with the curved ring text "HUMO HA GUSTO". Yellow, medium.
11. Footer: EU funding logos, quiet cream and grid rules. The quietest screen.
12. Then the page **loops**: scrolling past the footer brings back the hero, wordmark and bottle (s14 = s01 again). The ending does not just call back to the opening, it becomes the opening.

It has a beginning (claim), a turn (the orange flood), a climax (the orbit), a release (the falling bottle) and a return. It is not a stack of equal sections.

**Transitions.**
- Ground changes are wave edges (4).
- Inside the cream and orange runs the ground is continuous. The bottle is the shared element carried across screens 1–4 and 7–8.
- The orange section is pinned: the claims pass over a fixed field.

**Imagery.** A photoreal 3D bottle render (studio-made), flat vector stickers, and orange pictograms. Consistent: the bottle is always the same render, lit the same way, never photographed in a scene. There are no people and no food photography, which is a strong omission for a food product.

**The human mark.** The flavour meters count in **little bottles**, not stars or bars. "Dolcezza" scores 2 of 5, on a site whose whole argument is "not sweet".

**What an AI would have done instead.** A centred hero with a product photo on a gradient, "The savoury protein drink you didn't know you needed", three feature cards (No sugar / High protein / Collagen) with icons, testimonial cards in a row, an FAQ accordion and a footer. The real site differs in five ways:
- the claims are loose tilted pills on a flooded field, not cards;
- the FAQ is a pile of labels;
- one orange carries everything;
- the rating unit is the product itself;
- the page loops instead of ending.

---

## 2. Shopify Editions Winter '26, "The Renaissance Edition"

Captures: `fwa-shopify-s01`…`s30` (s25–s30 are jumps to 50/62/74/86/94/100% of the page), `fwa-shopify-fold/full/mobile/strip`.

**One-line idea.** Commerce software presented as Old Master painting: each of 12 product chapters opens with a Renaissance-style canvas in which sitters hold skateboards, laptops, phones and headphones. The "new world of commerce" is told as a rebirth.

**Theme system.**
- **The painted chapter opener.** A full-bleed Renaissance-pastiche scene with modern objects painted in. 12 chapters, 12 openers. The hero adds a WebGL effect that dissolves the painting into glittering particles.
- **Giant word plus swash-serif line.** Each chapter title is one word ("Sidekick", "Agentic", "Online", "Retail", "Marketing", "Operations", "Developer"…) in NeueMontreal at **194 px**, 13.5% of viewport width. Under it sits one sentence in HWCigars, a high-contrast serif whose first letter is a swash capital (the 𝒥 of "The AI-powered…").
  - Swash caps recur on every feature headline inside the chapters too: "𝒥nsights, proactively delivered", "𝒞omplexity, delegated", "𝒟esigns, refined", "𝒯edious tasks, simplified". That is 5 in the Sidekick chapter alone, an estimated 40+ across the page.
- **Torn-paper edge.** Painting hands to UI through a ripped-paper deckle (seen in s04, s16 and s20). By assumption it happens at each chapter's dark→light hand-off.
- **Persistent chapter index.** A left rail lists the 12 chapters with roman numerals I–XII. The current chapter is shown at full black and the rest are greyed (s16, s24). It is on screen in all 60 screens.
- **MVSE, a fictional skate brand.** The same demo merchant appears in the hero (skateboard, pink bag), the Sidekick store theme, the A/B test, the Marketing billboard, the Retail chapter's wall of decks and the Operations product grid. At least 8 appearances; it ties the paintings to the UI shots.

**Gestalt.**
- First screen: 1 box, a thin 1 px rectangle that frames the masthead text. It is a picture frame drawn over the painting.
- Second screen: 0 boxes. Groups come from position on the painting.
- Figure and ground are ambiguous on purpose in the hero: the painting is both ground and figure.
- Eye path on the first screen:
  1. The pink shopping bag and pink skateboard, the only saturated pink in an earthy painting.
  2. The two flying figures' pointing hands, which lead to the centre.
  3. The framed "The Ren//ssance Edition" title.
  4. The chapter list.
- Later chapters: the giant word first, the swash line second, the UI third.

**Negative space.**
- First screen measured 40% empty. The painting fills everything; the quiet is in its sky.
- On the light UI screens, open space is large: s05 ("Insights, proactively delivered") is about 60% empty grey (estimate).
- The largest empty region on the first screen is the cloud field behind the title frame.
- Between chapters there is a full painted screen of about 900 px. Within a chapter, features are spaced 100–200 px apart. Estimated ratio 5:1; look.js longest:median pause is 6.4.
- Off-centre: the left 15% is permanently given to the index, and the UI screens set text left-low with the image upper-right.
- Dense on purpose: the "everything else" lists that close each chapter, two columns of 10–16 feature name / description pairs at 11–14 px (s21, s30). They are a deliberate shift from showcase to reference.

**Scale and type.**
- 3 families: NeueMontreal (grotesk), HWCigars (swash serif) and Inter (navigation chrome).
- First-screen ratio is small in DOM terms (32 px title against 10 px legal text, 3.2:1) because the painting is the headline.
- Chapter openers: 194 px against 18 px index, 10.8:1. The headline is 13.5% of viewport width.
- Type as image: the "Ren//ssance" title is an SVG with a slashed ligature, and the swash capitals act as ornaments.

**Colour.**
- Hues doing work: the painting palette (umber, sky blue, verdigris), parchment grey (#DAD8CC-ish) for the UI chapters, black and white for type, and one pink accent (#FF2E9A-ish).
- Estimated dominant share: painted dark grounds about 45% of the page, parchment grey about 45%, white UI cards about 10%.
- Pink appears sparingly: the hero bag and wheels, the Retail chapter's skate wheels, and a few UI highlights. About 6 sightings in 60 screens.

**Story arc.** 12 chapters, each built the same way:
1. Painting with the giant word (dark, image, open).
2. Torn edge.
3. 3–8 feature vignettes on parchment (light, UI, medium).
4. A dense two-column list (light, type, dense).

The chapters in order are Sidekick, Agentic, Online, Retail, Marketing, Checkout, Operations, Shop app, B2B, Finance, Shipping and Developer. Tempo changes:
- **Twice per chapter** (dark→light at the torn edge; open→dense at the list), so about 24 changes. look.js counted only 3 ground changes because the strip sampler saw mostly canvas.
- The **climax** is the Retail chapter (s22–s24): a 3D POS hub rendered into a Renaissance loggia, with a wall of skate decks between the columns. It is the one place where the painting and the product share a single space instead of handing off.
- The **ending** is Developer: the painting turns into a da Vinci-style sepia study of a woman in headphones, which is the hero's idea in its plainest form. It then runs into a long reference list of APIs and stops at the footer. There is no return to the hero.

So the page has a strong opening and a strong rhythm, but it is closer to "12 equal chapters" than to an arc. It is a periodical. Honest verdict: the repetition is a feature for a release-notes document, and the page tires before the end.

**Transitions.** Torn paper from painting to parchment (a shared physical metaphor), and a hard cut from a list to the next painting. The left index is the continuous element that never changes.

**Imagery.** Commissioned painted or composited Renaissance pastiche with modern props. The consistency suggests it is at least partly generated or heavily retouched, which I cannot confirm. It is mixed with real product UI screenshots on soft-focus painted backgrounds, plus one 3D hardware render. The treatment is very consistent: every UI shot sits on a painted or textured backdrop, never on flat grey.

**The human mark.** The slashed "Ren//ssance" in the title: the "ai" of Renaissance replaced by a double slash, so the edition's AI theme is hidden inside its own name. A second mark: the MVSE skate brand is the subject of every painting and every demo.

**What an AI would have done instead.** A dark hero reading "Winter '26 Edition: 150+ updates", a gradient blob, a grid of 12 category cards with icons, and alternating left/right "feature + screenshot" rows on white. The real one differs in four ways:
- one art-historical idea is held for 60 screens;
- each chapter is a painting with a single word, not a card;
- the swash capital is the repeated motif;
- it is willing to end on a plain reference table.

---

## 3. Fondation Cartier, fondationcartier.com

Captures: `fwa-cartier-s01`…`s08` (cookie banner refused), `fwa-cartier-fold/full/mobile/strip` (with banner), `fwa-cartier-desktop-*`.

**One-line idea.** An exhibition catalogue's white page: black grotesk, generous margins and full-width installation photographs. The current exhibition lends the page its single colour. Here that is the green of Ibrahim Mahama's "Le Temps des récoltes".

**Theme system.**
- **Long sentence as headline.** The welcome line (48 px), the exhibition title (80 px) and the mission statement with inline underlined links (48 px) are all whole sentences, never slogans. 3 recurrences.
- **Hairline rules.** A 1 px rule above each section start: under the header, above the mission statement, above publications, above the footer. 4 recurrences.
- **Small grey chip tags** ("Découvrir", "Vidéo", "Paris", "Rencontre", "Catalogue d'exposition"). About 16 chips, at a consistent 11–12 px in grey pills.
- **Exhibition colour block.** The green field appears once and lasts about 1.3 screens (15% of the page). It is the only saturated area, and its title is the largest type on the page.
- **The Cartier script logotype.** The italic "Cartier" sits between grotesk words in the header, and again as a 94%-width wordmark in the footer. 2 recurrences, as bookends.

**Gestalt.**
- First two screens: 1 enclosure (the green block), 2 outlined buttons and 3 chips. Everything else is grouped by alignment to a single 40 px left margin and by proximity of caption to image.
- Clear figure and ground: photographs and green against white.
- Eye path on the first screen:
  1. The welcome sentence, 48 px black, spanning the full width.
  2. The installation photograph below it (rows of wooden school benches in a dark amphitheatre).
  3. The navigation at top right.

**Negative space.**
- First screen 62% empty (look.js), counting the photo's dark half as not empty. My own estimate of pure white is about 35%.
- The largest empty band is the 110 px above the welcome sentence. It acts as the catalogue's top margin.
- Section gaps are about 120–160 px against 12–24 px within. Estimate 7:1; look.js longest:median pause is 8.6.
- Mostly left-aligned and symmetric in its margins. The green block is inset to a centred 670 px column, which is the one deliberate shift.
- Dense on purpose: the programme grid (2 columns of event cards with date lines) and the 4-up publications row.

**Scale and type.**
- 1 text family ("Fondation", a custom grotesk) plus the Cartier script logotype.
- First-screen ratio: 48 px headline against 12 px caption, 4:1. Page-wide: 80 px against 12 px, 6.7:1.
- The headline is a sentence that spans 94% of the width; its type size is 3.3% of viewport width.
- Type as image: the footer wordmark, 1360 px wide.

**Colour.**
- 2 hues do work: black and white, plus the exhibition green (#69A533-ish). Book covers and photographs add incidental colour.
- White dominates at about 75% of the page (estimate). The green appears once, as about 15% of the page.

**Story arc.** 8 screens:
1. Welcome sentence and installation photo (white, open, image).
2. Visit link.
3. **Tempo change:** the green exhibition block with the 80 px title and an inset photo (colour, open, image). This is the climax.
4. Programme grid (white, dense, image cards).
5. Mission sentence with underlined links (white, open, type).
6. La Manufacture video (image).
7. Two video tiles.
8. Publications row (dense).
9. Footer with the giant wordmark.

The ending calls back to the opening by bringing the header logotype back at 94% width. There is a beginning and a climax but no real turn after it: from screen 4 onward it is a stack of fairly equal sections.

**Transitions.** Continuous white ground with a hairline rule at each section. There is one hard cut to green and one back.

**Imagery.** Documentary photographs of exhibitions and people (event portraits, children in workshops, the Manufacture workshop wall), book covers and video stills. All are real photography, full-bleed or 2-up, uncropped and unfiltered. The treatment is consistent.

**The human mark.** The site's colour is not Cartier's, it is the artist's. The green is taken from the current show's key image, so the home page will be a different colour next season. The mission paragraph doing the job of a navigation menu, with its links underlined inside the sentence, is a second mark.

**What an AI would have done instead.** A full-screen slider of exhibition photos with "Discover our exhibitions" over a dark overlay, a three-card "Visit / Programme / Shop" row, and a newsletter band in Cartier red. The real one differs in four ways:
- sentences instead of slogans;
- one borrowed colour;
- no overlays on photographs;
- a typographic wordmark ending.

Honest verdict: this is a good, quiet institutional site, not an exceptional one. It is a nominee, not a winner, and from screen 4 down it could be many museums' sites.

---

## 4. Dropbox Brand, brand.dropbox.com

Captures: `fwa-dropbox-s01`…`s07` (home, small scroll steps), `fwa-dropbox-color-s01`…`s08` (Color page), `fwa-dropbox-404.png`, `fwa-dropbox-fold/full/mobile/strip`.

**One-line idea.** The grid is the brand. A faint blue construction grid is always visible, and flat blocks of colour slide into its cells until they lock into a mosaic. Each tile is one chapter of the guidelines, and the assembled mosaic is the navigation.

**Theme system.**
- **The visible hairline grid** (pale blue, 1 px). Present in 3 of 3 home screens, in all light sections of the Color page, and on the 404.
- **Flat colour blocks, each with ink of its own hue.** Examples:
  - Typography: red-orange tile with maroon "Aa".
  - Voice & Tone: yellow with brown quote marks.
  - Imagery: plum with pink picture.
  - Logo: cyan with teal glyph.
  - Iconography: lime with green padlock.
  - Framework: navy with pale nodes.
  - Motion: lavender with purple bezier.
  - Color: orange.

  8 of 8 tiles follow the "tile plus a darker or lighter tone of the same hue" rule.
- **Sharp Grotesk.** A wide, tight display grotesk at 29–36 px on home, used for every tile label and headline.
- **Blocks that move into cells.** The scroll-driven assembly on home (s02–s07); on the Color page, outline type fills with colour as you scroll and the ground colour changes per phrase (green → brown → plum); on the 404 page the same tiles have fallen into a tumbled pile.
- **Inline colour chips in text.** On the Color page, small coloured squares sit between words like punctuation ("A diverse ■ and unexpected color palette ■ is a key visual expression ■ of our brand"). 4 chips in one sentence.

**Gestalt.**
- First screen: 0 boxes, just the grid and a 4-line blue sentence in the upper-left cell.
- Second and third screens: 11 coloured rectangles (look.js count). Each tile is a box, but the boxes are made by colour fill, never by a border or shadow.
- Groups come from adjacency in the grid: the tiles abut with about 6 px gutters, so the mosaic reads as one object.
- The figure is very clear: colour on white.
- Eye path:
  1. The blue sentence (the only ink on screen 1).
  2. The down chevron at the bottom of its column.
  3. After the scroll: the big blue block, then whichever tile is most saturated (red-orange Typography).

**Negative space.**
- Home first screen: 85% empty (look.js), with a largest quiet rectangle of 0.38 of the screen.
- That emptiness is the grid waiting for the tiles: the empty cells are the slots the colour will fill.
- Inside the final mosaic there is almost no space (6 px gutters). The page goes from 85% empty to about 5% empty in 3 screens.
- Asymmetric: the sentence sits in the second column, with centre of mass x = 0.33.
- Dense on purpose: the finished mosaic.

**Scale and type.**
- 2 families: Sharp Grotesk (display) and Atlas Grotesk (UI and legal).
- Home first screen: 36 px against 14 px, 2.6:1. look.js reports 1:1 because only one text size is visible.
- Color page: the "Color" title is about 90 px against 11 px legal text, about 8:1. The headline is only 2.5% of viewport width on home: the sentence is small and the colour does the shouting.
- Type as image: the outlined-then-filled phrases on the Color page, and the "Aa" tile.

**Colour.**
- Home: 9 hues do work (navy, yellow, cyan, red-orange, orange, lime, plum, lavender, Dropbox blue #0061FE), plus white and the pale grid blue.
- No single hue dominates. White is about 55% of the home page.
- Dropbox blue is the accent: the first sentence, the largest block, the small logo tile and the 404 button. 4 appearances.
- Color page: dark grounds take about 60%, and the ground colour changes 3 times with the text.

**Story arc.** Home is 3 screens:
1. Beginning: one sentence on an empty grid.
2. Turn: blue, orange and cyan blocks slide into cells, with a second sentence in the blue block.
3. Ending: the complete mosaic of 9 tiles, which is the table of contents.

The ending answers the opening by filling the grid it showed. The Color page has its own arc: dark title screen with chips → filling type (3 ground colours) → white "three colour categories" swatch bars → photos matched to colours → dark ending with a colour wheel and UI examples. The 404 page is the mosaic collapsed, which is the arc reversed.

**Transitions.** A continuous white ground and grid; the blocks themselves are the shared elements that move. On the Color page, the ground changes colour in place, pinned, with the text.

**Imagery.** Flat colour fields with simple vector glyphs (quotes, "Aa", bezier, padlock, picture) on home. Documentary portrait photography appears only on the Color page, framed by tiles of matched colour. Consistent.

**The human mark.**
- **The 404 page:** the same tiles lie in a tumbled heap under "We can't find the page you're looking for."
- The Typography tile's "Aa" is set in the tile's own darker hue, not black. Someone chose that for each of the 8 tiles.

**What an AI would have done instead.** A hero reading "Dropbox Brand Guidelines" over a blue gradient, a 4×2 grid of identical white cards with icons and titles ("Logo", "Color"…), and a "Download assets" button. The real one differs in four ways:
- the cards are the colours themselves, in unequal sizes;
- the grid is left visible;
- the menu is built in front of you;
- the 404 page reuses the parts.

---

## 5. Pentagram Archive, pentagram.com/archive

Captures: `fwa-pentagram-fold/full` (intro over a blurred field), `fwa-pentagram-s01` (archive canvas), `s02` and `s03` (dragged), `s04` and `s05` (search "red posters"), `fwa-pentagram-mobile`, `fwa-pentagram-desktop-*`.

**One-line idea.** 50 years of work laid out as a black, endless light-table, with a single question box: the interface turns into darkness so that the only colour on screen is Pentagram's work.

**Theme system.**
- **Pure black ground.** 100% of every screen.
- **Equal thumbnails on a loose lattice.** About 157 px wide images with about 80 px gutters, in a staggered lattice; about 35 visible per screen. Search results switch to a tidy 4-column grid of larger images (s04).
- **One floating pill**, "Show me …". Its placeholder types example queries by itself ("billboards in New York", "vinyl record covers", "wine bottle labels"). It is the only control and sits centred on every screen.
- **Blur as a state.** The intro card floats over the same field, blurred (fold). Out-of-focus is used for "not yet".
- **One small type size.** 16 px white or grey, in 4 places only: "Archive", "About", "pentagram.com" and the pill.

**Gestalt.**
- Boxes: 1 card (the intro, with 24 px radius) on screen 1, 1 pill on screen 2. About 35 thumbnails per screen, but they are images, not bordered boxes.
- Groups come from similarity (equal size) and the lattice. Search regroups by meaning, not position.
- Figure and ground are absolute: work against black.
- Eye path:
  1. The intro card or pill (centre, the only grey).
  2. The brightest thumbnail (white or orange work pops on black).
  3. The words in the pill as they type.

**Negative space.**
- 86% of the screen is "empty" black (look.js), but black here is the vitrine, not emptiness.
- The largest empty region is the black between lattice rows, about 80 px. It separates works the way a mount does.
- There are no sections. Within the lattice, the gutter is about 50% of the tile width.
- Symmetric. The pill is dead centre, and the lattice is deliberately staggered off-axis.

**Scale and type.** 1 face at one size, 16 px. Ratio 1:1. There is no headline at all: scale is carried entirely by the images. No type is used as image.

**Colour.** 0 interface hues: black, white and 2 greys. The colour comes only from the work. The accent is "whatever the thumbnails are". After a search for "red posters" the whole screen turns red-and-black (s04), so the user sets the colour.

**Story arc.** None in the page sense; it is a tool. The user makes the arc: intro (blurred field, one card) → field in focus → query → regrouped results → project. The beginning (an invitation, "What will you discover?") and the turn (the first search) are designed. The ending is up to you.

**Transitions.** Blur-to-focus on entering. Drag pans a continuous field. Search re-flows the same black ground into a grid with no page change.

**Imagery.** Pentagram's own project photography and scans across 1972–2026: posters in situ, book spreads, logos on white, product shots. The source treatment is mixed, held together only by equal size and black mounting. That is the point.

**The human mark.** The placeholder types queries a curator would ask ("wine bottle labels", "vinyl record covers"), which teaches what the AI search can do without a single help line.

**What an AI would have done instead.** A filterable portfolio grid on white with dropdowns (Discipline / Year / Partner), pagination and project cards with titles under them. The real one differs in four ways:
- one free-text question instead of filters;
- black instead of white;
- no captions on the field;
- the whole archive visible at once as a texture.

---

## Cross-site findings

### What all five share, lens by lens

1. **One idea, held all the way through.** 5 of 5 can be named in one sentence, and the idea appears on every screen:
   - HUMO: the sweet-drink costume, 13/13 screens.
   - Shopify: the painting, 12/12 chapters.
   - Cartier: the white catalogue page, 8/8 screens.
   - Dropbox: the grid, 3/3 screens plus the subpages and the 404.
   - Pentagram: the black light-table, 100%.

   None mixes a second visual idea in partway down.
2. **One typeface carries the voice.** Family counts per site are 1, 3, 1, 2 and 1. Where there is a second or third face, it is either a logotype (Cartier) or plain chrome (Inter on Shopify, Atlas on Dropbox). Shopify is the only site whose expressive type is a pairing (grotesk plus swash serif), and it uses each half for one job only.
3. **One loud colour, or none.**
   - HUMO, Cartier and Pentagram each have 0–1 interface accents (Pentagram's colour comes from its content).
   - Shopify's pink appears about 6 times in 60 screens.
   - Dropbox is the exception at 9 hues, but each tile is one flat hue plus its own darker tone, so every object is still a single colour.
4. **Boxes are rare and never decorative.** Bordered or shadowed cards in the first two screens: HUMO 0, Shopify 1 (a hairline frame used as a picture frame), Cartier 1 (the colour field), Dropbox 0 bordered (11 colour fills), Pentagram 1. None of the five has the standard "three feature cards with icons" row.
5. **The first screen has an empty region with a job.** Empty share is 0.40–0.86, and in every case the largest empty area is doing something:
   - HUMO: the landing zone the bottle falls into;
   - Shopify: the sky in the painting;
   - Cartier: a catalogue's top margin;
   - Dropbox: the grid cells the tiles will fill;
   - Pentagram: the black mount around each work.
6. **Gaps between sections are far bigger than gaps inside them.** Estimated between:within ratios run 5:1 to 10:1. look.js longest:median pause is 6.4–8.6 on the three scrolling sites that measured cleanly.
7. **Transitions reuse the idea.** HUMO's edges are waves and Shopify's are torn paper; Dropbox's blocks move into cells, Cartier's are hairline rules, and Pentagram's are blur→focus. 5 of 5 sites make their transition out of the site's own material. Not one uses a plain fade between equal white sections.
8. **A detail that shows someone decided.** All five have one, and four of the five sit inside the brand's own idea: bottles as rating units, "Ren//ssance", the artist's colour, the tumbled-tile 404 page, and the self-typing curator queries.
9. **The ending is designed or deliberately absent.**
   - HUMO loops.
   - Dropbox completes its mosaic.
   - Cartier closes on a 94%-width wordmark.
   - Shopify ends on a reference table, which is honest but flat.
   - Pentagram has no ending, because it is a tool.

   3 of 5 call back to the opening.

### Where they differ and still work (style, not principle)

- **Density.** Pentagram puts about 35 images on screen; Dropbox's first screen is 85% empty white. Both work.
- **Length.** From 1 screen (Pentagram) to 60 (Shopify). Length follows the content: one product, 150 updates, 2,000 projects.
- **Scale contrast.** From 1:1 (Pentagram, one 16 px size) to about 22:1 (HUMO wordmark to button). Large contrast is not a requirement; commitment to one stance is.
- **Light or dark.** HUMO and Cartier are light, Pentagram is black, Shopify alternates dark and light every chapter, and Dropbox is light with dark subpages.
- **Imagery source.** 3D render (HUMO), painted or composited art (Shopify), documentary photos (Cartier), flat vector (Dropbox), the client's own archive (Pentagram).
- **Motion.** From heavy (HUMO's pinned scroll and tumbling bottle; Shopify's WebGL hero) to almost none (Cartier).
- **Symmetry.** Pentagram centres its only control; the other four are off-centre (centre of mass 0.33–0.50, with copy hanging left or right).

### Ten rules a design agent can test on a render

1. **Name the idea in one sentence before laying out, then check every screen.** On the full-page strip, each screen must show at least one of the theme elements. Fail if any screen could be swapped into a different site.
2. **Pick three to five theme elements and repeat each at least three times down the page.** Count the recurrences on the strip. An element that appears once is decoration, not a theme.
3. **One text family, two at most, where the second has one named job** (a logotype, chrome or a single accent role). Test: count distinct `font-family` values on visible text; fail if there are more than 3, or if two families do the same job.
4. **One accent colour, under about 10% of the page area, placed where you want the eye.** Test: measure the hue area on the full render; the accent must also mark the first-screen CTA or focal point.
5. **No more than one bordered or shadowed box in the first two screens.** Group with space and alignment instead. Test: count the elements with a border, a shadow, or a background that differs from their parent, in the top 1800 px. Colour fields that *are* the content (Dropbox tiles) do not count.
6. **Leave one empty region on the first screen of at least 15% of the screen, and give it a job:** a landing zone, a margin or a mount. Test: find the largest quiet rectangle (look.js ≥ 0.15) and write down what it is for. Fail if the answer is "nothing".
7. **Make section gaps at least four times the gaps inside a section.** Test: measure vertical whitespace between section blocks against whitespace between items inside them; the ratio must be ≥ 4.
8. **Build transitions from the site's own material,** not plain fades or straight edges between equal white bands. Test: at each ground change, the edge or carried element must be one of the theme elements.
9. **Give the page a turn and an ending.** One tempo change (ground, density or scale) between 30% and 60% down, and a last screen that echoes the first (the same mark, wordmark or shape). Test: the strip's value or density must change at least once in the middle third, and the last frame must share an element with the first.
10. **Put one decision in the content that only this brand could make.** A rating unit drawn from the product, a 404 page that reuses the brand's parts, a sample query in the brand's voice. Test: point to it. If the same element would make sense on a competitor's site, it is not the mark.

### Numbers

Measured with look.js or the DOM unless marked "est." (estimated from the image).

| | HUMO | Shopify Renaissance | Fondation Cartier | Dropbox Brand (home) | Pentagram Archive |
|---|---|---|---|---|---|
| Award | FWA of the Day 25 Nov 2026 | Webby 2026 Best Home Page | Webby 2026 nominee, Visual Design, Function | CSSDA WOTY 2025 | Webby 2026 Best UX |
| Kind | consumer product launch | SaaS release notes | museum home | brand guidelines hub | archive / search tool |
| Page length (screens) | 12.7 (loops) | 60.1 | 7.7 | 3 | 1 (canvas) |
| Text families | 1 (+ SVG wordmark) | 3 | 1 (+ script logo) | 2 | 1 |
| First-screen empty share | 0.68 | 0.40 | 0.62 (about 0.35 pure white, est.) | 0.85 | 0.86 (black) |
| Largest quiet rectangle | 0.14 (left cell about 0.22, est.) | 0.02 | 0.19 | 0.38 | 0.19 |
| Largest : smallest type on first screen | about 22:1 (wordmark : button); 2:1 DOM | 3.2:1 (DOM; painting is the headline) | 4:1 | 2.6:1 | 1:1 |
| Headline width or size as share of viewport | wordmark 84% wide | chapter word 194 px = 13.5% | 48 px = 3.3% (spans 94%) | 36 px = 2.5% | none |
| Largest type on page | 128 px (+ SVG wordmark) | 194 px | 80 px | 36 px (about 90 px on Color page) | 16 px |
| Hues doing work | 3 | 4 (painting earths, parchment, B/W, pink) | 2 (B/W + exhibition green) | 9 flat + blue accent | 0 (content only) |
| Dominant colour share (est.) | orange about 50% | dark painting about 45% / parchment about 45% | white about 75% | white about 55% | black about 100% |
| Accent appearances | yellow, about 7 | pink, about 6 in 60 screens | green, 1 block (15%) | blue, 4 | n/a |
| Bordered boxes, first two screens | 0 | 1 | 1 | 0 bordered (11 colour fills) | 1 |
| Between : within section gap (est.) | about 10:1 | about 5:1 | about 7:1 | n/a (3 screens) | n/a |
| look.js longest : median pause | 6.5 | 6.4 | 8.6 | 4.2 | 1 |
| Ground changes | 4 wave edges (look.js 7) | about 24 (2 per chapter; look.js 3, canvas) | 2 | 0 on home (3 on Color page) | 0 |
| Centre of mass x (first screen) | 0.43 | 0.50 | 0.49 | 0.33 | 0.53 |
| Ending calls back to opening | yes, loops to hero | no, ends on a reference list | yes, wordmark | yes, grid completed | n/a (tool) |
