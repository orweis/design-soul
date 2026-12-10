# Cerbos home page, redesign: fresh eyes, round 1

Frames are the numbered frames of `strip.png` (1 = hero, 13 = footer).

## 1. The idea
Every request goes through one gate, and the page draws that gate: identities on the left, a yellow column with the mascot, actions on the right. Each request gets a green tick or a red cross. It is an idea, not a style: the page is drawn as the decision itself.

## 2. Reach
The idea is visibly at work in:
- **Frame 1:** the hero gate. Three requests, two allowed, the AI agent's transfer stopped at the column's edge.
- **Frame 3:** the same drawing with the gate missing. A dashed empty column labelled "no decision point", four requests, and "went through" after each one. This is the best move on the page.
- **Frames 4–5:** the gate becomes the PDP tile, with Hub above, Synapse on the left and PEP on the right.
- **Frames 5–6:** the use-case list is drawn as requests through a thin yellow segment.
- **Frame 6:** "Inside the gate", the playground.
- **Frame 8:** the decision log. Its rows repeat the hero's requests and settle frame 3's salaries request as DENY.
- **Frame 11:** the closing gate.

Frames whose content could be lifted onto any other site unchanged:
- Frame 2's three-column "For security / engineering / IAM teams" list.
- Frame 9's compliance badge grid.
- Frames 9–10's testimonial run.
- Frame 12's comparison table.

## 3. Figure
- **Squint, first screen:** there are two figures of equal weight, the tall grey column and the headline. The mascot is a small dark spot inside the column and does not lead. The column reads as a block before it reads as a gate.
- **Frame 2:** one figure, the headline. Below it, the code before/after and the persona columns compete.
- **Frame 3:** one figure, the headline, then the empty-gate diagram. Good.
- **Frame 4:** one figure, the "one decision point" headline.
- **Frame 5:** one figure, the yellow PDP tile. The logo clouds either side are busy, but they sit below it.
- **Frame 6:** none dominates. Most of the frame is the left-weighted list with its right half empty, and then the yellow band starts.
- **Frame 7:** one figure, the revoke statement.
- **Frame 8:** one figure, the decision log.
- **Frame 9:** several of equal weight: the badges, the pull quote and the first testimonial.
- **Frame 10:** none. It is a column of equal quotes.
- **Frame 11:** one figure, the closing gate.
- **Frame 12:** one figure, the table.

## 4. Emptiness
- **First screen:** the empty space is scattered. There is a block top-left above "Your IdP says who." (x 0–348, y 120–400), a band right of the request rows, and a strip under the buttons. None of it is one shape. The empty top half of the yellow column is the largest blank area and frames nothing.
- **Quiet frame:** frame 7 (the revoke line alone) is allowed to be quiet, and that is earned.
- **A gap that reads as a failed load:** the use-case list in frames 5–6 occupies the left 55% and leaves the right side completely empty for about 700px.
- **Smaller gaps:** the space after "In production at" before the logos, and the stray yellow tick at x≈435 in that row, read the same way.

## 5. Grouping
- **Boxes where distance would do:**
  - The YAML card in frame 7 is a pale box on a yellow band, and its last line overflows the box.
  - The grey code panel in frame 2 is boxed while its "before" partner is not. The asymmetry may be meant, but the yellow rule between them already separates them.
  - The table rules in frame 12 are fine.
- **Rows of equal items that are not equals:**
  - Six testimonials (frames 9–10) are set as equals. Chuck Hardy's seven-figure audit saving and Edgar Rivera's "we got the foundation set" do not carry the same weight.
  - The three persona columns in frame 2 are equals in form, but their content overlaps: "govern every identity type", "control AI agent access" and "secure AI agents" are near-duplicates.
- **Left edges in the worst frame:** frame 2 has about six (72, 112, 128, 160, 818, and the persona columns at 72/523/973). Frame 5 mixes a centred Hub, a right-aligned Synapse and a left-aligned PEP.

## 6. Tempo
The strip moves for the first eight frames:
- **Turn:** frame 3 to frame 4, from "nothing in the way" to "one decision point".
- **Peak:** frame 8, the decision log, where every earlier request comes back with its answer.

After the peak it sags:
- Frames 9 and 10 are interchangeable runs of quotes.
- Frame 12 is a table placed *after* the closing call to action, so the page climbs again after it has ended.

## 7. The ending
Set side by side, frame 11 answers frame 1 at the same weight. It is the same gate at the same scale, on full yellow, with the headline inverted ("Every identity authorized. Every action governed."). That is a real rhyme.

But frame 12, the comparison table, comes after it. The last thing before the footer is a grey spec table, so the answer becomes a middle section.

The closing gate's content is also weak: "You / You / You" → "Cerbos try / Demo book / Docs read" turns the motif into a menu. The third line also runs along under the tile's bottom edge.

## 8. Pictures
- **Is the product shown?** Yes. The Hub playground screenshot (frame 6), the policy YAML, the `isAllowed` call and the decision log are the thing itself.
- **One hand?** The drawn pictures are by one hand: mono labels, hairline connectors, green tick and red cross, yellow column, mascot tile.
- **Particular or sticker?**
  - The badges (frame 9) and award laurels (frame 10) are stickers.
  - The logo clouds in frame 5 are a sticker wall, though they do show something real.
  - The playground screenshot is small and dense, and its JSON is unreadable at this size. The caption does the work.
