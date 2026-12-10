# Gestalt and visual perception in web page composition

Research note for the Design Soul rewrite. Tags: **[read]** means I read the source page. **[summary]** means I saw only a search snippet or abstract summary. Numbers marked *proposed* are my own calibration, built on the cited findings. No source gives them. Arnheim, Wertheimer and Lupton are cited through the people who quote them, because I could not reach the books.

## 1. The one idea under all of it

Perception sorts a page into figures and ground and into groups before anyone reads a word. It does this from **relations**, not from absolute values. Kubovy, Holcombe and Wagemans measured grouping in dot lattices and found that grouping strength is "a decreasing exponential function of the relative distance" between elements, f(v) = e^(−α(v/a − 1)). Here a is the shortest gap and v is the competing gap. The effect holds "under transformations of scale". In practice, a 16px gap means nothing alone; what reads as grouping is the 16px gap next to a 48px gap. [read] (https://lirias.kuleuven.be/retrieve/93542, Cognitive Psychology 35, 1998). Kubovy and van den Berg (2008) later found that proximity and similarity add together in log-odds [summary] (https://uva.theopenscholar.com/michael-kubovy/publications/lawfulness-grouping-proximity-0). Cues stack, so a designer can use two weak cues where one loud one would otherwise be needed.

Andy Rutledge says the principles tell you "when and why to use line delineation, background shading … or when and why to group things in an enclosure (or not)". He adds that designers without them "go 'fishing' on design gallery sites, being relegated to cliché motifs" [read] (https://andyrutledge.com/gestalt-principles-1-figure-ground-relationship.html). That describes an AI default page.

Tuch et al. found that visual complexity and prototypicality already shape aesthetic ratings at 17–50 ms, and that low complexity was preferred [summary] (https://research.google/pubs/pub38315/). In Reinecke et al. (450 sites, 548 raters), appeal fell as complexity rose; low-complexity sites were "similarly liked" to medium ones. The best single proxy for complexity was the **number of separate regions** found by a space-based decomposition (r = .50), not the number of quadtree leaves (r = .28) [read] (https://kgajos.seas.harvard.edu/papers/reinecke13aesthetics.pdf).

## 2. The principles, operationally

| Principle | One sentence | How a skilled designer uses it on a web page | AI default mistake | Check |
|---|---|---|---|---|
| Proximity | Near things read as one group; far things as separate. | Group with gap tiers, not boxes; a heading sits closer to its own text than to the block above. NN/g: proximity "can overpower competing visual cues such as similarity of color or shape" [read] (https://www.nngroup.com/articles/gestalt-proximity/). | One spacing token everywhere, so nothing groups. | Between ÷ within gap ≥ 2; ≥ 3 gap tiers (*proposed*). |
| Common region | Things inside one boundary or fill read as a group. | Use it only where space cannot do the job: heterogeneous items, dense dashboards. NN/g: "using whitespace alone to create clear groupings reduces the visual complexity"; borders "added in an abundance of caution … can result in busy, cluttered designs" [read] (https://www.nngroup.com/articles/common-region/). | Every group in a bordered, shadowed card. | Boxed groups ≤ 1/3 (*proposed*). |
| Similarity | Things that share colour, shape or size read as related, even when far apart. | One role, one look; one accent for the one primary action. NN/g: same-colour buttons "will be perceived as sharing the same level of importance"; similarity is weaker than proximity but "the most resilient" [read] (https://www.nngroup.com/articles/gestalt-similarity/). | Accent sprayed on icons, eyebrows, borders and buttons. | 1–3 accent-hue regions on the first screen. |
| Uniform connectedness | Elements joined by a line or one continuous fill read as one unit, and this is the strongest grouping cue. | Join a sequence with a real line; run one colour field under a headline and its image. Bradley calls it "the strongest" cue [read]; Palmer and Rock (1994) found that it beats proximity and similarity [summary] (https://scilit.com/publications/26957082e5cb9a28c09c6e8812822f49). | Dividers between every item. | Every visible rule joins related items; none duplicates a gap. |
| Continuity | The eye follows lines and curves and keeps going in their direction. | A shared left edge, a strong axis, or a diagonal that carries the eye from the headline to the action. | Independent centred stacks. | ≥ 3 major blocks share one edge or axis. |
| Closure | The eye completes incomplete shapes when enough is given. | Crop images off the edge; let alignment imply a frame. | Closes everything with full borders. | Fully enclosed rectangles per screen ≤ 4 (*proposed*). |
| Figure / ground | Every region reads as either object or background; the smaller, convex, symmetric or lower region tends to read as figure. | Set one stable figure per screen. Shape the empty ground on purpose (Bradley: "Don't let space be a byproduct of your positive elements") [read] (https://www.smashingmagazine.com/2014/05/design-principles-space-figure-ground-relationship/). Vecera et al. (2002) found "lower region" is a figure cue [summary] (https://www.apa.org/monitor/jun02/figurethis). | Ground is leftover margin; boxes on grey become the figure, content becomes noise. | Blurred: exactly one primary figure; largest empty region is a shape, not padding. |
| Prägnanz | People read a scene as the simplest form that fits it. | Build the page from a few large, simple shapes; a well-defined object "will communicate more quickly than a detailed object with a hard to recognize contour" (Bradley) [read]. | Many small equal pieces. | Render check 1 (mass count). |
| Symmetry | Symmetric forms read as one stable figure; they also read as static. | Use symmetry for one formal moment; balance asymmetrically elsewhere. Bradley: symmetry is "static and sometimes regarded as boring", and symmetric forms make "passive space because the negative space is equal all around" [read] (https://www.smashingmagazine.com/2015/06/design-principles-compositional-balance-symmetry-asymmetry/). | Every section a centred stack. | Mirror-symmetric sections ≤ 50% (*proposed*). |
| Focal point | An element that differs from everything around it captures attention. | A focal point needs a field of sameness to stand out from (Bradley: focal points "can't be seen without the presence of similarity among other elements") [read]. | Every block gets an icon or badge; no quiet field. | 1–2 pattern-breakers per screen. |
| Past experience | Learned conventions shape reading. | Keep conventions for controls; spend novelty on composition. Bradley: the "weakest" principle [read]. | Generic composition, novel controls. | Controls identifiable on the blurred render. |

## 3. Visual weight, balance and dominance

**Weight.** Bradley, following Arnheim, says size, warm colour, value contrast, texture, regular shape, intrinsic interest, density, height on the page, distance from the centre and **isolation** all add weight. An object in white space "will seem heavier because of the space around it" [read] (https://www.smashingmagazine.com/2014/12/design-principles-visual-weight-direction/). Arnheim's "structural skeleton" makes the optical centre (just above the geometric centre), the corners and the diagonals into magnets [read, via Bradley]. Seminar slides on Arnheim add that balance "does not require symmetry" [read] (https://people.csail.mit.edu/fredo/ArtAndScienceOfDepiction/OtherTalks/balance.pdf).

**Evidence on balance.** McManus et al. tested Arnheim using the centre of mass of images. In art photographs it sat closer to a horizontal, vertical or diagonal axis than in control images. But stricter paired tests "showed no support for the Arnheim-Ross theory" [read, abstract] (https://pmc.ncbi.nlm.nih.gov/articles/PMC3485801). So use balance as a craft heuristic, not a law. Ngo, Teo and Byrne formalised 14 layout measures. Balance is equal weight left and right and top and bottom. Simplicity is achieved by "minimising the alignment points", computed as 3/(n_vertical_alignments + n_horizontal_alignments + n_objects). Unity is helped by "leaving less space between elements … than the space left at the margins" [read] (https://www.mi.sanu.ac.rs/vismath/ngo/index.html). The simplicity measure is the source for the "number of edges" check.

**Dominance.** Bradley: "You can't emphasize everything … Everything is louder, but still nothing is heard." He sets three levels: dominant (usually one element), sub-dominant (focal points) and subordinate (body). The levels should be "distinct levels, not a continuum". Co-dominance "will compete for attention" [read] (https://www.smashingmagazine.com/2015/02/design-principles-dominance-focal-points-hierarchy/). NN/g gives these limits: no more than 3 type sizes and 3 contrast variations, a maximum of 2 big elements, and 2 primary plus 2 secondary colours. Its "Let it breathe" rule: "An element that has more space around it will … receive more attention" [read] (https://www.nngroup.com/articles/visual-hierarchy-ux-definition/).

**The AI failure.** The hero, three feature cards, a stats row and a CTA band carry about the same weight. That is Bradley's "mosaic balance": "uniform emphasis … visual noise at first glance."

## 4. Reading paths: what F, Z and Gutenberg really say

- **F-pattern.** NN/g found it in 2006 and again in 2017, on desktop and mobile. It is "the default pattern when there are no strong cues to attract the eyes", and it is "bad for users and businesses". The other observed patterns are layer-cake (headings only), spotted, marking, bypassing and commitment [read] (https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/). The F is a symptom of missing hierarchy, not a layout to aim for.
- **Gutenberg and Z.** Bradley: the Gutenberg diagram describes "evenly distributed, homogenous information … As soon as you create a visual hierarchy the diagram no longer applies". There is "little empirical evidence" for the claims about reading rhythm. He replaces all three with a "pattern of focal points": the eye goes to the dominant element first, then follows the weights and directional cues [read] (https://vanseodesign.com/web-design/3-design-layouts/).
- **Cards and eye paths.** In NN/g eyetracking, a flexible card layout "does not clearly indicate a hierarchy", so the user looks "back and forth in a semirandom pattern". Cards are "less scannable than lists" and work best for heterogeneous collections [read] (https://www.nngroup.com/articles/cards-component/).

## 5. Grouping by space, not by boxes

The NN/g common-region article is the clearest guidance [read]. Ask "Can I communicate this grouping by simply adding or removing whitespace?" Borders are "unnecessary visual elements". Full-width bands with contrasting fills create "false floors", which "may prevent users from scrolling down the page because they think they've hit the end". Refactoring UI says the same: too many borders make a design "feel busy and cluttered". Instead, try "a box shadow, using contrasting background colors, or simply adding more space between elements" [read] (https://refactoringui.com/). Secondary summaries of the book give its spacing rule as "more space around a group than within it" and call equal spacing the most common "ambiguous spacing" trap [summary] (https://skillsmp.com/skills/gnurio-refactoring-ui-plugin-skills-04-apply-consistent-spacing-skill-md).

Bradley warns against **trapped space**: you waste space "by trapping it inside elements … and not allowing it to connect to other space" [read] (space article). A card grid traps space in many small rectangles. Open ground with tiered gaps gives one connected field that can act as a shape.

Procedure for a section:
1. Remove every border and fill.
2. Set three gap tiers, for example 8 / 24 / 96 px, a ratio of at least 3 between adjacent tiers (*proposed*). Use the smallest within a unit (label and value), the middle between units, and the largest between sections.
3. Restore a container only if the blurred render still groups wrongly, or if the items are heterogeneous.

## 6. Alignment and the number of edges

Each distinct left edge is an alignment point. Ngo's simplicity measure falls as alignment points increase [read]. Tullis and Bonsiepe measured layout complexity by "counting the number of different rows or columns … used as starting positions" (quoted in Ngo) [read]. A strong page has few edges that many elements share. Text, image and button hang from 2–3 verticals. The AI default multiplies edges: centred text, card padding, icons offsetting text.

## 7. Ambiguity and anomaly used on purpose

- **Reversible figure/ground.** Bradley names three relationships: stable, reversible ("tension … leading to a dynamic design") and ambiguous [read]. Rutledge: designers can "'confuse' the layout in creative ways", but "this sort of thing can be overdone" [read]. On the web: headline letterforms cut out of an image; a colour field that is ground in one section and figure in the next; text overlapping an image edge. Use it once, at the cover or the turn of the story, and keep the content legible.
- **Anomaly (isolation effect).** An item that differs from a uniform field is noticed and remembered better. The effect is relative and cancels out when several elements are emphasised [summary] (https://en.wikipedia.org/wiki/Von_Restorff_effect). Bradley's own examples: centred, symmetric sites where the two calls to action are the only elements that "break the symmetry, calling extra attention to themselves" [read] (balance article). **To break a principle you must first establish it hard.** One element off the grid only reads as intentional if everything else is on it.

## 8. Why the AI default page fails, in perceptual terms

The five habits feed each other. Equal gaps give a between/within ratio of 1, which the Kubovy model predicts is ambiguous. Grouping then has to be signalled with cards. Cards (common region) override proximity, add clutter, make every block an equal figure and create false floors. Three equal columns add similarity of size, which means equal importance, plus static translational symmetry. Centred stacks add passive space and many edges. The result is mosaic balance with no dominant mass, and the eye falls back on the F-pattern. In NN/g's account, users fall back on the F-pattern when there are "no strong cues".

## Twelve rules for the skill

1. **Group with space first.** Before you add any border, fill or shadow, try to express the grouping with gap tiers. Add a container only for heterogeneous items or when the blurred render still groups wrongly.
2. **Use three gap tiers with a ratio of at least 3 between neighbours** (for example 8 / 24 / 96 px). Keep every heading closer to its own content than to the block above it.
3. **Give each screen one dominant mass.** Its blurred weight should be at least twice that of the next mass. Use three levels of emphasis at most: dominant, focal and body.
4. **Hang the layout on 2–3 vertical edges.** Every block aligns to one of them. Each extra left edge needs a reason.
5. **Treat empty space as a shape.** Concentrate it into one or two large, asymmetric fields per screen. Do not spread it as equal padding around everything.
6. **Do not centre a whole page by default.** Allow at most one symmetric, centred moment per page. Balance everything else asymmetrically against a counterweight.
7. **Never repeat equal siblings when the content has a hierarchy.** If three items differ in importance, give them different sizes or positions. Use a row of identical cards only for true collections of peers.
8. **Reserve the accent for meaning.** One accent hue marks one role, the primary action or the single highlight. It must not decorate icons, borders and eyebrows as well.
9. **Make exactly one or two deliberate anomalies per screen** that break the established grid, scale or colour. Establish the rule they break first.
10. **Connect what belongs together with continuity**: a shared edge, an axis, a line or one continuous field. Do not use dividers between items that space already separates.
11. **Let things cross boundaries.** At least one element per page should overlap a band edge, bleed off the viewport or interrupt a field. This activates the ground and prevents false floors.
12. **Design the eye path as a sequence of weights, not as a named pattern.** Write down the intended order (first, second, third). On the blurred render, the masses must be noticed in that order.

## Checks on a render

Run these on a 1440×900 first-screen screenshot and on full-page captures. The thresholds are *proposed* calibrations based on the cited work. Tune them against the fourteen reference sites before treating them as hard gates.

| # | Check | Method | Pass |
|---|---|---|---|
| 1 | Mass count | Gaussian blur σ = 8 px, then Otsu threshold. Count connected components larger than 1% of the viewport. NN/g uses 5, 10 and 20 px radii [read]. | 3–7 masses on the first screen. More than 10 fails (complexity; Reinecke). |
| 2 | Dominance | Weight each mass as area × mean contrast with the page background. | Largest ÷ second-largest ≥ 2. Fail if the top three are within 20% of each other. |
| 3 | Squint order | Blur at 20 px and rank the masses by weight. | The ranking matches the designer's written first, second and third order. |
| 4 | Gap ratio | From the CSS or the DOM boxes: median gap between groups ÷ median gap within groups. | ≥ 2. Fail if they are equal. |
| 5 | Gap tiers | Count the distinct vertical gap values between text blocks, clustering within ±4 px. | ≥ 3 tiers. Fail if 1 value covers more than 70% of gaps. |
| 6 | Boxing | Share of content groups with a visible border, shadow or fill differing from the parent. | ≤ 1/3. Card grids allowed only for heterogeneous collections. |
| 7 | Equal siblings | Rows of 3 or more siblings with equal width (±2%) and equal height. | At most 1 such row per page. |
| 8 | Left edges | Distinct x-positions where text blocks start on the first screen (tolerance 4 px). | ≤ 4. |
| 9 | Centred share | Share of sections with centred text alignment, or a left–right mirror difference of the blurred section below 10%. | ≤ 50% of sections. |
| 10 | Empty share and shape | Pixels in flat regions (local standard deviation below threshold after 8 px blur) as a share of the first screen. Also the largest empty rectangle as a share of all empty area. | Empty share 35–65%. Largest empty rectangle ≥ 30% of the empty area, so the space is concentrated, not spread as padding. |
| 11 | Centre of mass | Darkness- or contrast-weighted centroid of the first screen. | Either on a deliberate axis, or offset with a visible counterweight. Fail if every section's centroid sits within 2% of the centre (all-centred page). |
| 12 | Type scale | Largest ÷ smallest rendered text size on the first screen. | ≥ 3, with no more than 3 sizes in body content (NN/g). |
| 13 | Accent discipline | Regions in the saturated accent hue on the first screen. | 1–3, and every one marks a single role. |
| 14 | Anomaly | Elements that break the dominant grid, scale or colour rule. | 1–2 per screen. 0 means monotone; more than 3 means noise. |
| 15 | False floors | Full-width background changes on the full page. Check whether any element straddles each boundary. | Every band boundary is crossed by content or by a scroll cue, or the band change is a deliberate chapter break. |
| 16 | Clutter | Edge density (Canny edge pixels ÷ total), Rosenholtz-style [summary] (https://dspace.mit.edu/handle/1721.1/37593). | Lower than the AI baseline render of the same content. |
