# Awwwards: five sites through the rubric

Key: `awwwards`. Date of capture: 2026-12-10.

## Source and selection

- Lists used: Awwwards Sites of the Month, https://www.awwwards.com/websites/sites_of_the_month/, and the 2025 Site of the Year badges on Awwwards listing pages.
- **Caveat on access.** This session could not reach awwwards.com: WebFetch failed DNS and curl's tunnel was closed. I read the lists through WebSearch result extracts of those Awwwards pages and cross-checked them against Commarts and the Awwwards case-study URLs. The month labels come from search extracts, so treat them as near-certain but not verified on the live page.
- 2026 Sites of the Month found: Bruno Simon portfolio (Jan), The Renaissance Edition / Shopify Design (Feb), GQ & AP Extraordinary Lab / Immersive Garden (Mar), Oryzo AI / Lusion (Apr), Floema / Bürocratik (May), Son Daven / The First The Last (Jun), Lama Lama (Jul), ERA Residence (Aug), Why Zero (Sep), Santioni Spirits / Active Theory (Oct).
- 2025 Sites of the Month found: Dropbox Brand / Daybreak (Feb), Siena Film Foundation / G-NS + Niccolò Miranda (Mar), Navigate / Resn (Apr), Anime.js (May), Montfort / Immersive Garden (Jun), Tracing Art / Resn (Jul), Cartier Watches & Wonders / Immersive Garden (Aug), Terminal Industries / REJOUICE (Sep), Ponpon Mania (Oct), MindMarket (Dec).
- 2025 Site of the Year: the listing extracts show a "SOTY 2025" badge next to Lando Norris / OFF+BRAND, and next to Messenger by abeto. Lando Norris is the likely winner, but the extracts leave this ambiguous.

| # | Site | URL | Award | Kind |
|---|---|---|---|---|
| 1 | Lando Norris | https://landonorris.com | SOTY 2025 badge (OFF+BRAND) | Athlete brand plus store |
| 2 | Siena Film Foundation | https://siena.film | SOTM Mar 2025 | Cultural: film producer catalogue |
| 3 | Shopify Editions Winter '26, "The Renaissance Edition" | https://www.shopify.com/editions/winter2026 | SOTM Feb 2026 | Product release site |
| 4 | Terminal Industries | https://terminal-industries.com | SOTM Sep 2025 | B2B product (yard logistics software) |
| 5 | Lama Lama | https://lamalama.com | SOTM Jul 2026 | Studio (Amsterdam agency) |

