# Aesthetic fundamentals: what makes a page read as clean and beautiful

Source marks: **[read]** means I read the page text. **[summary]** means I saw only a search snippet or abstract. **[memory]** means the claim comes from my own knowledge and I could not verify it here. Several publisher and PDF hosts (ResearchGate, Harvard DASH, BGU) were blocked or unreachable, so the empirical papers are mostly [summary]. Where a number below is mine and not a source's, I label it a **working threshold**.

## 1. The empirical core (what is actually known)

| Finding | Source | What it means for a page |
|---|---|---|
| Aesthetic pleasure is a function of processing fluency: figural goodness, figure-ground contrast, repetition, symmetry and prototypicality all raise it, through ease of processing. | Reber, Schwarz, Winkielman 2004, abstract, https://api.crossref.org/works/10.1207/s15327957pspr0804_3 **[read]** | Anything that makes the page easier to parse (clear figure on ground, repeated units, symmetry) is felt as beauty. Fluency is a mechanism, so it is testable. |
| Perceptual fluency is helped by visual clarity, contrast and exposure; fluency is read as familiarity, truth, attractiveness. | https://en.wikipedia.org/wiki/Processing_fluency **[read]** | Same. Also warns that fluency yields a bias, not a guarantee of value. |
| 119 real site screenshots varying in visual complexity (VC) and prototypicality (PT), 50/500/1000 ms: VC and PT affect aesthetic ratings within 50 ms; at 17 to 50 ms VC matters more than PT; with longer exposure PT matters as much as VC. Low VC plus high PT was rated most appealing. | Tuch et al. (the Google/Basel study), https://research.google/pubs/the-role-of-visual-complexity-and-prototypicality-regarding-first-impression-of-websites-working-towards-understanding-aesthetic-judgments/ **[read]** | Complexity is judged first, in a glance. Familiarity of layout is judged a beat later. The first impression is a density verdict. |
| Visual appeal ratings at 50 ms correlate highly with ratings at 500 ms. | Lindgaard et al. 2006, abstract via https://tandfonline.com/doi/abs/10.1080/01449290500330448 **[summary]** | A page is judged before any text is read. The squint-level composition is the first impression. |
| Visual complexity matters much more than colourfulness for first-impression appeal; models built from image statistics explain about half the variance; age, gender, education shift the ratings. 450 sites, 548 raters. | Reinecke et al. CHI 2013, https://www.eecs.harvard.edu/~kgajos/papers/2013/reinecke13predicting.shtml **[summary]** | Cut complexity before touching colour. Taste is not universal, so do not claim a single objective optimum. |
| Perceived aesthetics correlated with perceived usability before and after use (r = .59 in the 1997 precursor); post-use usability perception was shaped by system aesthetics, while actual usability did not shape aesthetic perception. | Tractinsky, Katz, Ikar 2000, https://academic.oup.com/iwc/article-abstract/13/2/127/898608 **[summary]** | "What is beautiful is usable": looks buy trust before function is tested. |
| Attractive products are perceived as more usable and users forgive minor problems, but not large ones. Large hero imagery delighted a participant on first view and annoyed on second. | NN/G, https://www.nngroup.com/articles/aesthetic-usability-effect/ **[read]** | Beauty buys tolerance, not rescue. Decoration that costs time on repeat visits turns negative. |
| Computed complexity and clutter metrics can explain up to about 51% of aesthetic ratings. | Miniukovich and De Angeli 2014, via search summary of https://iris.unitn.it/handle/11572/101632 **[summary]** | Clean is partly measurable. About half the variance is unmeasured: that is where soul lives. |
| Fechner's 1860s rectangle experiment: 76% of choices fell on ratios 1.50, 1.62 and 1.75. Later work (Godkewitsch 1974) found the preference an artifact of the range shown; McManus 1980 found moderate support. No documentation shows Leonardo used it in the Mona Lisa. | Livio, https://plus.maths.org/content/golden-ratio-and-aesthetics **[read]** | The golden ratio is a weak, contested preference. It is not a law. |

## 2. What "clean" means in measurable terms

Clean is low perceived visual complexity with high figure-ground clarity. The empirical evidence says complexity is read at 17 to 50 ms, so the measures below are about what a squint sees, not what a close read finds.

