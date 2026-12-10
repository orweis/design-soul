# Negative space as an active element

Each claim is tagged **[read]** (I read the page) or **[summary]** (search snippet only). "Measured here" marks numbers I produced from 1440×900 screenshots with the method under "Checks on a render".

## 1. Vocabulary that matters for checking

**Macro and micro space.** Macro space lies between major elements. Micro space lies between small ones: list items, caption and image, lines, letters [read, Boulton, https://alistapart.com/article/whitespace/]. "Macro-space makes text more inviting. Micro-space makes it more legible" [read, Bradley, https://www.smashingmagazine.com/2014/05/design-principles-space-figure-ground-relationship/].

**Passive and active space.** Passive space is margin and leading that give "breathing room and balance". Active space is "added to a composition to better emphasize or structure information". Boulton singles out one quotation without changing its colour or size. He adds macro space around it and tightens the micro space inside it by setting it bold [read, Boulton]. **The emphasis comes from the space around the element, not from decoration.**

**Figure and ground.** Figure and ground are "mutually exclusive … changing one is impossible without changing the other". Bradley names the failure: you "waste space by trapping it inside elements … and not allowing it to connect to other space" [read, Smashing]. The Tschichold line he quotes, "White space is to be regarded as an active element, not a passive background", is widely repeated, but no source names the book [summary].

- Designer's application: design the shape of the ground. Large connected empty regions read as shapes. Many small leftover gaps read as noise.
- AI default: space is whatever is left between components. It ends up evenly spread, trapped inside cards, and shapeless.
- Check: the consolidation index (Checks).

## 2. Ma and Hara's emptiness

Ma (間) means "gap, space, pause". It is a perceived interval with "as much importance as the rest of an artwork". The classic examples are Tōhaku's Pine Trees screen and the tokonoma, an almost empty alcove that stages one object [read, https://en.wikipedia.org/wiki/Ma_(negative_space)]. Miyazaki: "The time in between my clapping is ma … If you just have constant tension at 80 degrees all the time you just get numb" [read, same]. On a scrolling page, ma is pacing: a pause makes the next burst land.

Kenya Hara (MUJI art director since 2001) separates *simple* from *empty*. An ergonomic German knife handle is simple: it fits one grip. MUJI's octagonal handle is empty: it accepts any grip. "Because it is empty, so there's a possibility to be filled." He also showed a MUJI campaign of one figure on a salt flat: "There's nothing, but there's everything" [read, https://www.bworldonline.com/?p=197066]. His book *White* treats communication as an "empty container" that the viewer fills [read, https://www.lars-mueller-publishers.com/white].

- Application: one small figure in one large field. The empty area is the figure's setting, not missing content.
- AI default: "minimal" comes out as fewer decorations at the same density, so every region still carries something.
- Check (a choice, not a requirement): in the first screen, an empty region of at least 25% of the viewport sits beside a figure of 15% or less.

## 3. Swiss and modernist practice

**Tschichold.** *Die neue Typographie* (1928) "favoured non-centered design". He later called it too extreme and returned to centred book work [read, https://en.wikipedia.org/wiki/Jan_Tschichold]. Treat asymmetry as the tool for dynamic, informational pages and centring as the tool for contemplative moments. Neither should be a default.

**Müller-Brockmann.** Grid fields are separated by "one, two, or more lines of text". Pictures span one to four fields. "The fewer the differences in the size of the illustrations, the quieter the impression created by the design." He wants material "structured with a high degree of tension" [read, https://neugraphic.com/muller-brockmann/muller-brockmann-text2.html]. Read the other way, size difference on a shared grid produces tension that is still ordered.

**Ruder.** Ruder centred his teaching on "the way in which typography activated space". He drew on Okakura's *Book of Tea*, and his work stresses "asymmetry and … counter, shape, and negative space" [read, https://luc.devroye.org/fonts-33887.html].

**Vignelli** [read, *The Vignelli Canon*, https://www.rit.edu/vignellicenter/sites/rit.edu.vignellicenter/files/documents/The%20Vignelli%20Canon.pdf]:
- "I love the play between a very large type size for headlines versus a much smaller type size for the body text, with proper white space in between … it is really the white that makes the black sing."
- "Our first rule is to stick to one or two type sizes at the most."
- "Bad layouts have no space left for breathing – every little space covered by a cacophony of type-sizes, images, and screaming titles."
- "Tight margins establish a tension … Wider margins deflate the tension and bring about a certain level of serenity."

Two settings follow. **Margin width sets the mood** (tight means tense, wide means serene). **Type sizes should be few and far apart.**

## 4. The page canon and the scrolling screen

Van de Graaf's canon on a 2:3 page gives margins of 1/9 and 2/9. The inner, top, outer and bottom margins run 2:3:4:6, and the text block has the page's proportions. Renner warned that the rule "cannot be followed as a doctrine" [read, https://en.wikipedia.org/wiki/Canons_of_page_construction]. What carries over:

1. **Margins are unequal on purpose.** On the web this means left and right insets that clearly differ. Butterick: for asymmetry, "make the difference between the left and right margins at least 1″ to make the asymmetry obvious" [read, https://practicaltypography.com/page-margins.html]. That is 96 px or more on screen. A smaller difference looks like a mistake.
2. **The measure sets the margin.** Use 45–90 characters per line [read, https://practicaltypography.com/line-length.html]. On a 1440 px screen, 65 characters at 18 px is about 600 px. The other 840 px is margin to be placed deliberately. On fear of empty margins Butterick writes: "Sure. Is that a problem?"
3. **The first screen is the only page seen whole.** Compose it with a deliberate margin shape. Further down, the vertical gaps act as margins and should vary on purpose, as the canon's bottom margin exceeds its top.
4. **Correct optically.** Make the bottom margin slightly larger than the top, or the block "can look like it's sagging" [read, Butterick]. A "centred" hero belongs a little above true centre.

## 5. Asymmetry and tension

Off-centre placement with "looking room" directs the eye into the space [read, Boulton]. "A large block of space on the left leads your eye directly to the content" [read, Smashing]. Example: the first screen of Dropbox's brand site puts the headline in the top-left of an 800 px column and leaves the 600 px of column below it empty. Measured here: 78% empty, and the largest single quiet rectangle is 25% of the viewport.

- AI default: one centred axis with symmetric padding. The emptiness has no direction and reads as unused gutter.
- Procedure: choose the axis first. Put the dominant mass on a third, and point something (a gaze, a line of text) into the empty side.
- Check: the x-centroid of content falls outside 0.45–0.55, or the left and right insets differ by at least 96 px.

## 6. Scale contrast

A very large element next to a very small one turns the space between them into hierarchy. Stedelijk's first screen (viewed here) sets a wordmark about 200 px tall above 22 px navigation, about 9:1. Bands of type then fill the width edge to edge. The screen is only 33% empty; the space comes from scale contrast.

- AI default: 6 to 8 type steps at ratios of 1.2–1.33, all in use, so nothing is very big or very small.
- Check: the largest type in the first screen is at least 4× body, with at most 3 sizes visible.

## 7. Density as deliberate contrast

Carbon: "Sections of a UI are allowed to be dense, but the whole page should not be crowded" [read, https://carbondesignsystem.com/elements/spacing/overview/]. Kinfolk (viewed here) alternates open and dense:
1. One magazine cover, about 10% of the screen, in a white field (81% empty, largest quiet rectangle 31%).
2. A dense row of five stories running off the right edge.
3. One small image under a large serif headline.
4. A tinted band with three cards.

PlanetScale's dense logo grid (31 masses) works because it is the page's only wall.

Reinecke et al. (548 participants, 450 sites, 500 ms views) found that "high visual complexity results in the largest decrease in appeal, but websites with low levels of complexity are similarly liked to those with a medium complexity". The number of regions found by space-based decomposition correlated with perceived complexity at r = .50 [read, https://kgajos.seas.harvard.edu/papers/reinecke13aesthetics.pdf]. Over-filling is the costly error.

## 8. Luxury, editorial and museum sites

- "Less whitespace = cheap; more whitespace = luxury." Direct mail crowds its pages on purpose to look down-market [read, Boulton].
- Pracejus, Olsen and O'Guinn (*J. Consumer Research*, 2006) trace white space in ads as a learned sign of "refined taste and upscale qualities". Creative directors and ordinary consumers read it the same way [summary, https://ideas.repec.org/a/oup/jconrs/v33y2006i1p82-90.html; https://www.livescience.com/4057-meaning-white-space.html]. Later work treats it as costly signalling [summary, https://ideas.repec.org/a/eee/ijrema/v30y2013i3p211-218.html].
- "More space entails fewer elements or a rarity of elements. Compare high-end and discount retail stores" [read, Smashing].

Why it works: space is spent attention. Leaving 60% of a screen empty signals no need to sell everything at once. Museums also need the work seen alone, as on a wall. The space need not be white. Loewe's first screen is one full-bleed product shot on a pale studio ground, and Schema's top third is the plain wall in its photograph. In both cases the negative space sits inside the image. A flat-tile detector undercounts this (Loewe scored 66% empty, consolidation 0.11), so the checker must treat low-texture photo regions as ground.

## 9. Hierarchy, grouping, pace and spacing systems

**Proximity.** Things that are near each other group together [read, https://lawsofux.com/law-of-proximity/]. Carbon: "As more space is added between elements, their perceived relationship weakens. Elements that have more spacing around them tend to be perceived as higher in importance." Groups can form "without having to use lines … as a divider" [read, Carbon]. Refactoring UI, as summarised: related items need "more space around them than within them", and you should "start with too much white space" and then remove some [summary, https://github-wiki-see.page/m/KeynesYouDigIt/Knowledge/wiki/Refactoring-UI]. At paragraph scale, put 50–100% of the body size between paragraphs [read, https://practicaltypography.com/space-between-paragraphs.html].

**Systems.** Carbon's scale is 2, 4, 8, 12, 16, 24, 32, 40, 48, 64, 80, 96, 160 px [read]. Every Layout multiplies a 1.5rem base by a ratio: "it is in the strict adherence to whichever ratio you choose that harmony is created" [read, https://every-layout.dev/rudiments/modular-scale/]. It also puts space on the relationship rather than the element (`.stack > * + *`), with large (3rem) and small (0.5rem) stacks nested inside each other [read, https://every-layout.dev/layouts/stack/]. Nesting stacks this way builds in the rule that space between groups is larger than space within them.

**Pace, measured here.** I measured fully quiet horizontal bands of 48 px or more on full-page captures.
- Attio, Oxide, Tailscale and Clerk: gap heights have a coefficient of variation of 0.25–0.37, and the largest gap is at most 1.7× the median. This is a metronome, the stack of equal sections. It is a genre default even on respected sites, and it tells no story.
- A few pages showed a single pause of 8–17× the median, but most were scroll-driven regions that captured blank. Verify any very large gap visually before crediting it.

**Consolidation, measured here.** I measured 28 first screens (loader pages excluded).
- SaaS heroes are 54–72% empty, but their largest empty rectangle covers only 8–14% of the viewport (Tailscale, Attio, Stripe, Notion, Clerk: consolidation 0.14–0.19). The space is spread around a centred stack.
- Pages that read as composed score 0.30–0.42: Dropbox brand 0.32, Kinfolk 0.38, Schema 0.38, Terminal 0.42.

How concentrated the space is separates these pages much better than how much space there is.

**Reading.** Chaparro et al. (2004): text with margins was understood better than text without, was read a little more slowly, and was preferred [summary, https://portfolio.erau.edu/en/publications/reading-online-text-a-comparison-of-four-white-space-layouts/; secondary account read at https://uxmovement.com/content/how-margins-and-line-lengths-affect-readability/]. The common claim that white space raises comprehension 20% has no traceable source. Do not use it [summary, https://www.hurleywrite.com/?p=2053].

## 10. How AI pages fail, and the counter-procedures

| Failure | Symptom | Counter-procedure |
|---|---|---|
| Uniform section padding | Every section `py-24`; gap CV < 0.3 | Give each gap a role: pause (≥ 2.5× median), join (≤ 0.5×), normal. Use at least 3 distinct values. |
| Everything centred | Centroid 0.48–0.52 on every screen | Choose the axis per section. At least one section in three is off-centre, with insets differing by ≥ 96 px. |
| Content fills every column | 3- or 4-up rows to the container edge | Leave a grid column empty in half the sections. Use 7 of 12 columns, not 12. |
| Fear of an empty half | The blank half gets an illustration, stat or badge | Fix the empty region first and protect it. |
| No single large quiet area | Consolidation < 0.2 | One empty rectangle of ≥ 25% of the first screen, touching an edge or the figure. |
| Cards used to fill | Boxes make every group | Remove the box. If the group still reads, keep it removed. One enclosure style per screen. |
| Many close type sizes | 6+ sizes at ratio ~1.25 | ≤ 3 sizes per screen; display ≥ 4× body. |
| Micro space equals macro space | Gap inside a card = gap between cards | Between-group gap ≥ 2× within-group gap. |

**Decide the emptiness before placing anything.**
1. Name the screen's one figure.
2. Write the empty region down as coordinates (for example "columns 8–12, full height").
3. Place the figure against the emptiness, facing into it, with its margin on the empty side at least 2× its other margins.
4. Place small supporting text close to the figure and far from the next group.
5. Fit navigation and calls to action into what remains.

**Give the largest element room.** Clear space of at least half its smaller dimension on two sides, with nothing else inside that zone.

**Take things out.**
1. For each element in the first screen, ask whether the reader needs it before scrolling. Delete or move down every element that fails, until 5 or fewer masses remain at 8 px blur.
2. Remove every border whose group still reads without it.
3. Merge or delete one of any two adjacent sections that share a layout.

## Twelve rules for the skill

1. Before placing content, write down where the first screen's largest empty region is, and leave it empty.
2. Make one contiguous empty rectangle of at least 25% of the first screen, touching a viewport edge or the figure.
3. Keep the first screen to 5 masses or fewer at 8 px blur. Allow one deliberately dense section per page.
4. Make the space between groups at least 2× the space within them, at every level: line < paragraph < block < section.
5. Use at least 3 distinct section gaps, one of them a pause of at least 2.5× the median.
6. Set the dominant mass of at least one screen in three off-centre (centroid outside 0.45–0.55, insets differing by ≥ 96 px).
7. Make display type at least 4× body. Show 3 type sizes or fewer per screen.
8. Leave at least one grid column empty in at least half the sections.
9. Group with space before boxes. Use at most one enclosure style per screen.
10. Keep body text to 45–90 characters per line. Treat the leftover width as composed margin.
11. Alternate dense and open sections. Never place two dense sections, or three equally open ones, in a row.
12. Give the largest element clear space of at least half its smaller dimension on two sides.

## Checks on a render

Method: screenshot at 1440×900 and split it into 24 px tiles. A tile is *quiet* if its luminance standard deviation is below 3 (below 8 on photo-led pages). For masses, blur at 8 px, threshold against the median background, and count components larger than 0.2% of the screen.

| Check | How | Pass |
|---|---|---|
| Empty share, first screen | quiet tiles / all tiles | 0.45–0.85. Lower only for a declared dense opener. |
| Consolidation index | largest quiet rectangle / empty share | ≥ 0.30. 0.14–0.19 is the spread-out default. |
| Largest quiet rectangle | maximal all-quiet rectangle / viewport | ≥ 0.25 |
| Masses at 8 px blur | connected components | ≤ 5 in the first screen; ≤ 12 in any screen |
| Centroid | x-centroid of non-quiet tiles | Outside 0.45–0.55 on at least one screen in three |
| Margin asymmetry (CSS) | left vs right content inset | Difference ≥ 96 px where asymmetry is intended; otherwise 0 |
| Between vs within | gap between sibling groups ÷ largest gap inside a group | ≥ 2.0 at each level |
| Section rhythm | quiet bands ≥ 48 px on the full page | CV ≥ 0.4 and max/median ≥ 2.5, with large gaps verified as real ground |
| Distinct section gaps (CSS) | unique block padding/margin on top-level sections | ≥ 3 |
| Type contrast | largest ÷ body size, first screen | ≥ 4; ≤ 3 sizes visible |
| Empty columns | grid columns with no content, per section | ≥ 1 in at least 50% of sections |
| Enclosures | bordered, shadowed or tinted boxes in the first two screens | ≤ 6, each needed to separate groups |
| Measure | characters per line of body text | 45–90 |
| Alternation | dense (> 8 masses) or open (≤ 4) per section | No two dense in a row; no three equally open in a row |

The thresholds are mine, calibrated on about thirty captures. The sources support the direction of each rule: concentrated space, more space between groups than within, few type sizes far apart, and the high cost of high complexity. They do not support the exact cut-offs, which should be re-tuned against a scored set of renders.
