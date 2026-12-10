# LINGsCARS.com home page: summary (round 3)

Status: one round of fresh eyes run (verdict: composed, just) and revised. Draft captures kept in design-soul-3/draft/.

## Idea

Ling publishes the whole deal openly → the page shouts every number, the small print loudest.

- Shape: the pillar, a round-topped column standing on one thick ink line (the kerb), from Ling's headline-deal slides.
- Behaviour: shout everything equally; in any group the numbers are one size (up-front payment as loud as the monthly).
- Limit: Lilita One and Sofia Sans; Ling's yellow, blue and magenta on paisley, white or ink; no bordered cards, icons, gradients, carousel or logo wall.
- Signal: yellow means money you pay (broken once, at the peak).
- Voice: Ling's, blunt, capitals for the shout. "12 deals. 4 numbers each. One size."

## Story, turn, peak

1. Once you wanted a new car, and every leasing site showed you one big monthly price.
2. Every day the parts that cost you sat in small grey type.
3. Until Ling, leasing from Newcastle since 2005, put the whole deal on the page at full volume.
4. Because of that every deal shows its four numbers at one size, and you pick by the kind Ling rides.
5. Until finally even the small print is shouted.
6. Ever since, you know who you are dealing with, and you can ring her (though she prefers email).

Beats (after revision): headline deal (paisley; the four pillars and Ling in the car stand on an ink bar that holds the search) → three kinds (Ling's cartoons) → 12-deal ledger → silent beat (Ling's own quote on paisley) → TURN and PEAK: hard cut to full-bleed yellow, "We are a credit broker, not a lender." at 128px, the largest type on the page, then the other facts (commission, FCA 721481, company number, address, status) in two columns at 52px, about one and a half screens → FAQ → 51 makes as a wall of names on blue → ending: 0191 460 9444 shouted on paisley, three pillars holding email, WhatsApp and phone, Ling's cartoon (cut from her own tile) standing where the car stood, and an ink bar with reviews and the classic site where the search was.

## Kept, cut, merged

Kept: logo file, paisley, Ling's face in the headline car (cut from her own slide), the three pillars (now the page's shape), the three colours, the cartoon tiles at full size, search in the first screen, phone and WhatsApp top right, all 12 deals with every number, the FAQ in the owner's words, all 51 makes, the full legal text.
Cut or merged: carousel → one headline deal; "Why Choose" merged (strap line heads the FAQ, North East line into the wall); logo wall → names; Feefo badge → Feefo and Trustpilot links (no rating number readable to carry).

## Pictures

All real, none generated: dealer car shots, Ling's cartoon tiles, logo, BVRLA mark, Ling-on-rocket-truck cut from her electric-deals tile (flat yellow keyed out), and the BYD headline car with Ling's face cut from the owner's slide (pillar keyed out, see-through glass darkened; nothing added or redrawn).

## Builder

Hallmark 2.0.0, custom route (stamp in after3/style.css). Lint after revision: 1 FAIL, 0 REFLEX, 3 WARN (same FAIL). FAIL 58 (428 words on the FAQ screen, counting collapsed answers) overridden: the owner's answers are carried verbatim. WARN 23 (accent 5.8% of viewport), WARN 58 (1,516 page words; 13-word hero line) accepted: the ledger and legal text are data. WARN F17 (FAQ heading in a 510px column) accepted.

## Fresh eyes

Round 1 verdict: composed (just). Their three changes:
1. Make the deal the hero's figure, not the form.
2. Fold the yellow small print into one screen, and cut the contact arches to their content.
3. Fix the deal table and break its run.
Thing to protect: the broker line at the largest size.

What changed:
1. Done in full. The pillars are cut to their content and the business price sits inside the £222 pillar. The car stands inside the band. The search is now the ink bar the deal stands on, not a white card; the Keep list was updated first. On the phone, the form comes right after the numbers, the business price is inside the pillar, and there is a Menu button.
2. Done. The broker line stays the largest type on the page (118px → 128px). The other five facts sit in two columns with space and no rules. The explaining captions are gone, from the wall and from the ledger. The ending has three contact pillars at content height, and the reviews moved to the bar.
3. Done in part. The up-front column is wider, the gap after the table is gone, and the run is broken into two groups: in stock (4) and special offers (8).

Declined:
- Cutting to 8 deals: every live offer is on the Keep list.
- Removing the second Skoda Kamiq: on the captured live page it is a different deal (DSG automatic, £244 a month, £2,923 initial, its own cap id and link).
- Chipping all four numbers: the chips are colour, and yellow means money, so only the two money figures carry them. All four numbers are already one size.

The price date stays, written for visitors: "These are the prices on 10 December 2026; deals change, so check the price on the deal itself."

Not addressed: the old paisley is still dimmed for readability, maker logos are still names, and the Feefo badge is still a link.

## Not checked

- Prices, terms and makes are as read on 10 December 2026 and will change; the page says that date.
- The finder form's GET parameters are not the live site's real query format; it submits to the all-deals page.
- Contrast of white text over dimmed paisley (hero sub-line, ending line) relies on a text shadow; not measured.
- Screen reader and full keyboard pass not run; focus styles are written, only inspected in code.
- "9 months up front" on the headline deal is shown as months, as the slide gives it; no pound figure invented.
- Ling's quotations are from museum.lingscars.com (the classic site): hers, but years old.