| Dimension | Clean | Cluttered | Working threshold |
|---|---|---|---|
| Alignment edges (distinct left x-positions of text and blocks) | few | many | 4 or fewer distinct left edges in the main content flow at one breakpoint |
| Type sizes | few, related by ratio | many near-equal | 4 to 6 sizes in the whole page. NN/G: a pleasing design generally uses no more than 3 sizes per view **[read]** (https://www.nngroup.com/articles/principles-visual-design/) |
| Colours | one neutral family, one accent | rainbow | 1 hue plus neutrals, at most 2 hues |
| Spacing | drawn from a scale | arbitrary | all gaps are multiples of one base unit; at most 6 to 8 distinct values |
| Figure-ground | one clear figure per region | competing figures | blurred, the page resolves to 3 to 5 masses |
| Competing emphasis | one focal point per screen | many | exactly one element in the strongest contrast class per viewport |
| Borders, shadows, fills | rare | everywhere | fewer than 3 treatments of separation in use |

Where clean becomes sterile: when low complexity is reached by removing difference rather than by organising it. Signs: every section has the same width, same centre alignment, same card size; one type size jump; no element with surprise in scale, crop, value or position; the blurred render looks like evenly spaced identical bands. Sterile pages score high on fluency and zero on memorability. Fluency explains why they are pleasant, not why they are loved.

## 3. The classical principles, in operational form

For each: definition, application, default AI mistake, check.

### Unity and variety
- **What**: all parts obey one rule (a type, a shape language, a spacing unit, a colour logic), while variety lives in a few controlled axes.
- **Apply**: choose one constraint, such as one corner radius or none, one stroke weight, one grid, one accent, and let variety come from scale and position only.
- **AI default**: variety by adding (new card styles, new icons, new gradients) so unity breaks, or unity by repetition so variety dies.
- **Check**: list every distinct value of radius, shadow, border, font-size, colour from the CSS. Pass: radius values at most 2, shadows at most 2, colours at most 8 including neutrals. And a squint check that at least one section differs dramatically in scale or value from its neighbours.

### Hierarchy
- **What**: the eye is guided to elements in the order of intended importance (NN/G definition **[read]**, https://www.nngroup.com/articles/visual-hierarchy-ux-definition/). Tools named there: colour and contrast (value and saturation, not hue), scale, grouping by proximity and common regions. NN/G also recommends the squint test.
- **Apply**: make levels differ by a clear step. Rank the elements per screen, give rank 1 a big margin over rank 2.
- **AI default**: five elements at 90% of each other's emphasis; bold plus larger plus coloured stacked on one label.
- **Check**: blur to 8 px; the first-glance item must be the intended one, and the second must be distinct. Ratio of largest to body type at least 3 on hero screens (working threshold).

### Contrast (size, weight, value, colour, texture, density)
- **What**: difference creates emphasis; emphasis needs difference on one dominant axis, not all.
- **Apply**: pick the axis per level: size for the headline, value for the CTA, density for the transition between dense and airy sections.
- **AI default**: uniform mid-contrast everywhere (grey-on-white, 400 weight, 16 to 24 px), so nothing advances.
- **Check**: convert to greyscale; the luminance histogram should have real dark and real light mass. Pass: body text contrast at least 7:1 on hero text, and the page contains at least one region with a visibly different value or density from the rest.

### Balance
- **What**: visual weight (size, darkness, saturation, isolation) distributed so the composition feels stable. Symmetric is calm and formal; asymmetric is dynamic and must be counterweighted (a small dark mass can balance a large pale one).
- **AI default**: everything centred, or left text plus a right image of equal weight in every section.
- **Check**: blur to 8 px, compute the centre of mass of darkness; it should sit near the vertical axis for symmetric pages, or be offset deliberately and offset by a counterweight on the other side. Pass: at least one section that is asymmetric by design, not by accident.

### Proportion and scale
- **What**: sizes stand in a few repeated ratios, so the eye perceives a system.
- **Apply**: use a modular scale (1.25 minor third for dense UI, 1.333 or 1.5 for editorial, 1.618 only if you accept large steps) and a spacing scale on a base unit (4 or 8 px). Source for the claim that proportion can be done by scale: [memory] (Bringhurst, Tim Brown's modular scale).
- **Golden ratio, honestly**: the evidence for a preference is weak and contested (Livio **[read]**). Use it as one ratio among several, never as a justification. Any consistent ratio gives the systematic feel that fluency research rewards.
- **AI default**: arbitrary px values (14, 18, 22, 28, 36, 52); or a rigid ratio applied to everything including spacing.
- **Check**: extract all font-size values and compute adjacent ratios; pass if the ratios are within 10% of one constant. Spacing values: all multiples of one unit.

### Rhythm and repetition
- **What**: repeated intervals and units create expectation; a break in the pattern becomes the accent.
- **Apply**: keep section padding from a small set (for example 96, 160 px) and alternate dense and airy; place one deliberate break.
- **AI default**: identical section padding everywhere (monotone), or the break placed at random.
- **Check**: measure vertical gaps between sections. Pass: two to three distinct rhythm values and at least one gap at least 1.5 times the median.

### Colour harmony
- **What**: palettes work through value structure (the arrangement of lights and darks) before hue. Fluency research lists figure-ground contrast as a driver **[read]** (Reber). Colourfulness matters less than complexity **[summary]** (Reinecke).
- **60-30-10**: a useful default for dominant, secondary, accent area. Its limits: it says nothing about value, so a 60-30-10 palette of three mid-tones still fails; it treats area as the only measure when weight and saturation matter; and strong pages break it (near-monochrome with a 1% accent, or a full-bleed saturated field at 90%). Treat as a sanity check [memory].
- **AI default**: a purple-blue gradient, evenly saturated accents, grey cards.
- **Check**: greyscale conversion must keep hierarchy; count hues (pass: at most 2 plus neutrals); accent coverage under 10% of the first screen unless the page is deliberately a colour field.

### Typography
- **Measure**: 45 to 90 characters per line, or 2 to 3 alphabets **[read]** (Butterick, https://practicaltypography.com/line-length.html). Butterick calls insufficient attention to line length the major flaw of many responsive layouts.
- **Leading**: 120 to 145% of point size; 110% too tight, 170% too loose **[read]** (https://practicaltypography.com/line-spacing.html).
- **Size**: on the web body text works at 15 to 25 px **[read]** (https://practicaltypography.com/point-size.html). Set body text first: font, size, spacing, line length determine how the page looks **[read]** (https://practicaltypography.com/body-text.html).
- **One family used well**: one family with real contrast of size and weight beats two families at similar emphasis. Pair by contrast (serif display with sans text, or a single superfamily), never by near-similarity. Vignelli: structure and consistency come from the relationship between grid, typefaces, text and illustration, not from the face itself, per the Canon's own wording **[summary]** (https://www.rit.edu/vignellicenter/sites/rit.edu.vignellicenter/files/documents/The%20Vignelli%20Canon.pdf).
- **AI default**: Inter at one weight, 16 px, line-height 1.5 everywhere, paragraphs 1,000 px wide; headings only slightly larger.
- **Check**: computed measure of every paragraph (characters per line from a render, pass 45 to 90 for body); line-height ratio 1.2 to 1.45 (display text may go to 1.0 to 1.1); largest-to-body ratio at least 3 on the first screen; font families at most 2.

### Grids
- **What**: a grid is a system of alignment edges; Müller-Brockmann and Vignelli used rigid grids to make variety legible [memory]. Baseline grids hold vertical rhythm; column grids hold horizontal edges.
- **Breaking the grid**: effective when the grid is felt first. One element crossing the margin, bleeding to the edge, or overlapping reads as an event only if everything else aligns. Break at most once or twice per page, on the element that carries the idea.
- **AI default**: a 12-column grid used as 3 equal cards; or no recognisable grid, with each section aligned to a different invented width.
- **Check**: list distinct left edges and right edges of blocks at the desktop width. Pass: content left edges at most 4; at least one deliberate element off-grid and at most 3.

### Restraint (Rams, "less but better")
- **What**: Rams' tenth principle: "concentrates on the essential aspects, and the products are not burdened with non-essentials"; the third says only well-executed objects can be beautiful; the eighth says nothing may be arbitrary or left to chance **[read]** (https://www.vitsoe.com/gb/about/good-design). Rams also calls good design unobtrusive: neutral and restrained, to leave room for the user **[read]**.
- **Reading for web**: restraint is subtraction down to the idea, not removal of character. Every element should be answerable to the question "what does this do for the idea?"
- **AI default**: restraint as blandness (white page, one centred column) or the reverse, a feature list of decorative effects.
- **Check**: remove each decorative element in turn; if the squint read is unchanged and the idea is unchanged, delete it. Pass: no element is removable without loss.

### Finish and optical adjustment
- **What**: the last 10%: optical alignment of icons and glyphs, equal visual (not mathematical) gaps, consistent baselines, heading letter-spacing tightened as size rises, widows and orphans handled, text-wrap balance for headings, image edges matching radii.
- **AI default**: mathematically centred icons that look off; ragged headline breaks; different radii nested incorrectly.
- **Check**: crop at 200% on the first-screen headline, buttons, and card edges: any 1 to 2 px misalignment visible between baselines or icon-to-text centre counts as a fail. Pass: heading line breaks leave no last line with a single short word.

## 4. The tension: prototypical versus unique

The evidence is clear: liking rises with low complexity and with prototypicality **[read]** (Tuch). Unique pages depart from the prototype. The research does not say departure is bad: it says a page can lose liking from either too much novelty or too much complexity, and that complexity is judged first (17 to 50 ms), then prototypicality. That ordering gives the procedure that great designers appear to follow (this is my synthesis, not a finding):

1. Be prototypical in structure, so the first glance is fluent: a recognisable navigation, a clear headline, an obvious action, a legible hierarchy, readable text. Keep complexity low.
2. Depart on one or two axes only, and make the departure the single organising idea, not a collection of quirks. Candidate axes: scale (one oversized element), value (a dark section in a light page), type (an expressive display face against a plain text face), space (a very large empty field), crop and position (an element that breaks the column), motion at one moment.
3. Keep everything else conventional. One departure reads as personality; five read as noise (high complexity, the first thing judged).
4. Make the departure reduce complexity where possible: a massive single word, a strong colour field, an extreme crop. Departing by simplifying beats departing by adding.
5. Earn the departure: the unconventional move must carry meaning (the idea of the site), otherwise it is decoration and fails the Rams test.

**Check on a render**: ask for a one-sentence description of what is unusual about the page. Pass: the sentence names one idea (not a list), and removing that idea turns the page into a generic one. Fail: the answer is "nothing", or three unrelated things.

## 5. Twelve rules for the skill

1. Judge the page first at 50 ms: render, blur to 8 px, and describe the masses before reading any text. If you cannot find 3 to 5 masses, simplify.
2. Reduce complexity before adding colour or decoration. Complexity is the strongest measured driver of first-impression appeal.
3. Fix one focal point per viewport and give it a decisive margin (size, value or space) over the second element.
4. Use at most 6 type sizes on the whole page, related by one ratio (within 10%), with the largest at least 3 times body size on the first screen.
5. Set body measure to 45 to 90 characters, leading to 1.2 to 1.45, body size 15 to 25 px; set body text first.
6. Use one type family (or a superfamily) with real weight and size contrast; a second family only for contrast of role.
7. Draw all spacing from one base unit with at most 8 distinct values; keep gaps between groups at least twice the gaps within groups.
8. Limit colour to one hue plus neutrals plus at most one more; ensure the greyscale render still shows the hierarchy; keep accent under 10% of area unless the page is a colour field.
9. Keep distinct left edges in the main flow to 4 or fewer; break the grid at most twice, only on the element that carries the idea.
10. Be prototypical in structure and unusual on one or two axes that serve one idea; name the idea in a sentence.
11. Delete any element whose removal changes neither the squint read nor the idea (Rams: nothing arbitrary, nothing non-essential).
12. Finish: inspect headline, buttons and icons at 200%; correct optical misalignments, headline line breaks and radius mismatches before declaring done.

## 6. Checks on a render

| Check | Procedure | Pass |
|---|---|---|
| Blur masses | Gaussian blur 8 px on the full-page and first-screen screenshots; count dark/light masses | 3 to 5 masses on the first screen; the largest mass is the intended focus |
| Focal point | Blur, ask which item is seen first and second | First is intended; second differs in size or value by a clear margin |
| Greyscale hierarchy | Convert to greyscale, repeat blur test | Same order of attention as in colour |
| Type scale | Extract computed font-size values | At most 6 sizes; adjacent ratios within 10% of one constant; largest/body at least 3 |
| Measure and leading | Characters per line in body paragraphs; computed line-height ratio | 45 to 90 characters; 1.2 to 1.45 |
| Alignment edges | Count distinct left x of text blocks at one width | 4 or fewer, plus at most 3 deliberate exceptions |
| Spacing system | Extract margins, paddings, gaps | All multiples of one unit; at most 8 values; between-group gap at least 2 times within-group gap |
| Palette | Cluster the pixel colours, count hues | At most 2 hues plus neutrals; accent area under 10% unless intended |
| Rhythm | Measure inter-section gaps | 2 to 3 distinct values and one at least 1.5 times median |
| Sterility | Compare section widths, backgrounds, heights across sections | At least one section clearly different in scale or value; not all sections identical bands |
| Departure test | Write one sentence on what is unusual | One idea, and removing it makes the page generic |
| Finish | 200% crops of headline, buttons, icons | No visible 1 to 2 px misalignment; no one-word last lines in headings |

Note for the rewriter: the gestalt, negative-space and story-arc gaps named in the brief are not covered here beyond figure-ground, grouping and rhythm; the fluency literature supports them as mechanisms (figure-ground clarity, repetition, symmetry all raise fluency per Reber), but I found no empirical source that measures emptiness share or arc structure. Any threshold on those is a working threshold to be tuned on rendered samples.
