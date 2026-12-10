# Top sites, key `brand`: consumer brand, product and commerce sites (2025–2026)

Captured 2026-12-10. Captures are in `research_notes/soul-v2/captures/brand-*`. They include the standard capture set and stepped viewport shots (`-sNN`, `-b-sNN`, `-cNN`). The stepped shots exist because Daylight, onsenSPA and Onyx are scroll-driven or video-led, and their `-desktop-full.png` comes out blank or blurred below the fold.

## Sources and how the five were picked

- **Webby Awards, Shopping & Retail (websites)**, https://winners.webbyawards.com/winners/websites-and-mobile-sites/general-desktop-mobile-sites/shopping-retail, read 2026-12-10. 2025: Onyx Coffee Lab won the Webby; DVF.com ("Seamless Chic", Roswell NYC) won People's Voice. 2026: "Find your love" (Decimal) won the Webby; lululemon (BASIC/DEPT) won People's Voice; LesserEvil (Anchour) was a nominee.
- **Webby Awards, Best Visual Design – Aesthetic**, https://winners.webbyawards.com/winners/websites-and-mobile-sites/features-design/best-visual-design-aesthetic, read 2026-12-10. 2025 nominee: Daylight Computer Store (basement.studio). The same list has the 2025 Apple iPad Air nominee and Shopify's 2026 Renaissance Edition (People's Voice).
- **CSS Design Awards gallery (eCommerce and newest entries)**, https://www.cssdesignawards.com/website-gallery?feature=eCommerce, read 2026-12-10. onsenSPA Niseko (Red Collar / moc-project) is listed at /sites/onsenspa-niseko/51025/. The page did not show its award tier: treat it as a current gallery entry, not a confirmed WOTD.
- **Awwwards** (www.awwwards.com) **and Commerce Cream** (commercecream.com) did not resolve from this session's network, so they could not be fetched. godly.website now redirects to another site. I used Awwwards only through search snippets to check candidates, and dropped two picks because of what I found:
  - **BOMBON Royal Swedish Candy** (Awwwards E-commerce Honors, Sep 2025) is a studio's internal concept, not a real company.
  - **Delta Cafés** (Awwwards HM Oct 2026 / SOTD Nov 2026) returns 403 to automated clients.
- I found no 2025/26 brand-website round-up from It's Nice That, Creative Review or Creative Boom.

| # | Site | Kind | Award evidence |
|---|---|---|---|
| 1 | daylightcomputer.com | hardware / industrial product | Webby 2025 nominee, Best Visual Design – Aesthetic |
| 2 | dvf.com | fashion house storefront | Webby 2025 People's Voice, Shopping & Retail |
| 3 | onyxcoffeelab.com | coffee roaster, photographic world | Webby 2025 Winner, Shopping & Retail (the site cites it) |
| 4 | onsenspa-niseko.com | hospitality / place (in-room spa, Niseko) | CSSDA gallery, Dec 2026 |
| 5 | lesserevil.com | loud, playful snack brand | Webby 2026 nominee, Shopping & Retail |

The luxury slot is honest but weak. The fashion-house sites on the 2026 Awwwards lists are all campaign microsites (Max Mara "Jacket Circle", Miu Miu "A House that we shaped", Cartier W&W 2026), not storefronts. The one fashion **storefront** that won a top-tier commerce award (DVF) is ordinary. I kept it as a control because it shows the default these lists reward when the public votes.

---

## 1. Daylight Computer (daylightcomputer.com)

- **One-line idea:** the page is one day of sunlight. It starts on morning grass, runs through bright day with window-leaf shadows, then dusk peach, amber glow and night, and ends at a campfire. The product's promise (a screen made for sunlight with no blue light at night) is the clock the page runs on.

