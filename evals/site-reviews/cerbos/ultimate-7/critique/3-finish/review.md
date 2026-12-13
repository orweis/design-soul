# Finish pass: Cerbos home page

Captures read: frames 01 to 09 at 1440 wide, full.png, fold.png, mobile.png (first phone screen only; there is no mobile-full.png, so the phone below the hero is unchecked).

## Faults, frame by frame

**Frame 01 (hero)**
- 01, bottom right: the example card's bottom edge (about y 855) almost touches the cream sawtooth (y 865), which looks like a near-miss. Lift the card 24 px or let it clearly overlap the teeth.
- 01, header right: the desktop nav has no button, so "Book a demo" is plain text, while the phone header has a solid "Try Cerbos" button. Give both headers the same primary action.

**Frame 02 (logos, check 1, start of check 2)**
- 02, right, y 650: the caption "Example: five services, five answers, one missing." runs underneath the tilted dark `agent-tools / query.ts` card. Its first word and the middle are struck through by the card's bottom edge. Move the caption 32 px down, below the card's lowest corner.
- 02, logo strip: the row stops at x 1212 while the margin runs to 1376, so the right 160 px is empty. Either spread the logos across the full measure or right-align the last one to 1376.
- 02, logo strip: the logos are not balanced. The VW roundel is about three times the visual weight of the others, Utility Warehouse is tiny and in faint pink with low contrast, and some logos are in colour while others are mono. Normalize them to one optical height and one treatment (all mono ink).
- 02, code snippets: the monospace font draws `==` and `!=` as ligatures (a triple bar and a ≠ sign), so JS `==` reads as `===`/`≡`. Turn off ligatures in the code font (`font-variant-ligatures: none`).
- 02, right column: the snippet stack starts at x 843, but the check-2 paragraph below starts at x 955. Two right-column edges sit in the same screen. Put them on one column line.

**Frame 03 (policy file and decision table)**
- 03, right table: the yellow "agent view DENY" row extends 8 px left of the rule and text column (x 947 against 955) but ends flush on the right. Either make the bleed symmetric or remove it. (Frame 06 does it the other way; see below.)
- 03, type sizes: about seven sizes in one screen. There are two different code sizes (the YAML at about 20 px and the JS call at about 14 px), plus 13 px labels, 14 px annotations, 17 px body, 20 px bold verdicts and the 64 px head. Make both code blocks one size and merge the annotation and label sizes.
- 03, "Example" labels, "no rule matches" and "Example: worked from the policy, not run." are at or under 13 px in mid-grey. Raise them to 13 px minimum at 4.5:1 or darker.

**Frame 04 (architecture diagram)**
- 04, arrow labels "PEP SDK asks" and "PEP enforces" are about 10 to 11 px, under the 13 px floor. Raise them to 13 px.
- 04, integration logos: Keycloak and the AWS Cognito mark are washed-out grey or violet next to full-colour Kong, Gravitee and Kubernetes. The last two marks (a rabbit, a paperclip) have no name, so a visitor cannot tell what they are. Use one treatment for every logo and add names or a tooltip-free wordmark.
- 04, centre: the sawtooth spine below "Cerbos Synapse" runs down between the two lists and stops in mid-air at y 725, about 100 px above the next band. End it on the lists' last line, or carry it into the band edge.
- 04, centre top: the small up-arrow between Hub and the dog tile is half hidden behind the Hub box (x 705 to 735, y 120). Show the whole arrowhead or drop it.

**Frame 05 (one second)**
- 05, mark field: the last row stops at x 310 after the yellow mark and leaves the rest of the row empty. Because of the counting idea this is defensible, but it reads as an unfinished row. Either end the field on a full row with the yellow mark in place, or add a short label "1 of 3,858" by the yellow mark so the stop reads as deliberate.
- 05, "This one did not get past." uses tracking so tight that the word spaces nearly close up ("did not get"). Loosen it to about −0.02 em.
- 05/06, Steve High quote: the quote has a hyphen where a dash belongs ("Cerbos - you can call it"). Use an en or em dash.