- **Text on a busy picture?** None.
- **Generated-image faults?** None.

## 9. The mark of a person
Several details show someone who knows the subject:
- The Go snippet `if agent.Scopes.Has("payments") { // TODO: who is it acting for?`.
- The "MCP client, for alice" and "Service, old token" principals.
- The decision log row `ai-agent for alice · show · database:salaries · DENY`, which settles the request that "went through" in frame 3.
- "Your IdP says who. Your IGA gives roles. Cerbos decides what they do." says what the product does in three short lines.

## 10. Faults
- **Frame 7:** the YAML line `expr: request.resource.attr.public == true` runs out past the right edge of its card.
- **Frame 1/2 boundary:** a stray short yellow tick sits in the "In production at" row, between the label and the logos. It reads as a leftover from the gate column.
- **Frame 11:** the third "You" connector passes along the bottom edge of the mascot tile instead of meeting it like the other two.
- **Hero:** the caption "Three example requests, three answers." breaks into two ragged right-aligned lines.
- **Frame 9:** the pull quote "We don't even think about it anymore. It just works." is repeated word for word in the full quote just below it.
- **Maker's notes, not visitor text:**
  - "The code on this screen is an example."
  - "Decision log, example"
  - "GitHub stars as of 10 December 2026."
  - "Unofficial design concept. Not affiliated with Cerbos."
  - The persistent "example" labels across the hero, frame 3 and frame 8 read as legal hedging.
- **Phone:**
  - The header is one row (logo, Book a call, Menu), and the first screen shows what the page is about.
  - The gate breaks apart. The yellow band with the mascot sits *above* the request rows, and the rows' connectors no longer pass through anything. The drawing that is the idea becomes a banner plus a list.
  - "Your IdP says who…" falls below the buttons, after the caption, out of order.
  - The ebook bar truncates to "authoriz…".

## 11. Seen before
- **Shape:** a left label gutter with a right content column, the editorial grid of many 2025–26 developer-tool sites.
- **Typeface:** a geometric sans (Poppins-like) is everywhere in SaaS.
- **Big move:** the yellow vertical bar with request lines through it is not a template. The empty dashed gate in frame 3 I have not seen done this way.
- **Back half:** the testimonial column, the badge grid and the comparison table are this year's template.

## 12. Against the old page
- **What the old page lost:**
  - The tabbed Security/Engineering/IAM switcher, now flattened into three columns.
  - A visible integrations section with its own heading.
  - The warmth of the round yellow mascot illustrations.
  - The Santa hat on the logo, a seasonal sign that someone tends the site.
  - A cookie banner that covered the hero, which is a loss nobody will miss.
- **Would a regular visitor know where they are?** Yes: same headline, same yellow, same mascot, same nav.
- **Which looks more cared for?** The new page. The old one is a centred pile of rounded cards, gradient washes and pill tags, a stack of the standard kind. The old "Identities → mascot → Actions" diagram was buried in frame 5. The new page made that diagram the hero and carried it down the page.
- **Which would I remember tomorrow?** The new one: the empty "no decision point" column and the decision log.

## Verdict

**Three changes, in order of effect**

1. **End on the gate.**
   - Move the comparison table (frame 12) up to sit directly under the architecture in frames 4–5, as the answer to "one decision point". Set it as two columns with the yellow rule, as now.
   - Frame 11 then becomes the last thing before the footer.
   - Redraw the closing gate as an answer to frame 1, not a menu: rerun the hero's denied request "AI agent → Transfer approve" with its red cross, beside "You → Cerbos try" with a green tick. Put the buttons where the actions land.
   - Fix the third connector so it meets the tile.
2. **Collapse frames 9–10 into one ranked block.**
   - Drop the pull quote that repeats Rob Crowe.
   - Set Chuck Hardy's seven-figure audit line large, as the single figure.
   - Set the other five as a two-column list of short quotes with name and company, no portraits.
   - Put the awards and the AuthZEN line beside the compliance badges in frame 9, so trust is one group, not two.
3. **Keep the gate whole on the phone, and fill the empty halves on desktop.**
   - On mobile, draw the yellow column as a narrow vertical bar *through* the three request rows, the way the use-case list in frame 5 already does, and drop the detached mascot band. Put "Your IdP says who…" above the rows.
   - On desktop, give the use-case list in frames 5–6 a right half: put the "RBAC, ABAC, ReBAC, PBAC / runtime… / cloud…" mono lines there as the gate's outputs, so the frame no longer reads as half-loaded.
   - Remove the stray yellow tick in the logo row, and widen or rewrap the YAML card in frame 7 so no line overflows.

**One thing to protect:** the sequence of frames 1 → 3 → 5 → 8. The gate with allow/deny, then the same drawing with the gate missing and every request "went through", then the gate as the PDP, then the log where those same requests come back with answers. Do not break that thread or restyle the drawing.

**One word:** composed. Idea, space and sequence are present through frame 8. The back half slides toward a stack, which changes 1 and 2 address.

## Scores

| | Score |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 7 |
| Use of empty space | 6 |
| Grouping | 6 |
| Tempo | 6 |
| Ending | 5 |
| Pictures | 7 |
| Finish | 6 |
| Overall | 7 |

**Against the old page:** better. The new page has a single idea drawn and carried through. The old page was a competent pile of cards. It falls short of "much better" because the back half, the buried ending and the broken phone gate give back part of the gain.