- **Theme system:**
  1. **Moving light as the ground.** A soft leaf-and-window shadow drifts across the off-white ground in about 8 of 16 viewport steps (from step 3 to the dusk sections). That shadow is the "daylight".
  2. **A colour-temperature ramp tied to scroll.** The ground goes grass green → warm white (#FAF6F2-ish) → sky blue photo → peach (#F7B68A-ish) → full amber (#FFA500-ish) → black → ember orange. The ramp never runs backwards: it is a one-way clock.
  3. **Amber as a function as well as a colour.** The orange ORDER NOW button is on screen in every viewport (16/16). The amber screen state is the climax, and the footer wordmark is amber. The second hero frame already flips the tablet to an amber screen, so the ending is foreshadowed in the first 900px.
  4. **A light humanist sans with italic serif inserts.** ABC Room carries the text. ABC Arizona Flare italic picks out one word per headline: "Introducing *Daylight*", "*paper-like* display", "a *computer* you can use *outside*". I counted 4 italic inserts.
  5. **Real people outdoors in natural light.** All 7 people photos are outdoors or in daylit rooms. None are studio shots.

- **Gestalt:**
  - The first two screens hold 4 boxes: the frosted nav pill, the Kids promo card, the newsletter card, and the video thumbnail with an orange outline. Everything else is grouped by space alone.
  - Figure and ground are clear: a tilted tablet on grass.
  - Eye path:
    1. The headline, top-left, white on dark grass, the largest type.
    2. The tablet, centre-right, the only pale large object, tilted about 20°.
    3. The orange ORDER NOW button, bottom-right, the only saturated colour.
  - The Kids badge competes with these. It is clutter.

- **Negative space:**
  - The first screen has little empty area as such: a full-bleed photo with about 55% low-detail grass that works as quiet ground.
  - From step 3 onward, the manifesto screens are about 85% empty. One centred line ("We refuse to accept a future where our devices are exhausting…") sits on light and shadow, and the emptiness is the daylight itself.
  - Space between sections vs within: about one full viewport between statements against roughly 40px inside a block, so about 20:1. The page uses whole empty screens as beats.
  - The layout is mostly off-centre: hero text left, product right. The manifesto lines are centred.
  - Deliberately dense places: the app-icon grid (9 tiles) and the footer.

- **Scale and type:**
  - 2 families (Room, Arizona Flare), plus Room Extended for the footer wordmark lockup.
  - First-screen type ratio: 60px / 12px = **5:1**. The H1 is 60px, **4.2% of viewport width**, with a measure of about 590px (41% of width).
  - Type as image: the "daylight" wordmark in the footer, about 290px tall in amber over a fire photo.

- **Colour:**
  - 2 hues do the work: amber/orange and the neutral warm white. Green, blue and black come from the photographs.
  - The dominant colour is warm white, about 45% of page height. Dark or black is about 30%.
  - The amber accent appears 16/16 viewports as the CTA. Two whole viewports are flooded with amber.

- **Story arc:**

  | # | Section | What it shows and how it looks |
  |---|---|---|
  | 1 | Hero | grass, tablet, headline. Dark photo, open |
  | 2 | Hero, second state | night, blue tablet, amber screen. Dark (foreshadow) |
  | 3 | Manifesto line | white plus shadow. Very open, type only |
  | 4 | "Introducing Daylight" | white, type only |
  | 5 | **TEMPO CHANGE** | full-bleed video of a man at a laptop in a daylit room, "first full-speed paper-like display" plus 3 feature icons |
  | 6 | Use cases | reading, note-taking, writing. A 3-up photo row, white |
  | 7 | Apps | a dense 9-icon grid |
  | 8 | Sunburst | a line-drawn vision statement. White, open |
  | 9 | Outdoor computing | a woman on a hillside, blue sky. Photo, bright |
  | 10 | Tablet in sunlit grass | photo plus 3 benefits |
  | 11 | **TURN** | the ground goes peach: "When the lights go off, enjoy the amber…" |
  | 12 | **CLIMAX** | full amber field, same sentence complete |
  | 13 | Black ground | hands holding a glowing amber tablet. "Goodbye, blue light" |
  | 14 | Dark | "Dive deeper" tiles, testimonials, press logos |
  | 15 | Public Benefit Co. | founder letter with an amber sunburst. Dark |
  | 16 | Footer | campfire, giant amber wordmark, ORDER NOW |

  There is a visible beginning (morning), a turn (dusk) and an ending (fire). The ending calls back to the opening's amber tablet state and to the sunburst. The section after the climax (testimonials and press) sags into an ordinary stack.

- **Transitions:** mostly continuous ground. The white plus shadow layer persists for several sections, then the ground colour cross-fades white → peach → amber → black as you scroll. Pinned scroll is used for the manifesto (word-by-word reveal) and the amber sentence. There is one hard cut into the video.

- **Imagery:**
  - Commissioned lifestyle photography and video, all in natural light, warm grade, shallow depth.
  - The product is always shown in use outdoors. There are no white-background packshots on the home page.
  - Icons are thin line drawings in one weight.
  - Treatment is consistent apart from the app logos.

- **The human mark:** the same sentence, "When the lights go off, enjoy the amber glow", is set twice. It appears first half-revealed on peach and then complete on full amber, so the reader feels the light change while reading one line.

- **What an AI would have done instead:** a dark-mode hero with a floating tablet render, then "Features" in a 3×2 card grid, specs table, testimonials carousel, FAQ, footer, all on one neutral ground with blue accents. The real page's choices are:
  - commit the ground colour to a time of day that changes once, one way;
  - spend whole empty screens on one sentence;
  - never show the product on white;
  - make the climax a colour field rather than an image.

## 2. Diane von Furstenberg (dvf.com)

- **One-line idea:** none at the level of the page. The brand idea (the wrap dress and leopard and graphic prints) lives in the clothes and in one closing tile. The site is a competent Shopify-style storefront. This is honest: it is a celebrated site whose award is for usability and public vote, not for design.

- **Theme system:**
  1. **Leopard print:** the holiday illustration's gift box, the leopard wrap suit photo, and the footer ground. That is 3 recurrences, and the footer is the strongest brand moment on the page.
  2. **Wrap silhouette:** in every editorial image (6).
  3. **Saturated studio backdrops** (pink, berry, cobalt): 4 recurrences.
  4. **The geometric grotesk logotype:** top and footer only.

- **Gestalt:**
  - Grouping is by alternating split blocks: a half-width editorial photo next to a half-width product carousel, mirrored left and right (2 rows).
  - The first two screens hold 1 bordered box (the illustrated banner frame) plus the product cards: about 4 visible cards, image-only with no borders.
  - Eye path on the fold, after the overlays are dismissed:
    1. The red leopard gift box, centre, the only saturated mass.
    2. "DVF UNWRAPPED / DAILY DEALS" in red.
    3. The logo.
  - On first load, a 15%-off modal and a cookie bar cover about 45% of the fold. The first thing the eye actually lands on is the discount.

- **Negative space:**
  - About 10% of the first screen is empty: the illustration fills the frame.
  - The largest empty region is the white gutter left of "Best Sellers" (about 170×250px), and it carries nothing.
  - Space between sections vs within is about 1:1. Sections butt together with no breathing room, while the carousels have 8–10px gutters.
  - The layout is symmetric in a checkerboard. It is dense everywhere at the same level.

- **Scale and type:**
  - Jost carries about 1,000 text nodes and Futura PT about 100, so effectively 1 geometric family in 2 builds. The SVG logotype is a third shape.
  - The largest live text on the fold is the 28px modal headline. Section headings like "Best Sellers" are about 26px.
  - The headline is 1.9% of viewport width: there is no headline. The "DVF UNWRAPPED" text is baked into the image.

- **Colour:**
  - Many hues come from photography (pink, berry, cobalt, red, navy). None is chosen by the system.
  - White UI is about 40% of the page.
  - Black is the accent: buttons and the footer logo.

- **Story arc:**

  | # | Section | What it shows and how it looks |
  |---|---|---|
  | 1 | Holiday banner | illustrated, framed |
  | 2 | "New Collection" | full-bleed photo |
  | 3 | Best Sellers | carousel |
  | 4 | Holiday Edit | photo plus carousel |
  | 5 | Workwear | carousel plus photo |
  | 6 | Wrap Dresses | full-bleed leopard on cobalt |
  | 7 | Footer | on leopard print, with "Be the woman you want to be." |

  This is a stack of equal sections. The only tempo change is the cobalt and leopard full-bleed near the end, which is effectively the climax by accident. The footer quote is a real ending line. It works because it is the founder's motto set large on her print.

- **Transitions:** hard cuts with a 4px white gap. There are no shared elements.

- **Imagery:**
  - Studio and location fashion photography with consistent model casting and hair.
  - The backdrops are inconsistent (pink stair, berry studio, cobalt), so the set reads as campaign assets placed side by side.

- **The human mark:** the footer set on a full leopard print with the motto "Be the woman you want to be." in quotation marks. Someone chose to end on the founder's voice rather than on links.

- **What an AI would have done instead:** almost exactly this. The difference between this and the default is the leopard footer and the casting.

## 3. Onyx Coffee Lab (onyxcoffeelab.com)

- **One-line idea:** coffee as a dark craft rite. A blackletter voice, a skull mark and moody low-key photography sit on a cream "parchment" ground. It reads as a tattoo-parlour Gothic sensibility applied to specialty coffee.

- **Theme system:**
  1. **Blackletter headlines (type as image).** About 11 recurrences: "krampus", "guatemala el injerto gesha", "doyenne", "we are a certified b-corp", "fall offerings", "circadian", "subscribe & save", "come visit us", and others. They are set lowercase, which softens the Gothic.
  2. **The skull glyph:** logo, pour-over carafe, tea tag and packaging. That is 5 or more recurrences, so the mark lives inside the products.
  3. **Script signatures:** the "Onyx" hero script, the producer "Wilfrido Lamastus" signature, and the Holiday guide. 3 recurrences: the human hand.
  4. **Low-key, warm-graded product photography** in nearly every tile. Many are background videos.
  5. **Alternating cream and black bands**, plus arched image tops for the origin cards (Peru, Ecuador, Colombia).

- **Gestalt:**
  - Grouping is by enclosure everywhere: 2-up photo cards with text overlaid and outlined ghost buttons.
  - The first two screens show 2 large cards and 2 outlined buttons, plus the top ticker bar.
  - Figure and ground: hero copy is centred white over a coffee-cherry branch, and the ground is a busy photo.
  - Eye path:
    1. The script logo, centre, white, the largest mark.
    2. The red cherries.
    3. The "EXPLORE OFFERINGS" link.

- **Negative space:**
  - The first screen is full-bleed photo with no empty area. Below the hero, the cream margins around the cards run 30–40px.
  - Space between sections vs within is about 1:1. It is uniformly medium.
  - The layout is centred and symmetric. Density is even, with no planned quiet.

- **Scale and type:**
  - Montserrat runs the UI (about 400 nodes). The blackletter (Kapra/Bajern) runs headlines, plus Room-205 and Gotham. That is 4–5 families.
  - The hero logo is about 290px wide, 20% of viewport width, as an image. Body copy is 10–12px, which is too small; 10px is the smallest in the first screen.
  - The section heads are 68px blackletter.

- **Colour:**
  - Effectively monochrome (cream, black, warm brown) from photography.
  - The only accent hue is the (RED) partnership red, in 1 section. That restraint is good.

- **Story arc:** hero → box sets and gift guide → seasonal coffee → single origin → Doyenne → classes and menu → B-corp → explore and wholesale → producer spotlight → fall offerings with arches → Circadian → James Beard → awards strip → (RED) → merch and matcha → subscribe → visit → press quotes → 4-up shop → footer.
  - That is about 19 sections at equal weight. It is a stack. The tempo changes come only from alternating cream and black bands.
  - There is no climax. The footer has the letters "O N Y X" spread across the full width as a closing gesture, which calls back to the logo weakly.

- **Transitions:** hard cuts between cream and black bands. Several bands are scroll-scrubbed video strips that sit blurred until they load. In stills they read as smears.

- **Imagery:**
  - In-house photography and video: farms, producers, cafés, products.
  - The treatment is consistent: low key, warm, shallow depth of field.
  - Packaging design carries much of the brand (blackletter, skull).

- **The human mark:** the producer's own signature, "Wilfrido Lamastus", set huge beside a black-and-white portrait. The farmer is credited in his own hand.

- **What an AI would have done instead:** a white coffee shop template with sans headings, beige accents and a product grid. What makes the real one not that:
  - the blackletter set lowercase;
  - the skull inside the products;
  - the refusal to use any colour except what the coffee photos provide.

  The section architecture, though, *is* the template. The voice is carried entirely by type and photography, not by the structure.

## 4. onsenSPA Niseko (onsenspa-niseko.com)

- **One-line idea:** one night in Niseko, told as a scroll from snowfall to first light. The page moves washi paper → frost → dusk → "Twilight" → "First Light" → a lantern in the snow → morning. It is booked as a ritual rather than sold as a service.

- **Theme system:**
  1. **Washi paper ground.** A hexagonal asanoha-like pattern on cream appears in about 5 sections: intro, treatments, Tokyo, Niseko, logo. It alternates with **ink-night ground** in about 5 sections: twilight, the private spa, book, FAQ.
  2. **Time-of-day chapter words** set as giant serif type in dark-on-dark: "Twilight" and "First Light" at about 170px. Underneath runs a 4-step progress rail (Soak · Care · Rest · Morning) that recurs in 3 sections. A second rail (Tokyo · Journey · Niseko · Restored) appears in 2 sections.
  3. **Frost crystals.** A full-bleed hoar-frost photo for "Niseko's silver world", then frost fragments framing the Book and FAQ screens (2 sections). The texture returns at the end.
  4. **A thin hairline with a single red dot.** It is the hours slider (12 noon–5 AM), the price slider and the curve on the Tokyo→Niseko map, about 4 recurrences. The vermilion square seal 癒 echoes the red dot: 3 recurrences.
  5. **Widely tracked serif, everything set slow:** letter-spacing about 0.1em, centred short lines, a brush-script "Conquer the JAPOW. Unwind in pure bliss."

- **Gestalt:**
  - Grouping is by space and centring. There are almost no boxes: 1 pill button and 1 bordered rating card in the first two screens, plus 3 outlined pills in the second hero state.
  - Figure and ground: one full-bleed video plate per screen with type on it.
  - Eye path on the fold:
    1. The giant translucent kanji 癒湯 over Mount Yotei. Scale plus transparency make it the first thing seen.
    2. The mountain peak, centre.
    3. The SOUND pill.
  - The hero then cycles to a massage close-up and to a panel with the location, booking and a 4.8 rating.

- **Negative space:**
  - The first screen is a full image. The paper sections are about 85–95% empty (the intro is one centred column about 470px wide on a 1440 screen).
  - The largest empty region is the paper screen before "Conquer the JAPOW" resolves, which is a whole viewport of nothing but paper. It is a breath before the copy.
  - Space between sections vs within: about 1 viewport of spacing against 20–30px within, so about 30:1, the most extreme of the five.
  - The layout is symmetric and centred for narrative. It goes off-centre (a left list with a right circle image) only for treatments and prices.
  - The treatments and prices list is dense on purpose: the one place to read carefully.

- **Scale and type:**
  - Hiragino Mincho for running text and a custom serif display ("NisekoB1F"), plus a brush script as an image. That is 2–3 faces.
  - The kanji on the fold is about 700px tall, as an image. The chapter words are 171px (11.9% of viewport width). The smallest text is 10px (SOUND).
  - The first-screen ratio is about 70:1 counting the kanji, or 17:1 for live type.

- **Colour:**
  - 2 grounds: cream paper and blue-black ink.
  - 1 accent: vermilion red (the seal, the slider dots, the treatment names), used in about 6 small places.
  - Photographic hues stay in blue-grey snow and amber lantern.
  - Ground split is about 50/50 cream and dark.

- **Story arc:**

  | # | Section | What it shows and how it looks |
  |---|---|---|
  | 1 | Fold | mountain video with kanji, cycling to massage and then booking. Dark |
  | 2 | Paper | brush-script "Conquer the JAPOW" plus a centred story. Open, light |
  | 3 | Frost | "Niseko's silver world," (the sentence continues across screens). Image |
  | 4 | Dusk blur | "one you'll never forget." |
  | 5 | **TEMPO CHANGE** | "Twilight", giant dark-on-dark type with the Soak/Care/Rest/Morning rail |
  | 6 | "First Light" | type |
  | 7 | **CLIMAX** | a lantern in falling snow, "Your Niseko stay, with a private spa." |
  | 8 | Night | hours slider "Until late", "Together", "Right here, in your room". Dark, open |
  | 9 | Return to paper | treatments and prices. Dense list plus a circle image |
  | 10 | Tokyo | origin story, rating and photos |
  | 11 | Niseko | the map curve lands in Niseko, plus a snow photo |
  | 12 | Seal | logo with the "Restored" rail |
  | 13 | Book | on ink with frost corners |
  | 14 | FAQ | on ink with frost |

  This has a clear beginning, turn and ending. One sentence is split across three screens. The ending goes back to the frost texture of section 3 and to the night ground.

- **Transitions:** continuous ground with long gradient fades (paper → frost → dusk → night) and pinned type sequences. The red-dot hairline is the shared element that travels between sections.

- **Imagery:**
  - Licensed or commissioned video and photo: snow, frost, lantern, hands.
  - All are graded cold blue, or warm only where there is a flame.
  - The treatment is highly consistent. Type and texture do as much work as the photos.

- **The human mark:**
  - The opening sentence is broken across three full screens: "Niseko's silver world, / one you'll never forget."
  - The price is shown on a hairline slider with a red dot (90 min ¥48,000 → 120 min) rather than in a table.

- **What an AI would have done instead:** a hero photo of a massage with "Luxury In-Room Spa in Niseko", a "Book Now" button, 3 icon cards (Professional, Late Hours, In-Room), a pricing table, testimonials and FAQ. The real one:
  - makes the reader live through a night;
  - uses giant dark-on-dark chapter words that are nearly invisible on purpose;
  - turns every number (hours, price, distance) into the same hairline-and-dot object.

  A criticism: the narrative takes about 7 screens before the first price, and a sound toggle is on screen throughout.

## 5. LesserEvil (lesserevil.com)

- **One-line idea:** a saturated snack aisle with character. Every surface is a sunset gradient (yellow → orange → pink), with real puffs and popcorn flying through it, and the packaging's cartoon mascots act as the cast.

- **Theme system:**
  1. **The yellow → pink gradient.** It appears on the top bar, every primary button (about 12), the mission card and the hero ground (orange-red). That is about 15 recurrences, and it is the glue.
  2. **Flying real food cut-outs** (popcorn, puffs, rings) floating at the margins. They appear in the hero, the popup, "Curb your cravings" and the footer, so 4 sections.
  3. **Chunky "sticker" UI.** Pill buttons with a hard 3–4px dark offset shadow and dark outline, plus ✦ sparkles flanking every button label. About 12 buttons, all identical.
  4. **Wavy edges.** A scalloped header bottom, wavy underlines on links, and a squiggle under the mission text. About 4 recurrences.
  5. **Mascots from the packs:** the cowgirl, the alien-hair Moonion girl, and a 3D purple baby. 3 or more recurrences.

- **Gestalt:**
  - Grouping is by rounded enclosure: product cards, the retailer pill bar, the mission card, the comparison table and the lilac story panel.
  - The first two screens show about 8 enclosed shapes: header, CTA pill, ticker, 3 product cards, arrow button and the "Explore all" pill.
  - Figure and ground: the packs on the right are the figure, and the orange-red ground is busy with puffs.
  - Eye path:
    1. The two bright packs, from colour and size.
    2. "THERE'S A NEW PUFF IN TOWN", white, about 56px, caps.
    3. The FIND SNACKS pill.

- **Negative space:**
  - The first screen has about 0% empty area, because ground and puffs fill it.
  - Below the fold, about 35% of each screen is cream space, and "Curb your cravings" sits in a generously open band.
  - Space between sections vs within is about 3:1.
  - The hero is off-centre (text bottom-left, packs right). The body is mixed: centred statements and left-aligned split blocks.
  - The comparison table is dense on purpose.

- **Scale and type:**
  - 1 family (Good Sans), plus the hand-lettered logo and the pack type as image.
  - First-screen ratio: about 56 / 16 = 3.5:1. The headline is about 3.9% of viewport width (estimate).
  - "HEALTHIER. TASTIER. HARD TO PUT DOWN-IER." is set in condensed caps, a second voice inside the same family.

- **Colour:**
  - 5 or more hues do work: yellow, orange, pink, lilac and teal-navy text, plus the pack greens.
  - The cream ground is about 50%. The gradient accent is everywhere.
  - What keeps it coherent: one dark navy (#0E2A3A-ish) for all text and outlines, one cream ground, and the gradient always running in the same direction.

- **Story arc:**

  | # | Section | What it shows and how it looks |
  |---|---|---|
  | 1 | Hero | orange-red, packs. Loud |
  | 2 | Ticker | claims ("organic + gluten-free") |
  | 3 | Product carousel | cream |
  | 4 | Retailers | pink pill |
  | 5 | "Curb your cravings by giving in to them" | flavour pills, open |
  | 6 | Mission | gradient card with the 3D baby |
  | 7 | "Snacks that satisfy" | lifestyle photo carousel |
  | 8 | "How we snack up" | comparison table |
  | 9 | "Healthier. Tastier." | lilac panel plus aisle photo |
  | 10 | Ticker | repeated |
  | 11 | Newsletter | pink card with the mascot |
  | 12 | Footer | navy |

  The loud hero falls into a stack of medium sections. The ticker repeating before the footer is the only callback. There is no climax.

- **Transitions:** hard cuts on a continuous cream ground. The two tickers bracket the body.

- **Imagery:**
  - Pack shots (the illustrated packs do the brand's character work) and real snack cut-outs.
  - Flash-lit, saturated lifestyle photos of people with packs.
  - 1 3D character.
  - The mix holds together because all photos share the same hard flash and saturated grade.

- **The human mark:** "HARD TO PUT DOWN-IER." The made-up comparative is set in heavy caps. The ✦ sparkle on both sides of every button is a second, smaller one.

- **What an AI would have done instead:** this is close to what a good AI would produce now: gradient pills, floating food, a comparison table. What keeps it from the default:
  - the hard offset shadow and outline on every control (one strict UI shape for a loud palette);
  - the cast of pack mascots;
  - flash photography instead of clean studio shots.

  It is a well-executed loud brand, not a design landmark.

---

## Cross-site findings

### What they share, lens by lens

- **A single idea you can name:** 4/5 (DVF has none at page level).
  - Two of the four strongest (Daylight, onsenSPA) use the **same kind** of idea: a time-of-day arc mapped to scroll. Daylight runs morning → campfire; onsen runs dusk → first light.
  - This is the clearest finding here. When a commerce page has a real story arc, the ground colour carries it, changing in one direction, and the product's benefit is the reason for the change: sunlight readability and blue-free nights for Daylight, rest through the night for onsen.
- **Theme system of 3–5 elements that recur:** all 5 have at least 3. They differ in how many recurrences there are and where they live:
  - Daylight: amber CTA 16/16 viewports, shadow layer about 8, italic inserts 4.
  - onsen: paper/ink alternation about 10 sections, red-dot hairline about 4, chapter rail 3.
  - Onyx: blackletter about 11, skull 5 or more.
  - LesserEvil: gradient about 15, sticker buttons about 12.
  - DVF: leopard 3.
  - A theme element works when it recurs at least 4 times **and in different roles**. Examples: amber as button, as screen and as wordmark; red dot as slider, price and map. LesserEvil's gradient is at least 4 times but in one role (fill), so it reads as decoration more than as an idea.
- **Every strong site has one accent and places it as a system:** Daylight amber, onsen vermilion, Onyx (none beyond the black/cream; red only for the partner). 3/5 use **a single accent hue**. The loud one (LesserEvil) uses a gradient as its accent, applied always in the same direction.
- **Type families:**
  - Strongest sites: 2 (Daylight, onsen). Onyx: 4–5. DVF: 1–2. LesserEvil: 1.
  - The two best each pair a quiet text face with one expressive display voice used sparingly: Arizona italic for 4 words, a brush script for 1 line.
  - **Type as image** appears on 4/5: Daylight's footer wordmark, onsen's kanji and script, Onyx's blackletter and script, LesserEvil's packs.
- **Negative space as tempo:** the two strongest spend **whole empty viewports** on one sentence. Daylight does it at least 4 times, onsen at least 5. Their between-to-within spacing ratio is about 20–30:1, against about 1:1 (DVF, Onyx) and about 3:1 (LesserEvil) for the stacks. That ratio separated the narrative sites from the stacks more cleanly than anything else measured.
- **Story arc:** 2/5 have a real beginning, turn and ending (Daylight, onsen). 3/5 are stacks of equal sections (DVF, Onyx, LesserEvil), and two of those three won or were nominated in Shopping & Retail. The commerce awards reward the stack. The visual-design awards and galleries reward the arc.
- **Ending that calls back:** Daylight (amber tablet → campfire and amber wordmark), onsen (frost returns, night ground), DVF (leopard footer and motto). Onyx's spread "ONYX" letters are a weak callback. 3/5 do it on purpose.
- **Transitions:** the narrative sites use **continuous ground** that changes colour slowly (cross-fades, pinned type). The stacks use hard cuts. No site uses decorative section dividers, apart from LesserEvil's scalloped header.
- **Imagery:**
  - All 5 use one consistent photographic grade: Daylight natural warm light, onsen cold blue with flame-warm, Onyx low-key warm, LesserEvil hard flash and saturated, DVF studio (the least consistent).
  - None uses stock-looking packshots on white on the home page, except DVF's product cards.
  - **Product shown in its world, not on white:** 4/5.
- **Boxes:** the two strongest have ≤4 boxes in the first two screens and group by space. The stacks have 6–10 enclosures. Fewer boxes went with a stronger idea.

### Where they differ and still work (style, not principle)

- **Light vs dark grounds:** Daylight is mostly light and goes dark at the end; onsen alternates; Onyx alternates. Polarity is not the principle. *Changing polarity once, for a reason* is.
- **Loudness:** LesserEvil is maximal and coherent, onsen is near-silent. Both hold together through **one strict constant**: LesserEvil's single navy for every text and outline plus one button shape; onsen's single serif and red dot. A loud site stays coherent when everything except colour is fixed.
- **Type style:** Onyx's blackletter, Daylight's light humanist sans and onsen's tracked Mincho are each right for their world. The genre is free. The shared trait is *one display voice, used sparingly or uniformly, never mixed with a second display voice*. Onyx breaks this with script plus blackletter plus Gotham, and it is the busiest of the strong sites.
- **Centred vs off-centre:** onsen is centred, Daylight's hero is off-centre, LesserEvil's hero is off-centre. Centring works for slow, one-line narrative screens. Off-centre works for a hero that has to hold product and text together.
- **Motion:** Daylight and onsen are scroll-scrubbed. Onyx uses background video. LesserEvil uses gentle floats. Motion level does not separate good from ordinary. Whether motion serves the arc does: the light changing versus video for its own sake.

### Ten rules a design agent could follow (each testable on a render)

1. **Name the page's clock.** The page's ground colour should move through 3 or more states in one direction, from start to end, for a reason tied to the product: time of day, heat, depth, ripeness. *Test:* sample the dominant background colour every viewport. The hue/lightness sequence should be monotonic or have exactly one turn, not alternate randomly.
2. **One accent, many roles.** Choose one accent hue. It must appear as at least 3 different kinds of object (button, a full-bleed field or image, a mark or wordmark) and on at least 70% of viewports. *Test:* count accent-coloured objects per viewport and their types.
3. **Spend at least two empty screens on single sentences.** For a brand or story page, at least 2 viewports should hold one line of ≤15 words and be ≥80% empty. *Test:* in viewport screenshots, the share of pixels within ΔE<5 of the ground is ≥80% on at least 2 viewports.
4. **Space between sections at least 8× space within a block** on narrative pages. *Test:* measure the vertical gap between the last text of one section and the first text of the next, against line or element gaps inside a section.
5. **Two typefaces, one expressive.** One text family plus one display voice. The display voice is either used for ≤5 words per screen (an italic insert, a script line) or is the only headline style. *Test:* count font families in the computed styles (≤2, plus the logo as image). Count display-face words per viewport.
6. **Show the product in its world.** No packshot on white or flat grey above the fold or in hero-scale images. The product appears in the environment its benefit is about (sunlight, snow, an aisle). *Test:* hero and full-bleed images have no uniform background ≥40% of the frame.
7. **≤4 enclosed boxes in the first two screens.** Group by space and alignment first. Use enclosure only for UI the user acts on (nav, CTA, cart). *Test:* count bordered or filled rectangles with radius or stroke in viewports 1–2.
8. **Build a climax: one viewport louder than all others.** There should be exactly one section whose colour field or image scale exceeds every other: a full-bleed colour flood, the largest type, the largest image. Place it at 55–80% of page height. *Test:* find the viewport with the highest saturation × area or the largest type, check that it is unique and where it sits.
9. **End on the opening.** The footer or last section must reuse a specific element from the first screen: the accent colour as a field, the hero texture, the hero sentence, or the wordmark at display size. *Test:* compare the dominant colour or texture or text of the first and last viewports and require a shared element.
10. **When loud, freeze everything except colour.** If the palette has ≥4 working hues, then use one text colour (one dark used for all text and outlines), one button shape (identical radius, stroke and shadow on every control) and one image grade. *Test:* count distinct text colours (≤2), distinct button styles (1), and the variance of photo saturation and contrast.

### Numbers

Measured with computed styles at 1440×900 after 6s of load, or estimated from screenshots ("~").

| Measure | Daylight | DVF | Onyx | onsenSPA | LesserEvil |
|---|---|---|---|---|---|
| Page height (px) | 18,848 | 4,932 | 14,042 | 14,620 | 7,285 |
| Viewports of scroll | ~21 | ~5.5 | ~15.6 | ~16 | ~8 |
| Font families in use (computed) | 2 (+1 extended) | 2 (Jost, Futura PT) | 4–5 | 2 (+script img) | 1 |
| Largest live type on fold | 60px | 28px (modal) | ~68px (script logo img ~290px w) | 171px (chapter); kanji img ~700px tall | ~56px (est.) |
| Smallest on fold | 12px | ~11px | 10px | 10px | ~12px |
| Fold type ratio (live) | 5:1 | ~2.5:1 | ~7:1 | ~17:1 | ~4.5:1 |
| Headline as % of viewport width | 4.2% | n/a (in image) | ~20% (logo img) | 11.9% | ~3.9% |
| Boxes in first two screens | 4 | ~5 | ~6 | ~2 | ~8 |
| Empty share of first screen | ~0% (photo), ~55% quiet ground | ~10% | ~0% | ~0% (video); paper screens ~90% | ~0% |
| Between : within section spacing | ~20:1 | ~1:1 | ~1:1 | ~30:1 | ~3:1 |
| Hues doing work | 2 (amber + warm white) | many (photo-led) | ~1 (cream/black/brown) | 2 grounds + 1 accent | 5+ |
| Accent recurrence | amber CTA 16/16 viewports | black buttons | red in 1 section | vermilion ~6 places | gradient ~15 |
| Theme element max recurrences | 16 | 3 | ~11 | ~10 | ~15 |
| Sections | ~16 | 7 | ~19 | ~14 | ~12 |
| Arc (beginning/turn/end) | yes | no (stack) | no (stack) | yes | no (stack) |
| Ending calls back to opening | yes (amber, fire) | partly (leopard footer) | weak | yes (frost, night) | weak (ticker) |
| Product in its world | yes | partly | yes | yes | yes |

### Honest notes

- Two of the five are ordinary as design: DVF (a template storefront) and LesserEvil (a well-executed loud brand built from current defaults). Onyx won a Webby but has a template's structure under a strong type voice.
- The lesson for an agent: the **Shopping & Retail** juries rewarded clear shopping. The page-as-story qualities this brief cares about came from the visual-design and gallery lists.
- Two awards tiers are unconfirmed: onsenSPA's CSSDA tier and Daylight's status beyond Webby nominee.
- Awwwards and Commerce Cream were unreachable (DNS blocked in this session), so no picks came directly from those lists.