**Frame 06 (decision log)**
- 06, log table: in the highlighted ai-agent row, "09:41:07.218" sits flush against the yellow bar's left edge with no inset, while in frame 03 the highlight bleeds outside the text. Pick one rule, either 8 px inner padding or an 8 px bleed on both sides, and use it in both tables.
- 06, "Example decision log" caption is about 12 px grey. Raise it to 13 px.

**Frame 07 (proof and check 6)**
- 07, two testimonial quotes in one screen are set in two different sizes: the Rob Crowe quote at about 28 px and the Chuck Hardy quote at about 22 px. Pick one size.
- 07, Chuck Hardy quote: "in-" ends one line and "house" starts the next. Keep "in-house" together with a non-breaking hyphen.
- 07, Utility Warehouse logo by Rob Crowe is again tiny and faint pink. Use the same mono treatment as the other attribution logos.
- 07, right column: the "Evidence for" chips end at y 110, and the column is empty beside the rest of the quote. The check-6 figure then starts about 120 px lower than its head. Raise the figure to align with the top of the check-6 head.
- 07, the "check 6" chip uses the same black notched-flag shape as the "Try Cerbos" button, so the section labels look clickable (this applies to every "check n" chip). Change the chip shape or keep the notch only on the button.

**Frame 08 (comparison and check 7)**
- 08, comparison header: two column heads are about 12 px regular, but "Cerbos" is about 17 px bold, so one header row uses two styles. Set all three heads alike and keep the emphasis in the column body.
- 08, "Each team's yes": "Security" is set at about 28 px and the other three items at 17 px, so the list looks broken rather than ranked. Bring it to one size, or pull Security out as its own lead line above the list.
- 08, "What it guards": the first item wraps, leaving "security" alone on line two. Shorten it ("AI agent and MCP server guardrails") or widen the column.
- 08, "Recognised": the awards run on as one paragraph separated by "·" and break mid-award ("Best in API / Security", "Year / 2024"). Set one award per line.

**Frame 09 (close and footer)**
- 09, the dog head peeking over the card reaches x 1388 and the card x 1380, past the 1376 margin every other block keeps. Pull both in to 1376.

**Phone (mobile.png)**
- Phone, hero bottom: the example card hangs over the cream sawtooth. Its bottom-left corner sits cream-on-cream, so the edge disappears, and the teeth poke out from under it. Lift the card above the teeth or give it a dark outline.
- Phone, persona chips: each arrow follows its chip's own width, so the four arrows sit at four different x positions. Give the chips one width so the arrows line up.
- Phone, first screen shows "Try Cerbos" twice (header button and hero button). Change the header one to "Book a demo" or drop it on the phone.
- Phone: only the first screen was captured, so I could not check the rest of the page for sideways scroll, clipping or tap targets. Capture mobile-full.

The header is one row, there is no sideways scroll in view, and the dog (the main object) is on the first phone screen.

## The three faults that matter most

1. **Frame 02: the caption collides with the dark `query.ts` card.** This is the only true overlap on the page, and it sits in the first section after the hero. Move the caption below the card.
2. **Logos throughout (frames 02, 04, 07): mixed colour and mono, uneven sizes, faint Utility Warehouse, two unnamed integration marks, and a strip that stops 160 px short.** This is the proof layer and it looks unfinished. Use one mono treatment and one optical height, span the full measure, and name every mark.
3. **Small and inconsistent type (frames 03, 04, 06, 08): labels under 13 px ("PEP SDK asks", "Example decision log"), two code sizes in frame 03, two quote sizes in frame 07, mismatched table heads.** Lift every label to 13 px and collapse to three or four sizes per screen.

## One thing to protect

The single request traced end to end: the `ai-agent / view / salary_record` card with its "?" in the hero, the highlighted `EFFECT_DENY` line in the YAML, the DENY row in the table, the yellow mark among 3,858, and the highlighted line in the decision log. Fix the highlight padding, but keep that one yellow thread running through the page.

## Count

32 faults found in the page (frame 01: 2, 02: 5, 03: 3, 04: 4, 05: 3, 06: 2, 07: 5, 08: 4, 09: 1, phone: 3), plus 1 capture gap (no mobile-full.png).