- I captured Dropbox Brand (https://brand.dropbox.com, SOTM Feb 2025) but did not use it. Its home page is one pinned screen: a sentence, then a scroll that tiles into an eight-colour bento of section links. There is almost no story to analyse.

**Captures** are in `/home/user/design-soul/research_notes/soul-v2/captures/`.
- Every site has the standard set from capture.js.
- All five are scroll-driven, so the standard full-page shots are mostly blank. I therefore took stepped viewport screenshots, `awwwards-<site>-sNN.png`:
  - 6 wheel-ticks of 150px per step for most sites;
  - 20 ticks per step for Shopify, whose page is 54,129px tall.
- `awwwards-lando-end1/2.png` and `awwwards-terminal-end1/2.png` show the page endings.
- `awwwards-siena-menu.png` shows Siena's menu; Siena needs a click on ENTER before anything appears.
- All measurements below are **estimates read from 1440×900 screenshots** unless I say otherwise.

---

## 1. Lando Norris (landonorris.com)

**One-line idea:** the driver's face is a canvas that his helmets are painted onto: the person and the helmet livery are one surface, and the site keeps swapping between them.

**Theme system**
- **Helmet livery "blob" pattern (lime/black squiggle).** It appears in:
  - the hero, where helmet fragments are painted onto the face as you move;
  - the jacket he wears in the hero, on-track and footer images;
  - the helmet hall of fame, with 16+ helmets;
  - the footer helmet.
  - About 6 distinct sections carry it.
- **Topographic contour lines** as a faint ground texture. They appear behind the hero, the gallery, the store and the footer: 4 sections.
- **Handwritten signature in electric lime.** It is drawn across the "message from Lando" screen, sits small under each gallery quote (3 counted) and crowns the footer: about 5 times.
- **Two-face type pairing.** The same line mixes a light high-contrast serif in lime with a heavy condensed grotesk in cream. This happens in the logo, the manifesto ("REDEFINING LIMITS, FIGHTING FOR WINS…"), "ON TRACK / OFF TRACK", "HELMETS / HALL OF FAME", "WORLD DRIVERS' CHAMPION" and "ALWAYS BRINGING THE FIGHT". That is 6 headings, the whole heading system.
- **Notched "tab" panels.** A panel edge rises into a tab with rounded shoulders. It appears on the next-race widget, the helmet grid cells, the store section top and the footer panel: about 4 places.

**Gestalt**
- First screen: 3 boxes (STORE button, menu button, NEXT RACE widget). Second screen: about 1 (the framed portrait behind the signature).
- Groups are made by placement on an open field, not by enclosure. The gallery is scattered photos at different sizes, held together only by a shared ground.
- Figure and ground are strongly separated: a cut-out face on an off-white topographic ground.
- Eye order on the first screen:
  1. the face, which is centred, takes about 45% of the screen and looks straight at you;
  2. the lime STORE button, the only saturated colour;
  3. the LANDO NORRIS lockup at top left.

**Negative space**
- About 35% of the first screen is empty, all of it on the sides of the face. The ground there is not plain: it carries faint camouflage shapes and contour lines.
- Manifesto screen: about 55% empty, a dark olive field around a centred type block.
- Pinned sections give a huge gap between sections, roughly 2–3 viewports of scroll per scene; within a scene the gap is small. The ratio between and within sections is very high, about 10:1 in scroll distance.
- Mostly symmetric: centred face, centred manifesto, centred footer. The gallery is deliberately scattered off-centre.
- Dense on purpose: the helmet hall of fame (16 cells in two screens) and the store collage.

**Scale and type**
- 2 typefaces (a light Didone-ish serif and a heavy condensed grotesk), plus the signature as drawn line art.
- First screen: lockup about 36px against the smallest labels about 8px, roughly 4.5:1. The manifesto screen runs about 60px caps against 8px labels, about 7:1.
- The manifesto block is about 70% of viewport width. No large headline sits in the first screen: the face is the headline.
- Type used as image:
  - the signature;
  - the stretched, outlined "AT HOME / GP WEEKEND" marquee behind the signature;
  - "ON" scrawled in lime script over "TRACK".

**Colour**
- 3 hues do work: electric lime (about #D4FF00), dark olive (about #2A2D22) and off-white (#F6F5F0).
- Dark olive or near-black covers about 55% of the scroll length; off-white about 35%.
- Lime appears on:
  - the STORE button, on every screen (sticky);
  - the serif words in each heading;
  - the signature;
  - helmets;
  - CTAs;
  - the footer frame, which floods lime around the panel.
- It is never a background except the footer surround. That is about 1 to 3 lime touches per screen.

**Story arc**
1. Hero: face, with helmet pieces forming on it as you move. Light, image.
2. "Message from Lando": a big lime signature draws over a framed portrait, with a moving outlined marquee behind. Dark, type and image. *First tempo change: light to dark.*
3. Manifesto in mixed serif/grotesk. Dark, pure type.
4. Gallery of drifting photos with short quotes and signatures. The ground fades from dark olive through grey to off-white *while you scroll* (continuous ground change). Open.
5. ON TRACK / OFF TRACK split chooser, with helmet on the left and face on the right. Light.
6. Helmets Hall of Fame: a full-bleed photo of him holding the helmet, then a dense black grid of 16+ helmets. Dark, dense. **Climax** (densest, most product).
7. Store: "World Drivers' Champion" collection collage. Light, dense.
8. Footer: a dark olive panel inside a lime frame. Helmet on his body again, the signature again, "ALWAYS BRINGING THE FIGHT", nav, sponsors.

Ending callback: the footer restages the hero, a body in the patterned jacket with the head replaced by the helmet, and repeats the signature. There is a clear beginning, turn and ending.

**Transitions**
- Pinned scrolls with scenes that swap in place (hero, signature).
- One continuous ground-colour cross-fade (gallery, dark to light).
- A full-bleed photo bridging into the helmet grid.
- A tab-notched panel rising for the footer.
- Almost no hard cuts.

**Imagery**
- Studio cut-out portraits of the same jacket and face.
- 3D or rendered helmets on black.
- Documentary race-weekend photos, some desaturated toward the ground colour.
- Consistent: every image is either him or his helmet.

**The human mark:**
- The next-race widget reads "No items found." in the off-season (an honest state left in).
- More deliberately, the signature is drawn live, at huge scale, across his own face.

**What an AI would have done instead**
- A full-bleed race photo with "LANDO NORRIS" in huge white grotesk, a "Shop now" button, then stat cards (wins, podiums), a news grid and a footer.
- The real one refuses the stat cards and the photo hero. It chooses one subject (face and helmet), one surface pattern, one accent, and lets scroll pacing do the work.

---

## 2. Siena Film Foundation (siena.film)

**One-line idea:** a cinema lobby. You buy a ticket (ENTER), then the films roll past one at a time like trailers.

**Theme system**
- **Ticket-stub shape.** It has perforated dividers, punched round notches at the corners and a stub section. It is used for:
  - the ENTER button;
  - the sticky "now showing" nav (film title / category / year / runtime);
  - the menu panel;
  - the EXPLORE button on every film.
  - That is 4 component types, repeated 9 times (once per film).
- **Rounded film-still cards with heavy vignette and grain.** One per film: 9 films (Savoy, Moon in the 12th House, Taboo, Kafka's Last Trial, My Project X, Ana Maxim, Outsider Freud, By Any Means, The Housewife).
- **Fixed title composition per film:** year and festival plus laurel top left; huge white wide grotesk title at left centre; credit "table" of rules below; three five-star press quotes stacked in the right column. 9 repeats.
- **Letter-scramble motion.** Titles break into duplicated letters as they enter; the text extract shows "S S A A V V O O Y Y".
- **Film grain overlay** on the whole site.

**Gestalt**
- Entry screen: 1 box (ENTER).
- First film screen: 3 (ticket nav, the film card itself, EXPLORE), plus the onboarding tooltip card ("Hold and drag to navigate", "Scroll to unlock the immersive film experience").
- Groups are made by a fixed position grid on each card: same slots on every card, so similarity across films does the grouping.
- Figure and ground: film still as ground, cream/white type as figure. The ground is busy, so legibility relies on the vignette.
- Eye order:
  1. the huge title (OUTSIDER FREUD), white, about 70px, left-centre;
  2. the figure in the still;
  3. the press quotes on the right.

**Negative space**
- Entry screen: about 85% empty (a black field with a centred logo and one button). This is the largest empty region. It works as a curtain.
- Film screens: almost no flat empty space, but the vignette makes about 30% of each frame dark and quiet.
- Space between films is a sliver of black (about 40px) plus the next card peeking in. Within a card the quiet areas are large, so the ratio inverts: between is small, within is large.
- The title is held on the left and the quotes on the right, so the layout is deliberately asymmetric.
- Dense on purpose: the credits "table", whose rows overlap one another in a deliberately cramped way.

**Scale and type**
- About 4 typefaces:
  - a custom condensed display with Art Nouveau notches for the SIENA wordmark;
  - a wide geometric grotesk for titles and quotes;
  - a spaced small serif for press names ("THE JERUSALEM POST");
  - a spaced sans for labels.
- Ratio: title about 70px against labels about 8px, roughly 9:1. On the entry screen the wordmark is about 190px tall against the 10px "ENTER", about 19:1.
- Wordmark width about 34% of the viewport on entry. The film title is about 25% of width.
- Type as image: the SIENA wordmark (about 500px wide).

**Colour**
- 2 hues do work: warm black and cream (about #F5F1E6). The film stills bring warm amber, red and teal.
- Black/dark covers about 70% of the screen; cream about 10% (the ticket UI).
- No UI accent colour at all. The cream ticket is the accent, shown on every screen.

**Story arc**
1. Curtain: black, wordmark, ENTER. Empty, type.
2. Film 1 (By Any Means) with motion-blurred transition stills. Dark, image.
3. Films 2 to 9: same layout, each a full card. Dark, image.
4. Footer/menu: WORK / ABOUT / CONTACT in the ticket panel.

- Honest verdict: after the curtain it is a **stack of equal sections**, a catalogue.
- The only turn is the curtain-to-film cut.
- My stepped capture got stuck on Outsider Freud (the scroll is wheel-gated and snaps), so the later films come from the DOM text, not images.

**Transitions**
- A hard cut from curtain to film.
- Between films: motion-blurred, smeared frames, like a projector advancing.
- The sticky ticket nav updates its title as the shared element.

**Imagery**
- Real film stills, graded warm, with grain and vignette.
- Consistent treatment; the grading unifies films shot by different people.

**The human mark:** every control is a ticket stub with punched notches, down to the ENTER button. Someone decided the whole UI is box-office stationery.

**What an AI would have done instead**
- A hero video with "Stories that matter", a 3-column grid of film posters, an About section and a newsletter form.
- The real one shows one film at a time at full screen, with press quotes as the main copy. It gives up the grid and uses an object metaphor (the ticket) for every control.
- It costs usability: an onboarding tooltip is needed to explain the scroll.

---

## 3. Shopify Editions Winter '26, "The Renaissance Edition"

**One-line idea:** a product changelog set as an illuminated book. Twelve chapters, each opened by a Renaissance painting in which the figures hold today's commerce objects.

**Theme system**
- **Painting collages with anachronistic props.** Examples:
  - flying figures with a pink coffee cup, shopping bag and skateboard;
  - a masked Sidekick figure at a laptop;
  - a Madonna holding a phone with a purple Shop cap;
  - a classical arcade with a POS terminal.
  - About 9 chapter openers captured, out of 12 chapters.
- **Swash italic initial plus serif line.** Examples: *I*nsights, *D*esigns, *C*omplexity, *T*ake your wholesale, *M*odern financial, *G*row your sales. That is 6 or more counted, one per sub-feature heading.
- **Persistent table of contents with Roman numerals I to XII.** It sits in the first-screen frame, then stays pinned at bottom left on every screen with the current chapter in bold: about 18 of 18 frames.
- **Giant grotesk chapter word over the painting** ("Sidekick", "Marketing", "Operations", "Shop app"). 4 or more captured, 12 by structure.
- **A hot pink/purple prop** in each painting (cup, bag, wheels, mask, cap, pink candles). It is the only saturated accent and appears in about 6 of 9 openers.

**Gestalt**
- First screen:
  - 1 box (a thin-ruled frame holding title and contents);
  - the nav pill;
  - "Start for free".
- Feature pages: product UI screenshots are the boxes, about 1 to 3 per screen.
- Groups are made by alignment to a strong left text column plus whitespace. There are no card borders on editorial text.
- Clear figure/ground on the feature pages (beige paper, black text, UI as figure). On openers the painting is ground and the giant word is figure.
- Eye order on the first screen:
  1. the two pointing hands meeting at the framed title (the Creation-of-Adam gesture aims the eye at the title);
  2. "The Ren*ai*ssance Edition" with "ai" set in italic;
  3. the pink bag and skateboard at the edges.

**Negative space**
- First screen: about 10% truly empty (the painting fills it), though the sky works as quiet space.
- Feature screens: about 50–60% empty beige, with the largest empty region to the right of the text column.
- Between chapters: a full-viewport painting, so section breaks are huge. Within a chapter, features are separated by about 150–250px. Ratio about 4:1.
- Deliberately off-centre on feature pages: text starts at about 20% of the width, UI sits right.
- Dense on purpose: the per-chapter "also new" lists (two columns of small feature names) and the Developer chapter.

**Scale and type**
- 3 typefaces: a neo-grotesk (Haas-like) for chapters and UI, a text serif for leads, and a swash display italic. The product UI adds Shopify's own sans.
- First screen: title about 28px against Roman numerals about 10px, about 3:1. It is quiet on purpose.
- Chapter screens: "Sidekick" about 110px against 10px labels, about 11:1. That word is about 25% of viewport width; "Operations" about 20%.
- Type as image: "Ren*ai*ssance", with the AI pun carried in the italic face.

**Colour**
- Feature pages: 2 working hues, warm grey-beige (about #DCDBD0) and black.
- The paintings bring a full old-master palette.
- The accent is hot pink/magenta, almost always inside the paintings, not in the UI.
- About 60% of scroll is beige paper, 25% painting, 15% black.

**Story arc**
1. Black void with fine geometric construction lines and a ruled frame with the title. Dark, type, very sparse.
2. Cover: painting fills the frame; contents I to XII inside it. Image.
3. Chapter I opener: Sidekick, giant word over painting. *Tempo change.*
4. A torn-paper edge reveals beige feature pages: swash heading, serif lead, product UI. Light, open.
5. The pattern repeats for chapters II to XII: opener painting, then beige features, then a dense "also new" list.
6. Ends in Developer (code UI, dense).

- It is a magazine: a strong opening and a regular rhythm, but no climax or ending callback that I saw.
- The cover's contents list persists to the end, which is a structural callback rather than a narrative one.

**Transitions**
- Torn-paper edges between opener and features (seen at the Sidekick boundary).
- Pinned paintings that the beige page slides over.
- The pinned contents list is the shared element across all 12 chapters.

**Imagery**
- Composited old-master style paintings with modern props. They look generated or retouched, a mix of AI image work and compositing.
- Product UI screenshots.
- Both are treated consistently: paintings always full-bleed, UI always on beige with a soft shadow.

**The human mark:**
- The two pointing fingers stop just short of each other on either side of the title frame.
- "Ren*ai*ssance" sets the pun in one italic.

**What an AI would have done instead**
- A dark gradient hero ("150+ product updates") with a features grid of 12 icon cards, each linking to UI screenshots.
- The real one uses a book structure (contents, numbered chapters, chapter plates) and one image genre for 12 different topics. It holds UI screenshots to a single paper colour.

---

## 4. Terminal Industries (terminal-industries.com)

**One-line idea:** a truck crossing a cinematic dusk turns into a wireframe digital twin of the yard. The real world becomes the system's view of it.

**Theme system**
- **Wireframe/point-cloud 3D yard** (trucks, gates, bays with labels such as "ASSET DETECTED ✓" and "AMERICAN FREIGHT"). It appears in:
  - hero part 2;
  - the grid floor;
  - the YOS feature section (a pinned right panel through 4 features);
  - the platform section.
  - About 4 sections.
- **Notched or chamfered panel corners**, a rounded tab cut into an edge:
  - bottom of the dark hero;
  - top-right of the savings calculator card;
  - the feature panel;
  - the testimonial photo top;
  - the footer curves.
  - About 5.
- **Lime accent (#B6FF00-ish).** It appears on the EXPLORE PRODUCT button (sticky), the highlighted word in the hero line, the calculator's "your yard saves" and the logo mark: about 4 kinds of use.
- **Spaced monospace caps** for buttons and labels ("REQUEST DEMO", "01 FAST START", "TAKE CHARGE OF YOUR YARD"): on every screen.
- **Grid lines** as a background on the white sections (logo wall, calculator).

**Gestalt**
- First screen: 4 boxes (the nav bar plus its 3 buttons). Second screen: 0 to 1.
- The middle section is ordinary SaaS: 3 cards with images and buttons, then a 2-panel calculator. That makes about 6 boxes in two screens there.
- Figure/ground is clear in the hero: a silhouetted truck on a sunset sky over a black ground.
- Eye order:
  1. the truck silhouette, which spans about 93% of the width on the horizon line;
  2. the headlight glow at right;
  3. the lime EXPLORE PRODUCT button.

**Negative space**
- First screen: about 60% empty (sky and black ground). The black lower half is the largest region; it is the stage the 3D yard later rises into.
- Between sections: about 200–300px plus pinned stretches. Within: 40–60px. Ratio about 5:1.
- Symmetric: centred headlines throughout, except the features section, which is split left text / right pinned 3D.
- Dense on purpose: the logo wall (about 24 logos in two rows) and the calculator.

**Scale and type**
- 2 typefaces: a neo-grotesk (Aeonik/Suisse-like) and a monospace for labels.
- Hero headline about 64px against mono labels about 10px, roughly 6:1. The headline block is about 50% of viewport width.
- No type used as image.

**Colour**
- 3 hues: black/deep green-black (#06221F in the CTA and footer), white or light grey, and lime. Sunset orange appears only in the hero photo.
- About 50% of scroll is dark, 50% white.
- Lime appears about 1 to 2 times per screen; always on the sticky nav button.

**Story arc**
1. Dusk photo, truck silhouette. Dark, image, cinematic.
2. The truck dissolves into a wireframe 3D yard, with the line "AI-native technology that turns the space between your gate and your dock…". Dark, 3D.
3. Grid floor, ending in a notch. Dark. *Hard tempo change: a notched cut to white.*
4. Customer logo wall. White, dense.
5. "Fix one yard problem today": 3 cards. White, boxed.
6. Savings calculator. White plus a dark-green card.
7. "Introducing the Terminal Yard Operating System": a pinned 3D panel at right while 4 benefits scroll at left. **Climax** (the 3D returns, explained).
8. Platform carousel (Gate / Yard / Dock). Grey cards.
9. Investors and backers. White.
10. Testimonial over a night truck photo. Dark.
11. "…today." CTA plus footer. Deep green.

- Ending callback: the truck photo returns in the testimonial.
- There is an arc, but the middle (sections 4 to 6) is a generic SaaS sag where the idea disappears.

**Transitions**
- Pinned scroll from photo to wireframe (shared element: the truck).
- A notched cut from dark to white.
- A pinned side panel in the features section.
- A notched photo top into the dark ending.

**Imagery**
- Photography: a dusk truck, aerial yards on the cards, a night truck.
- Custom wireframe 3D.
- The aerial card photos are stock-feeling and do not match the cinematic grade, so consistency is mixed.

**The human mark:** the hero headline lights up word by word in lime as it scrolls ("between your gate an…"), and the truck's headlight beam spills across the black ground. Both are lighting decisions, not layout ones.

**What an AI would have done instead**
- The middle of this page is what an AI would have done: three feature cards, a logo wall and an ROI calculator.
- The first two screens and the pinned features section are what lifted it. One real photo turning into the system's own view of the same scene, a lime that only marks "the system", and notched corners borrowed from the 3D UI.

---

## 5. Lama Lama (lamalama.com)

**One-line idea:** the agency site behaves like a broadcast control room: a loading counter, a live clock, scanline video, and a self-narrating nav that captions each section.

**Theme system**
- **The captioning nav pill.** The centre label changes per section: "NICE ENTRANCE", "PROOF WE WEREN'T ON HOLIDAY", "OUR PARTY TRICKS", "STILL ON SPEAKING TERMS", "THE GOOD HUMANS", "PRESS THIS, CHANGE YOUR YEAR". That is 6 or more captions.
- **Monospace caps in brackets.** Examples: "[ FEATURED WORK ]", "( + )", "[ BRANDING ]", "[ 11 : 28 : 27 ]". On every screen.
- **Scanline/pixel/dot-matrix texture.** It appears in:
  - the pixelated scanline face in the hero;
  - the dotted ground on "What we do";
  - the dot-matrix portrait behind the services;
  - the pixel logo mark.
  - About 4 places.
- **A right-hand "dock" stack** that accumulates as you scroll: GET IN TOUCH, then THIS IS US (video), then PITCHDECK, then OUR AWWWARDS TALK. It is present on 10 of 14 frames and grows from 2 to 4 items.
- **Bottom status bar** (20+ digital freaks / Amsterdam based / live clock with a red dot / social links). It appears in the hero and the footer.

**Gestalt**
- First screen: about 3 boxes (nav pill, dock cards, status bar rule).
- Second screen: the work list, made of rows separated by hairlines. Each row is a name, tag chips (2 per row) and a strip of image tiles; 2 rows visible, and the tags add about 4 small boxes.
- Groups are made by hairline rows plus alignment to fixed columns (name / tags / (+) / images).
- Figure/ground: weak in the hero (a blurry face behind white caps that nearly vanish on the light grey ground). It is strong afterwards: cream type on charcoal.
- Eye order:
  1. the scanline face, which is huge and centred;
  2. the headline "A CREATIVE DIGITAL AGENCY THAT GOES ALL IN OR NOT AT ALL." at bottom left;
  3. the dock with its red video thumbnail at top right.

**Negative space**
- Hero: about 30% empty. Later screens: about 50% empty charcoal, with the largest empty region to the right of the left-hung text blocks.
- Between sections: about 250px plus a texture change. Within: 30–60px. Ratio about 5:1.
- Deliberately off-centre: text is hung on the left 50%, the right is reserved for the dock and images. The intro paragraph opens with a large indent ("        We partner with brands…").
- Dense on purpose: the services list (3 columns of about 10 items) and the client logo strip.

**Scale and type**
- 2 typefaces: a neo-grotesk (Haas-like, used in heavy caps and regular text) and a monospace.
- Hero: about 64px caps against 9px mono, about 7:1. "WHAT WE DO." is about 85px against 9px, about 9:1. The headline is about 50% of viewport width.
- No type used as image, apart from the pixel logo.

**Colour**
- 2 hues do work: charcoal (#1E1E1E) and cream (#F3EFE6), plus light grey in the hero.
- About 85% of the page is charcoal.
- Accent: only the red recording dot in the clock and red tones in the dock video. About 1 per screen. Client images supply all other colour.

**Story arc**
1. Black loader, with a percentage counting up for about 5 seconds.
2. Hero: scanline face video on pale grey, caps headline, status bar. Light, image.
3. Hard cut to charcoal: indented intro paragraph, then the featured-work list (Moov, Gardeners, Neurons Lab, Voor Rookvrij, Prazeres United, Home, Ajax). Dark, dense rows. *Tempo change.*
4. "WHAT WE DO." on a dotted ground: services in 3 columns. Dark, texture.
5. Clients logo strip ("still on speaking terms").
6. "We're a crew…": a photo collage of the office and people. Dark, image.
7. Culture paragraph, then "BRIEF US SOMETHING." CTA with a phone chip, then a footer with the same status bar as the hero.

- Ending callback: the status bar (clock, Amsterdam, social) repeats from the hero.
- The arc is modest: a loud opening, then a steady studio-site stack.

**Transitions**
- A hard cut from light hero to charcoal.
- Texture changes mark sections (flat, then dotted, then dot-matrix).
- The dock and caption nav are the persistent shared elements that make scrolling feel like one broadcast.

**Imagery**
- A treated video portrait with scanlines and pixelation.
- Client work thumbnails (varied, their own colour).
- Candid office photos.
- The studio's own treatment is consistent (monochrome, texture); client work is deliberately left as is.

**The human mark:**
- The nav caption "PROOF WE WEREN'T ON HOLIDAY" over the work list.
- "TLDR; we do a lot. Just give us a call:" next to a phone number chip with a face on it.

**What an AI would have done instead**
- A dark hero with "We build digital experiences", a 2×3 case-study card grid with hover zoom, a services accordion and a big footer CTA.
- The real one swaps cards for hairline rows with image strips. It speaks through the nav caption and keeps a running status bar with a live clock.
- The site is good, not singular. Its type and colour are the 2025 studio default (grotesk plus mono, charcoal plus cream). The voice and the dock are what separate it.

---

# Cross-site findings

## What all five share, lens by lens

1. **One named idea that can be stated as a metaphor (5/5).**
   - face = helmet canvas;
   - cinema ticket;
   - illuminated book;
   - real world becomes the digital twin;
   - broadcast control room.
   - Each metaphor reaches into the smallest UI: Siena's ENTER button is a ticket, Shopify's nav is a contents page, Lama Lama's nav is a caption.
2. **A signature shape that recurs 4 to 9 times (5/5).**
   - Lando: notched tab;
   - Siena: ticket notch;
   - Shopify: ruled frame plus swash initial;
   - Terminal: chamfer notch;
   - Lama Lama: bracketed mono label.
   - Three of five (Lando, Siena, Terminal) use a **cut or notched panel corner**. In 2025–26 this is close to a house style of award winners.
3. **A persistent element that carries the page through scroll (5/5):**
   - Lando: lime STORE button and signature;
   - Siena: the ticket nav showing the current film;
   - Shopify: the pinned I–XII contents;
   - Terminal: the lime EXPLORE button;
   - Lama Lama: the caption nav and the growing dock.
4. **Very few hues (5/5).**
   - 2 to 3 working hues each.
   - Exactly one saturated accent per site, and it is rationed to 1 to 3 touches per screen: lime (Lando, Terminal), hot pink (Shopify, only inside images), red dot (Lama Lama), none (Siena, which uses cream as accent).
   - Imagery supplies all other colour.
5. **Few typefaces, set at big contrast (5/5).**
   - 2 to 4 families.
   - Largest-to-smallest ratio on a key screen of 7:1 to 19:1. Tiny spaced labels (8–10px caps or mono) sit against very large display type on 5/5.
6. **Dark ground dominates (4/5).**
   - Lando 55%, Siena 70%, Terminal 50%, Lama Lama 85%. Shopify is the exception at 60% beige paper.
   - 3/5 open dark; 2/5 open light and cut to dark by the second screen.
7. **Pinned or scroll-driven scenes instead of plain flow (5/5).** Every one of them broke the standard full-page screenshot. Pacing is set by scroll distance, not by stacked blocks.
8. **Few boxes in the first two screens (5/5).**
   - About 3 to 6 bordered or filled boxes each.
   - Grouping is by placement on a field, alignment to columns, or hairline rows, not cards.
   - The exception is Terminal's middle, which is exactly where it looks like any SaaS site.
9. **The ending calls back to the opening (4/5):**
   - Lando: helmet on body plus signature;
   - Terminal: truck photo;
   - Lama Lama: status bar and clock;
   - Shopify: the persistent contents only.
   - Siena has no ending beyond the menu.
10. **One image genre, consistently treated (5/5):**
    - one subject photographed two ways (Lando);
    - graded film stills (Siena);
    - old-master composites (Shopify);
    - photo plus wireframe (Terminal);
    - monochrome textured video (Lama Lama).

## Where they differ and still work (style, not principle)

- **Light vs dark opening.**
  - Lando and Shopify-cover open full of image.
  - Siena and Shopify-mobile open on an almost empty black curtain.
  - Terminal opens on a photo.
  - Lama Lama opens with a loader.
  - The principle is a deliberate first image, whatever its brightness.
- **Symmetry.**
  - Lando, Terminal and Siena-entry are centred.
  - Shopify, Lama Lama and Siena-films hang text left.
  - Both work, provided one axis is held per scene.
- **Story vs catalogue.**
  - Lando and Terminal have real arcs with a climax.
  - Shopify and Siena are deliberately serial (book chapters, film reel). They compensate with a persistent index (contents, ticket nav), which tells you where you are in the series.
- **Who makes the imagery.**
  - Real photography (Lando, Siena, Terminal).
  - Generated or composited paintings (Shopify).
  - Treated video (Lama Lama).
  - Imagery source is not the principle; treatment consistency is.
- **Accent placement.**
  - Lando and Terminal put the accent in UI (buttons).
  - Shopify puts it only inside the pictures.
  - Siena has none.
- **Density.** Lando's helmet grid and Terminal's logo wall are dense on purpose. Siena has no dense passage beyond the credits rows. Density is a tempo tool, not a requirement.

## Honest notes

- **Terminal's middle third** (3 cards, calculator, carousel) is a default SaaS template. The award is earned by the first two screens and the pinned 3D section.
- **Siena** trades usability for atmosphere:
  - a click-to-enter gate;
  - a wheel-gated scroll that needs an onboarding tooltip;
  - stepped capture stalled on one film;
  - credits rows that overlap to the edge of legibility.
- **Lama Lama** uses the most common studio look of the period: grotesk plus mono, charcoal plus cream, brackets. Its distinction is voice (captions) and the dock, not form.
- **Every site** relies on heavy JS and scroll hijacking. Two needed a loader or gate before showing content, and full-page captures of all five were mostly blank. A design agent should borrow the ideas, not the dependency on scroll hijacking.

## Ten rules a design agent could follow (each testable on a render)

1. **Name the metaphor and apply it to one control.** At least one standard UI element (button, nav, label) must visibly take the site's metaphor shape. Test: point to it in the first screen.
2. **One signature shape, 4 or more recurrences.** Choose one non-default shape (a notched corner, a stub, a ruled frame, a bracketed label). Test: count it on the full page; it must appear in at least 4 separate sections.
3. **One accent, rationed.** At most 1 saturated accent hue. Test: it covers ≤ 5% of any screen and appears 1 to 3 times per viewport.
4. **2 to 3 working hues in total**, with imagery supplying the rest. Test: sample the UI (not photos); 3 or fewer distinct hue families.
5. **Type contrast of at least 7:1 on the key screen.** Test: largest display size divided by smallest label size on the hero or first statement screen ≥ 7. Use no more than 3 families, plus an optional script or drawn mark.
6. **No more than 6 boxes in the first two screens.** Group with space, alignment and hairlines instead. Test: count bordered or filled containers in screens 1 and 2.
7. **A persistent locator.** One element stays on screen through the scroll and updates to say where you are (chapter, film, section caption). Test: it is visible on ≥ 80% of stepped screenshots and its content changes at least 3 times.
8. **A tempo change by the second screen.** The ground colour or density must change clearly between screen 1 and screen 3 (light to dark, image to type). Test: compare the mean luminance of screen 1 and screen 3; the difference is ≥ 40%, or the dominant content switches between image and type.
9. **A dense passage on purpose.** At least one section is visibly denser than the rest (a grid, a list, a logo wall) and sits in the second half. Test: find the screen with the most separate items; it should not be in the first 25% of the page.
10. **The ending quotes the opening.** The last screen reuses a specific element from the first (the same image subject, mark, bar or line). Test: put screen 1 and the last screen side by side; name the shared element.

## Numbers (estimates from 1440×900 screenshots)

| Measure | Lando Norris | Siena Film | Shopify Renaissance | Terminal | Lama Lama |
|---|---|---|---|---|---|
| Award | SOTY 2025 (badge) | SOTM Mar 2025 | SOTM Feb 2026 | SOTM Sep 2025 | SOTM Jul 2026 |
| Page height (px, scrollHeight) | 2,700 (pinned) | 900 (virtual scroll) | 54,129 | 15,734 | 13,577* |
| Empty share, first screen | ~35% | ~85% (curtain) | ~10% (cover) / ~55% (features) | ~60% | ~30% |
| Boxes in first two screens | 4 | 4 (+tooltip) | 3 | 4 / ~6 in middle | ~7 (incl. tags) |
| Typefaces | 2 + signature | ~4 | 3 | 2 | 2 |
| Max:min type ratio, key screen | ~7:1 | ~9:1 (19:1 entry) | ~11:1 | ~6:1 | ~9:1 |
| Headline width / viewport | ~70% (manifesto) | ~34% (wordmark) | ~25% ("Sidekick") | ~50% | ~50% |
| Working hues | 3 | 2 | 2 (+painting) | 3 | 2 |
| Dominant colour share | dark olive ~55% | black ~70% | beige ~60% | dark ~50% | charcoal ~85% |
| Accent / touches per screen | lime / 1–3 | none (cream) | pink, in images / ~1 | lime / 1–2 | red dot / ~1 |
| Signature-shape recurrences | notched tab ~4; pattern ~6 | ticket ×4 types, ×9 films | contents on 18/18 frames; swash ≥6 | notch ~5 | bracket labels on every screen; caption ×6 |
| Persistent locator | STORE button | ticket "now showing" | I–XII contents | EXPLORE button + nav | caption nav + dock |
| Between:within section spacing | ~10:1 (scroll) | inverted (small gaps) | ~4:1 | ~5:1 | ~5:1 |
| Arc | beginning / turn / climax / callback | curtain then catalogue | book: cover + 12 equal chapters | arc with SaaS sag; callback | loud open, steady stack, callback |
| Ending callback | yes (helmet + signature) | no | partial (contents) | yes (truck photo) | yes (status bar) |
| Loader / gate before content | no | yes (ENTER) | no | no | yes (~5s %) |

\*Terminal and Lama Lama heights: the step logs printed scrollHeight in an order I could not tie to each site with certainty. Read 13,577 and 15,734 as "about 14–16k" for both.
