# Top sites: editorial, cultural, institutional, studio (key: `editorial`)

Captured 2026-12-10. Captures are in `research_notes/soul-v2/captures/editorial-*`.

## Source and selection

**Lists I could reach.** Siteinspire returned 403. Typewolf and Awwwards did not resolve from this session. Fonts In Use, Brand New and Hoverstat.es all answered. Hoverstat.es (https://hoverstat.es, homepage feed, entries dated 22 Nov 2025 to 21 Jul 2026, read 2026-12-10) was the only curated gallery with dated entries that I could check myself, so four of the five picks come from it or from credits on it.

| # | Kind | Site | Where it is listed |
|---|---|---|---|
| 1 | Cultural institution | Ballet national de Marseille, ballet-de-marseille.com | Hoverstat.es, 18 Dec 2025 |
| 2 | Magazine | Schema Magazine, schemamagazine.com | Hoverstat.es, 24 Nov 2025 |
| 3 | Archive | Elisa Breyer Archive, elisabreyerarchive.com | Hoverstat.es, 16 Dec 2025 |
| 4 | Design studio | Other Means, othermeans.us (NYC) | Credited as the studio behind Hoverstat.es's 21 Jul 2026 entry (Soft Labor). It is also a studio the field regularly holds up. The studio's own site is not itself a Hoverstat entry. |
| 5 | Type foundry | ARS Type, arstype.com (Amsterdam) | Awwwards Honorable Mention, 5 Jun 2026. This comes from a search-result snippet only; Awwwards would not load here, so I could not confirm it. |

**How I captured them.** The standard `capture.js` ran on all five. Other Means, Schema and ARS fill a fixed 900px viewport and are driven by the wheel or by sideways scrolling, so the "full" screenshot of each equals its fold. For those I wrote step scripts (`-sNN`, `-h-NN`, `-issues-NN`, `-issue03-NN`). For the Breyer archive I also captured its sort modes and a work page (`-size`, `-size2`, `-detail`). For Ballet I also captured the news, a work page and the agenda (`-news-`, `-work-`, `-agenda-`). I took font sizes from computed styles in the first viewport at 1440×900. Every percentage of empty space is an **estimate** made by eye from the screenshots.

---

## 1. Ballet national de Marseille (cultural institution)

Site and digital art direction: Tristan Bagot & Bottex Elsensohn. Display face: "BNM Lunch" by Alice Gavin.

- **One-line idea:** the menu is the masthead. Five navigation words, set at headline size, stay pinned on the left as the identity. The right column is a stack of dashed boxes, and each one opens with one giant word over small monospaced text.
- **Theme system:**
  1. Giant, tightly spaced grotesk words used as headings. The homepage has 5 nav words and 9 box headings, so 14 uses. The same size returns on the news-article title and the work title "Cultes".
  2. Monospaced text at 11px for every word of running text. It runs through every box (9 of 9) and the agenda table.
  3. A 1px dashed outline as the only way of making groups. The homepage has 9 large boxes plus 7 team sub-boxes, so 16. The news page's tour-date strip and its tags use the same outline. The agenda swaps it for a solid outline and shows the active row in solid black.
  4. A hand-drawn, wobbly "BNM" scribble as the logo: the only non-geometric mark, on every page.
  5. Outlined round or pill controls ("EN" circle, "FILM" and "(LA)HORDE" tags, date chips).
- **Gestalt:** the left column is held together by alignment and space, the right column by enclosure. Boxes in the first two screens: 3 dashed boxes plus 1 circle. Figure and ground are clear: black type on a white ground. The eye goes first to "News" (top left, 178px, highest), then to "(LA)HORDE" (the same size, enclosed, on the right), then to the grey block of mono text, which reads as texture rather than words.
- **Negative space:** about 35% of the first screen is empty (estimate). The largest empty area is the ~220px vertical channel between the nav's right edge (about x=510) and the boxes (x=730). Combined with the empty block under "Search", it keeps the two columns apart so the pinned nav reads as an object. The gap between boxes is about 18px and the padding inside them about 12px, a ratio of about 1.5:1. The tightness is deliberate: the boxes read as one continuous list, not as sections. The columns split 50/50, but the content inside them is off-centre: the nav fills about 35% of the width, and the boxes take the right half. The page is dense on purpose in the mono paragraphs and in the "Équipe" directory, where 7 sub-boxes of names and roles sit in 2 columns.
- **Scale and type:** 2 typefaces (a display grotesk and a mono). The first screen has exactly 2 sizes, 178px and 11px, a **16:1** ratio. The font size is 12.4% of viewport width. The widest heading word, "(LA)HORDE", spans about 655px, or 45% of the width. Type is used as image: the closing street address "20 bd de Gabès, 13008 Marseille" is set over four lines at headline size.
- **Colour:** 1 hue (black on white), with black covering about 20% of the page. There is no accent. On the homepage, the only colour is the logos of the public funders in the footer. Photography brings colour only on the work pages.
- **Story arc (home):**
  1. (LA)HORDE: open, about who leads the company.
  2. History: dense mono.
  3. Associate artist: dense.
  4. Accueil Studio: dense, a call for applications.
  5. Équipe: densest, a 7-box directory.
  6. Jobs / Audition: open, giant type only.
  7. Newsletter: open, giant type.
  8. **The address at giant size: the climax**, four lines of headline type.
  9. Credits and funders: small.

  The tempo changes at Équipe, which is the densest point, and turns back to pure type at Jobs. The ending answers the opening: the address is set at the same size as the nav, so the page closes on the giant word it opened with. Mostly, though, it is a stack of equal boxes.
- **Transitions:** one continuous white ground. Each section has the same shape (a dashed box), so the hand-off between sections is a repeated element, not a cut. The nav stays pinned throughout.
- **Imagery:** none on the homepage. Work pages use film stills and photos of performances with 16px rounded corners and a "1/8 +" counter, treated the same way across them.
- **Human mark:** the scribbled logo sitting on top of a strict Swiss system. A second one: the inclusive French "danseur·euse·s" set in mono with its middle dots kept.
- **What an AI would have done:** a full-bleed photo of dancers with "Découvrez la saison 2026" and a red button, a three-card grid of upcoming shows, a coloured newsletter band, and a dark footer. The real site refuses all of it. There is no hero image, the navigation does the work of the headline, it uses 2 sizes and no colour, and the street address becomes the climax.

## 2. Schema Magazine (independent fashion magazine, print issues sold through Shopify)

- **One-line idea:** the site is the printed object. The homepage is one open spread, a diptych split at the centre like a gutter. The issue page shrinks the whole issue to a thin vertical strip of spreads, and the chapter titles run across it.
- **Theme system:**
  1. The spread or gutter: the homepage photo is two images meeting at x≈728, the issue page shows a 480px open spread, and the issue strip is two columns of pages. 3 uses.
  2. A huge pale wordmark, "Schema", about 90% of viewport width: translucent over the homepage photo, light grey (about #eee) under the issues list. 2 uses.
  3. Uppercase grotesk at 12–14px in grey, with the active item in black: nav, issue tabs, chapter row. Every screen.
  4. Small centred objects floating in white: 3 covers about 210px wide on the issues page, the spread and the strip on the issue page.
- **Gestalt:** groups are made by space and by centring alone. Borders and boxes in the first two screens: 0 (the sale ticker is a grey band). On the homepage the figure is the photo and the wordmark lies over it as a second, ghosted figure. On the issues page the covers are the figure on an empty ground. Eye order on the homepage: the model's face (upper right, highest contrast), the black legs and shoes, then the ghost wordmark. Pink ticker text pulls the eye first, and it should not.
- **Negative space:** the homepage is about 5% empty, because the photo is full-bleed. The issues page is about 75% empty (estimate). Its largest empty area is everything around 3 small covers, which presents them like objects on a table. On the issue page, the strip is 106px wide in a 1440px viewport, so about 85% of every screen is white. The pages are symmetric and centred, and there is no density anywhere: the restraint is the point.
- **Scale and type:** 1 typeface (Neue Haas Grotesk Display) plus the wordmark. Text sizes are 8, 12 and 14px. The wordmark's cap height is about 300px, roughly **25:1** against the 12px text (estimate). The largest live text is 14px. The wordmark is type used as image (2 uses).
- **Colour:** 1 UI hue, the pink of the sale ticker, about 2% of the screen, repeated three times across the band. Everything else is achromatic, and the colour comes from photography.
- **Story arc:** the homepage has none: it is one screen and scrolling does nothing. The issue page does have one, driven by scroll. As the strip moves upward, the chapter row (CH 01 Brand-Mania … CH 07 An Archeology …) moves sideways, and the active chapter turns black. The beginning, the run of chapters and the end come from the magazine itself, not from web sections.
- **Transitions:** the step from home to issue is a hard cut. Within the issue, the strip and the chapter row move together, so one continuous scroll drives two axes.
- **Imagery:** fashion editorial photography (studio, flat grey seamless backdrop) and scans of the magazine's own pages. Consistent.
- **Human mark:** a whole printed issue shown as a strip 106px wide, so you see its rhythm (where the colour pages and the text pages fall) before you read any of it.
- **What an AI would have done:** a hero carousel with "Shop Issue Nº03", a product grid with prices and "Add to cart", and a block of editorial blurbs. Schema avoids that except where Shopify shows through: the **pink sale marquee is generic e-commerce furniture and damages the page.** The 14px grey nav (about #aaa on white) almost certainly fails contrast. As a site it is thin: one homepage image and one clever issue viewer.

## 3. Elisa Breyer Archive (catalogue of a painter's work)

- **One-line idea:** the paintings are the interface. All text is one 14px serif size, and the archive can be sorted by the physical size of the canvases, so the screen becomes a scale model of the studio.
- **Theme system:**
  1. A four-column grid with 10px margins and 10px gutters, rows aligned at the top so the bottoms are ragged. It runs the full length of the page, about 10,400px.
  2. A soft blurred glow behind the active pill: pink on the active sort, blue on the tags on a work page. 2 places, 7 pills on a work page.
  3. Paragon serif at 14px for everything: site name, nav, sort controls, captions.
  4. Scale as information. In "size" mode, works render in proportion to their real dimensions, left-aligned with a ragged right edge. A work page shows a dashed blue "1m²" reference square next to an outline of the canvas.
  5. A strip of colour chips, about 16 colours sampled from the painting, running down the right edge of a work page.
- **Gestalt:** groups come from space and alignment only. Borders in the first two screens: 0. Image tiles: 16. Figure and ground are clear: saturated paintings on white. Eye order: the pink glow on "chronological" (the only soft, glowing thing), then the most saturated painting (the blue face, top right), then the red bags (top left).
- **Negative space:** about 22% of the first screen is empty (estimate). The largest empty region is the 148px band above the grid, plus the holes left by uneven painting heights. The holes are honest: they come from real aspect ratios, not crops. The gutter is 10px and the gap between rows about 14px, so space between groups and within them is nearly 1:1. The archive is meant to read as one field. In size mode, about 25% on the right stays empty because the larger canvases set the scale. The grid is symmetric, but size mode is deliberately weighted to the left.
- **Scale and type:** 1 typeface, 1 size (14px), a **1:1** ratio. There is no headline. The site name is 14px, about 1% of viewport width. No type is used as image.
- **Colour:** the UI has 1 hue (the pink glow). Every other hue belongs to the paintings, which take about 75% of the area. The accent appears once per screen.
- **Story arc:** none, and it does not try for one. The chronological sort is the arc, and the "size" and "random" sorts reorder it. The work page is the turn: image on the left about 66% wide, a four-line museum label at the top right (title, 200cm x 150cm, Oil on Canvas, *2025* in italic), a zoom detail, the colour chips and the 1m² box.
- **Transitions:** continuous white ground. A click on a tile is a hard cut to the work page.
- **Imagery:** flat, colour-true scans of the paintings by the artist, uncropped and unframed. Fully consistent.
- **Human mark:** the dashed "1m²" square that tells you how big the painting is in your own room, and the colour chips pulled from each canvas.
- **What an AI would have done:** a hero with the artist's name in 120px serif over a blurred painting, "Selected Works" in a masonry grid with captions shown on hover, an "About the artist" block with a portrait, and a contact CTA. The real site has no heading at all, puts the sort controls where a hero would be, and turns dimensions and colour into interface.

## 4. Other Means (design studio, New York)

- **One-line idea:** one sentence that each project finishes. A fixed bar reads "Other Means [grey] … [black]", and the predicate changes with each full-screen project ("…is institutional authority and popular vernacular", "…is all the news that's fit to print", "…is language and typography", "…designs new visual languages that emerge from productive tensions").
- **Theme system:**
  1. The sentence bar: light grey (about #f0f0f0), inset 20px, about 58px tall. It appears on 5 of 5 slides captured.
  2. Two-tone grammar: the studio name in grey, the claim in black. 5 of 5.
  3. Full-bleed documentary photos of the work in place: a shop-window poetry display, a New York Times truck at a fountain, screenshots of live sites. 5 of 5.
  4. A white circular slide counter on the right edge at mid-height. 4 of 5.
- **Gestalt:** groups are made by enclosure, but only once: the bar. Boxes in the first two screens: 1 bar and 1 counter circle. On the website slides a screenshotted modal adds a second white box. Figure and ground: the photo is the ground and the bar is the figure. Eye order on slide 1: the sentence (the only live text, top), then the passer-by in a red shirt (motion blur, the only saturated colour), then the black-and-white posters in the window.
- **Negative space:** about 0% of the first screen is empty, because the photograph is the field. The only quiet area is the grey bar. The site has no between-section spacing, only hard cuts between slides. The pages are asymmetric, with the subject placed by the photographer. Density comes from the photos (poems legible in the window).
- **Scale and type:** 1 typeface ("folio" in the CSS, light weight 300). The first screen has 1 size, 27px, a **1:1** ratio. The sentence is 1.9% of viewport width in font size, and its bar spans 97% of the width. No type is used as image apart from what appears inside the photographed work.
- **Colour:** 0 UI hues: grey bar, grey and black text. All colour belongs to the work: the Yale School of Art red and blue screenshots, the NYT blue truck.
- **Story arc:** a slideshow advanced by the wheel. Each project is a hard cut, and the sentence carries the sequence. Like an index it has no climax, but the rewriting sentence gives it a voice from frame to frame.
- **Transitions:** a hard cut between photographs. The constant bar is the shared element, and only its predicate changes.
- **Imagery:** photography of the work in situ, by the studio or its photographer, with screenshots for the web projects. It is inconsistent on purpose: street photos sit next to flat UI screenshots. The screenshot slides, with modals open, read as clutter and are the site's weakest frames.
- **Human mark:** the predicate is written for each client. For the New York Times project it borrows the paper's own motto, "all the news that's fit to print".
- **What an AI would have done:** "We are a multidisciplinary design studio" in 80px, a three-column grid of case studies with hover zoom, a strip of client logos, and "Let's work together". The real site has one size, one sentence and no grid, and it shows the work in the street rather than in mock-ups.

## 5. ARS Type (type foundry, Amsterdam)

- **One-line idea:** every card is a live specimen. The typeface names itself in its own face, its name cycles through weights and styles, and oversized animated glyphs change behind it. Each card owns one colour.
- **Theme system:**
  1. A vertical card 450×594px with a 22px colour band at the bottom carrying its label ("New typeface release", "Blog post | 18 Jun 2026"). 5 cards seen across the carousel, all with the band.
  2. One colour per family: green for ARS Roman, pink-red for Region, blue for Maquette, brown for the NJPAC story. Each colour fills the card's band and glyphs.
  3. Background glyphs about 300px high that change roughly every 2 seconds ("&", "Zip", "AnT", "Nº2", "DiD", "Haas"). The four frames I captured each showed a different set.
  4. Titles cycling between weights and italics (Light italic, Regular, Bold), with ghost copies during the transition.
  5. A black round "OPEN ►" button on every card (5 of 5) and a heart-shaped fleuron logo.
- **Gestalt:** groups are made by enclosure (coloured card fields) and by repetition. Cards in the first two screens: 4 (3 whole and 1 peeking). Figure and ground are clear on the dark cards and weak on the white NJPAC card, where the brown image sat unloaded for the first 9 seconds. Eye order: the black fleuron logo (centred, alone), then the large white serif "ARS Roman Petit" on green, then the pink glyphs on the right-hand card.
- **Negative space:** about 30% of the first screen is empty (estimate). The largest empty region is the ~200px white band between the logo and the cards. It sets the cards apart like a shelf, but it also pushes the card bottoms to the fold edge. Space between cards (20px) is smaller than the padding inside them (29px). The layout is centred and symmetric apart from the peeking 4th card. All the density is inside the cards, which are deliberately crowded.
- **Scale and type:** 1 UI face (ARS Regional) plus each family shown in itself, so 4 faces on the fold. Text runs from 13 to 68px, and the glyphs reach about 300px, so about **23:1** from smallest to largest (estimate). The title is 68px, 4.7% of viewport width. The glyphs are type used as image throughout.
- **Colour:** 4 hues on the fold (green, brown, pink-red, blue), one per card, each covering about 10–15% of the screen. The UI chrome is black and white.
- **Story arc:** none. The homepage is a single-height carousel that moves sideways and is the full height of the window. There is no beginning or end, just a shelf.
- **Transitions:** cards slide sideways. Inside a card, the glyphs and title weights cross-fade.
- **Imagery:** type only, apart from the one photo on the blog card. Consistent.
- **Human mark:** the heart-and-fleuron logo. The Roman Petit card puts a "Medium Ornament" fleuron behind its title, so the logo's ornament turns up as a product.
- **What an AI would have done:** "Type for the modern world" as a hero, then a grid of grey tiles each showing "Aa", plus a type tester. ARS does better on the cards. **As a page, though, it is ordinary.** There is no structure past the carousel, the top band wastes about 22% of the fold, and on mobile the description collides with the style labels ("andespecially on screen" printed over "Regular Italic Swash", captured in `editorial-arstype-mobile-fold.png`). I keep it as the counter-example: a strong specimen system can sit on a weak page.

---

## Cross-site findings

### What all five share, lens by lens

- **No marketing hero (5 of 5).** None has a headline, a subhead and a button above the fold. Buttons labelled "Discover", "Learn more" or "Get started" on the fold: 0 in all five. Identity comes instead from:
  - the navigation set as headline (Ballet);
  - the printed object (Schema);
  - the work itself, full screen or in a grid (Breyer, Other Means);
  - live specimens (ARS).

  **On the first screen, each site shows real content or the actual menu, never a promise of content.**
- **Few typefaces (5 of 5).** Ballet uses 2 and the other four 1 for interface text. ARS shows more only because the fonts are its product.
- **Type scale: either one size or two far apart (5 of 5).**
  - Breyer and Other Means use exactly 1 text size on the fold (14px, 27px).
  - Ballet uses exactly 2 (178 and 11, 16:1).
  - Schema uses 12–14px plus a wordmark used as image (about 25:1).
  - ARS uses 13–68px plus glyphs (about 23:1).

  None has the default middle steps (H1 48, H2 32, H3 24, body 16). The extreme size is always the name or the content (nav word, wordmark, glyph), never a marketing line.
- **The interface has no colour of its own (5 of 5).**
  - UI hues: Ballet 0, Other Means 0, Breyer 1 (the pink glow), Schema 1 (the pink ticker), ARS 0 in the chrome (its colour belongs to the specimens).
  - Wherever there is colour, it comes from the content: paintings, photographs, specimen families.
- **Small text (5 of 5).** The smallest live text is 8–14px. Body or metadata text is 11–14px on four sites. Other Means is the exception at 27px, but it has only one sentence.
- **Narrow outer margins, full-width layout (5 of 5).** Margins are 10, 17, 20, 20 and 38px at a 1440px width, or 0.7% to 2.6%. None uses a centred column of about 1200px for its index or homepage. Schema centres small objects inside the full width, which is different from a max-width container.
- **One recurring framing device (5 of 5)** carries the identity and repeats on every screen:
  - Ballet: dashed box, 16 or more on the homepage;
  - Schema: centred object on white with grey/black nav states;
  - Breyer: the 14px serif with a glow pill;
  - Other Means: the sentence bar, 5 of 5 slides;
  - ARS: the card with a colour band, 5 of 5.
- **Grouping:** two sites group by enclosure (Ballet's dashed lines, ARS's colour fields), and three by space alone with 0 borders (Schema, Breyer, Other Means). **No site mixes methods:** each uses one border style or none.
- **Story arc is weak by design (4 of 5).** These are indexes and archives. Only Ballet has an ending that answers its opening (the address at nav size). The other four replace a narrative with a system the visitor reorders or advances: sort modes, slides, chapters, carousel. Here the content provides the pacing, not a planned set of sections.
- **Every site has one irregular hand-made mark (5 of 5)** against an otherwise strict system:
  - Ballet: the scribble logo;
  - ARS: the fleuron;
  - Schema: the script "Schema" on issue 03 and the translucent wordmark;
  - Breyer: the soft glow;
  - Other Means: a blurred passer-by in the first frame.

### Where they differ and still work (style, not principle)

- **Density.** Ballet's mono boxes and Breyer's grid are dense. Schema's issue page (about 85% white) and Other Means (one sentence) are sparse. Both ends work, because each site holds one density level consistently.
- **Colour.** Ballet is pure black and white. Breyer and ARS are saturated. Both work, because the saturation always belongs to the content.
- **Serif or grotesk.** Breyer uses a serif (Paragon). Ballet, Schema and Other Means use grotesks. Typeface style is not the principle; using a single typeface is.
- **Navigation model.** Vertical scroll (Ballet, Breyer), a wheel-driven slideshow (Other Means), a scroll that drives two axes (Schema issue), a sideways carousel (ARS). None is required. The common point is that the navigation model mirrors the content (a magazine's chapters, a studio's projects one at a time, a painter's catalogue as a wall).
- **Borders.** Dashed boxes (Ballet) and no borders (Breyer) both work. What fails is mixing them.

### Ten rules a design agent can test on a render

1. **No hero block.** The first viewport contains at least one real content item (a work, article, issue, project or product) or the real navigation. It does not contain a headline + subhead + CTA group. Test: no button on the fold whose label is a generic verb ("Learn more", "Get started", "Discover").
2. **Use one or two typefaces for interface text.** Test: count the distinct font families in the computed styles of visible text, leaving out fonts that are themselves the subject (specimens). The count must be 2 or fewer.
3. **Use few sizes, or extreme ones.** Test: either the first viewport has 3 or fewer distinct text sizes, or the largest-to-smallest ratio is at least 10:1 with no more than 1 size between 20px and 60px.
4. **The extreme size goes to a name or to content, never to a slogan.** Test: the largest text element on the fold is the navigation, the organisation's or work's name, a title, an address, or a specimen glyph.
5. **The interface stays achromatic.** Test: outside images and video, at most 1 non-grey hue, covering 5% or less of the viewport and used in 3 places or fewer per screen.
6. **Use full width with narrow margins on index pages.** Test: the outer margin at 1440px is 40px or less, and the main grid spans at least 94% of the viewport width.
7. **Use one way of grouping.** Test: count the distinct border styles (width × style × radius) on containers in the first two screens. The count must be 1 or fewer. If it is 0, the gap between groups must be at least 1.5× the gap within them, or exactly equal if the page is meant to read as one field (an archive grid).
8. **Repeat one framing device.** Test: a single distinctive element (a bar, a box style, a band, a pill) appears on 80% or more of the screens or sections, at least 5 times on the homepage.
9. **Give every image the same treatment.** Test: all content images share one corner radius and one crop policy: either all uncropped at their true aspect ratio (Breyer, Schema), or all full-bleed (Other Means), or all the same rounded frame (Ballet).
10. **Set metadata like a museum label, not like a dashboard.** Test: captions (title, dimensions, medium, year, credits) use the body size and are told apart only by line order, italics or case. They use no larger size, no colour and no icons, and there are no "card" shadows anywhere on the page.

(Not a rule, just one observation: only 1 of 5 sites closes by repeating its opening scale. An ending is optional for an index. It is not optional for a narrative page.)

### Measurements

All empty-space shares, and the wordmark and glyph ratios, are estimates from the screenshots. Font sizes and families are computed values at 1440×900.

| Lens | Ballet (institution) | Schema (magazine) | Breyer (archive) | Other Means (studio) | ARS Type (foundry) |
|---|---|---|---|---|---|
| UI typefaces | 2 (display + mono) | 1 (+ wordmark) | 1 (Paragon) | 1 (folio) | 1 UI + 3 shown |
| Text sizes on fold | 2: 178 / 11px | 3: 8 / 12 / 14px | 1: 14px | 1: 27px | 13–68px + glyphs |
| Largest : smallest | 16:1 | ≈25:1 (wordmark) | 1:1 | 1:1 | ≈23:1 (glyphs) |
| Headline font size / vw | 12.4% (widest word 45%) | wordmark ≈90% wide | n/a (1%) | 1.9% (bar 97% wide) | 4.7% |
| Type as image | address in giant type | wordmark ×2 | none | none | glyphs on every card |
| UI hues | 0 | 1 (pink ticker) | 1 (pink glow) | 0 | 0 (4 content hues) |
| Dominant colour share | white ≈80% | photo ≈95% (home) / white ≈85% (issue) | paintings ≈75% | photo ≈95% | white ≈55% |
| Empty share, first screen | ≈35% | ≈5% home, ≈75% issues | ≈22% | ≈0% | ≈30% |
| Boxes/borders, first 2 screens | 3 dashed + 1 circle | 0 | 0 (16 image tiles) | 1 bar + 1 circle | 4 cards |
| Between : within spacing | ≈1.5:1 | open (centred objects) | ≈1:1 (10 / 14px) | n/a (hard cuts) | ≈0.7:1 (20 / 29px) |
| Outer margin | 17px | 38px | 10px | 20px | 20px |
| Layout balance | off-centre, 2 columns | centred | grid; size mode weighted left | photo-led, asymmetric | centred |
| Marketing hero | no | no | no | no | no |
| Recurring device (count) | dashed box (16+) | grey/black uppercase nav, centred object | 14px serif + glow pill | sentence bar (5/5) | colour-band card (5/5) |
| Arc | stack; ending answers opening | none at home; scroll by chapter in issue | sort = arc | slides joined by one sentence | none (carousel) |
| Honest weak point | homepage is an About page; no images | Shopify sale ticker; low-contrast grey nav | none seen | screenshot slides look cluttered | top band wastes fold; mobile text overlap |
