# Fresh eyes: Permit.io home page (redesign)

## 1. The idea
The page is built around one authorization call answered in plain words: `permit.check(dana, approve, invoice)` comes back ALLOW with a reason, and the same call is made for people, services and agents. This is an idea and not just a style: the dark decision card is a real object that the page refers back to. Around it, though, the page wears this year's warm developer-tool look (cream background, tight grotesk type, one orange accent).

## 2. Reach
The idea is visibly at work in:
- **Frame 1**: the decision card, with person / service / agent tabs and "ALLOW. Dana is finance-approver… 4,200 is under her 10,000 approval limit".
- **Frame 2**: the staircase ("Then tenants show up. / Then attributes. / Then relationship graphs. / Then agents acting on behalf of users."), which shows the problem the single check replaces.
- **Frames 4–5**: the agent chain, where "Acting for Dana" passes through MCP, API, App and DB, each node tagged `permit.check`. This is the strongest reach on the page.
- **Frame 3**: weakly. "Call permit.check()" appears as step 03, but in a generic card.

Content that could be lifted onto any other site unchanged:
- the logo band (end of frame 1 and start of frame 2)
- the three boxed step cards (frame 3)
- the latency numbers and the two quotes (frame 6)
- the six-question FAQ grid (frame 7)
- the closing artwork (frame 8)

## 3. Figure
In the squint, the first screen's figure is the black decision card, set against the black three-line headline. These are two masses of near-equal weight, joined where the card overlaps the headline's last line. That works, but it is two figures, not one.

| Frame | Dominant thing |
|---|---|
| 2 | The staircase dominates, clearly. |
| 3 | Headline and three equal cards share the weight; nothing dominates. |
| 4 | The headline on dark dominates. |
| 5 | The five-node chain dominates. |
| 6 | The three big numbers dominate, then two quotes of different weight compete below them. |
| 7 | Nothing dominates: a heading over a uniform grid. |
| 8 | The headline "Never build permissions again." dominates, and the artwork is a strong second. |

## 4. Emptiness
- **First screen:** the empty space is one shape. It is an L of cream above and left of the card and below the headline, plus a strip down the right of the headline. It is not scattered. The gap between the headline and the lede (about 90px) is slightly too wide for the lede to read as belonging to the headline.
- **Quiet frames:** frame 2's staircase is allowed to breathe, and so is the cream band above "Fast enough to sit in every request path" in frame 6. Both are good.
- **Gaps that frame nothing:**
  - After "Running fleets of coding agents? See Software Factory Security →", the dark band runs about 150px of empty black before frame 6 begins. It reads as padding left over, not as a pause.
  - Under the FAQ, about 140px of beige frames nothing.
  - In frame 3, the right-hand lede ("Keep your identity provider…") floats in its own patch of space, dropped below the headline's cap line, so the space around it looks accidental.

## 5. Grouping
- **Boxes and rules doing what distance could do:**
  - The three step cards in frame 3: bordered, filled, each with a black code chip. Distance and the numbers 01/02/03 would group them on their own.
  - The FAQ in frame 7 is ruled both ways into a table of cells. Horizontal rules alone, or just space, would do.
  - The logo band is fenced by two full-width rules.
  - The stats in frame 6 get a top rule plus vertical dividers. Acceptable, but heavy.
- **Rows of "equals" that are not equal:**
  - In the agent chain (frame 5), "AI agent / Acting for Dana" is the subject and the other four are checkpoints. The page marks this with purple, which is right. But its spacing to the next node is tighter than the others (about 200px versus about 242px), so it looks like a slip rather than a decision.
  - In the stats (frame 6), 658/s is a throughput number set as an equal beside two latencies.
  - The two quotes are set at different sizes (orange rule versus grey rule) with misaligned top edges. That is a hierarchy nobody asked for: either they are equal or one is the lead, and it should be stated.
- **Left edges:** the worst frame is frame 2, with about six left edges. The staircase accounts for four (136, 228, 320, 401), which is intentional and earns them. The two body columns at about 533 and 943 below it are not. They line up with neither the staircase nor the page's 136 margin, so the staircase's logic breaks just underneath it.

## 6. Tempo
The strip moves. Frames 1–3 are light (cream, cream, beige). The turn is frame 4, where the page drops into dark with "The same policy follows an agent to every tool it calls." The peak is frame 5, the agent chain with `permit.check` at every hop and "A prompt injection that slips past one check still meets the next." Frames 6 and 7 come back to light and go slack: numbers, quotes and FAQ are interchangeable proof blocks that could swap order without loss. Frame 8 closes dark. Overall the shape is light, light, light, dark (peak), light, light, dark. That is a real rhythm, with a sag in 6–7.

## 7. The ending
- **First frame:** "One permission check for every user, service and AI agent." plus the decision card.
- **Last frame:** "Never build permissions again." plus an isometric fantasy city with a small dog, captioned "Artwork from permit.io".

The headline answers at the same weight, which is good: it is a real close, not a note above the footer. But the object does not answer. The first frame's proof is the check itself, and the last frame swaps it for a picture in another hand that says nothing about checks. The sub-line "Or open the roles table one more time next quarter" does call back neatly to frame 2's "roles table".

## 8. Pictures
- **The thing itself:** shown, in part. The decision card is an honest picture of the product's core call and result. The product's UI (policy editor, audit log, Elements) is never shown. The old page at least showed a policy editor ("Banker / Loan" checkboxes), and that is lost.
- **One hand?** No. Everything is flat type and code until frame 8, where a rendered 3D isometric city arrives in a different style entirely: purple neon, foliage, a tiny Akita. It is the old site's illustration hand dropped into the new page's ending.
- **Particular or sticker?** In this context it is a sticker. Its only particular is the dog, which is too small to read as the mascot.
- **Text on busy pictures:** none.
- **Generated-image faults:** none I can see at this size. The neon-fantasy render does carry the usual generated-art look (crowded micro-detail, glowing confetti).

## 9. The mark of a person
There are several, which is rare:
- "4,200 is under her 10,000 approval limit" with "RBAC + ABAC · LOGGED" under the ALLOW. Someone who knows ABAC wrote that reason line.
- The agent chain's per-layer questions ("May this query read this column?", "May this delegated token reach this endpoint?").
- "A prompt injection that slips past one check still meets the next."
- The staircase opening "It starts with a roles table and a pile of if statements." That is a person who has lived it.

## 10. Faults
**Clipped content:**
- Frame 3: the step 01 code chip is truncated (`permit.api.roles.create({ key: "…`), and so is step 02 (`docker pull permitio/pd…`). The page's own code is cut off mid-token, which reads as broken. Step 03's chip fits, which makes the other two look worse.
- The hero card bleeds off the right edge on desktop. That is intentional and works. On the phone it is also cut at the right and pushed below the fold.

**Misalignment:**
- The two quotes in frame 6 have mismatched top edges.
- Frame 3's right-hand lede is off the headline's grid.

**Phone:**
- The header is one row, but it holds only the logo and "Start building free". There is no menu, so Docs, Pricing, Customers and Trust Center cannot be reached from the header.
- The first screen says what the product is (headline and lede), but the ALLOW result, which is the page's proof, is not visible. Only the top of the call is.

**Maker's notes:**
- "Artwork from permit.io" under the closing image.
- "Unofficial design concept. Not affiliated with Permit.io." in the footer. On a page presented as Permit's home page, both read as notes from the maker, not words for a visitor.

## 11. Seen before
Yes. The look has been all over 2024–26 developer-tool sites:
- cream or bone background
- tightly tracked heavy grotesk
- a mono eyebrow with a short rule ("—— FINE-GRAINED AUTHORIZATION AS A SERVICE")
- one orange accent and a dark code card bleeding off the right of the hero
- a logo band, three numbered step cards, big millisecond stats, a two-quote row, a 3×2 FAQ grid and a dark closing CTA

This is the template of Resend, Railway, Inngest and their imitators. The staircase and the agent chain are the two moves that are not off the shelf.

## 12. Against the old page
**What the old page had that this one lost:**
- The Akita. It was a huge, unmistakable mascot in every hero and section image, and the brand's memory hook.
- The purple brand colour, which survives here only as the agent node and the logo's collar.
- A shown product UI (the policy editor mock).
- A GitHub star count.
- A sense of a world: the castle and factory town is overwrought, but it is Permit's.

**Would a regular visitor know where they are?** Barely. The logo and name carry it, but the colour, mood and mascot have all changed. It reads like a different company that licensed the logo.

**Which looks more like one person cared?** The new one. Its writing, sequence and restraint are far more considered. The old page is 13 frames of near-identical dark sections with interchangeable neon-dog renders, which is a stack.

**Which would you remember tomorrow?** The old one, because of the dog.

## Three changes, in order of effect

1. **Carry the decision card through the middle.** Replace frame 3's three boxed step cards with one wide dark card in the hero's style that shows the same Dana call in three states: the policy line that grants finance-approver, the PDP answering locally, and the ALLOW with its reason. Use whole, unclipped code. Then drop the per-card chips and boxes. This turns the generic "three steps" block into the idea, and removes the truncated code.
2. **End on the agent, in the same object.** In frame 8, replace the borrowed isometric city with the hero card switched to its "agent" tab. Show Dana's agent making a call that falls outside what she delegated, answered DENY with a one-line reason. The page's own vocabulary ("subset of the permissions… never a standing key") supplies everything needed, with no invented facts. If the mascot must appear, draw the logo's Akita in the page's flat, two-colour hand next to it, not the old 3D render. That keeps the brand without a second style.
3. **Fix the phone and the finish.**
   - Add a menu button to the mobile header so Docs, Pricing, Customers and Trust Center are reachable.
   - Shorten the phone hero card to just the call and the ALLOW line, and lift it above the lede so the proof is in the first screen.
   - Square the two quotes (same size, top-aligned, or explicitly one lead and one small).
   - Put frame 2's two text columns on the page margin.
   - Remove "Artwork from permit.io" and the "Unofficial design concept" line from what a visitor sees.

## One thing to protect
The hero decision card: the ALLOW with its plain-English reason ("4,200 is under her 10,000 approval limit"), the person / service / agent tabs, and the thread from "Dana" in that card to "Acting for Dana" in the agent chain. That thread is the page's idea, and the best thing on it.

## One word
**Composed**, narrowly. Idea, space and sequence are all present, but frames 6–7 slip back into a stack.

## Scores

| | Score |
|---|---|
| Idea | 7 |
| Reach of the idea down the page | 6 |
| Use of empty space | 7 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 6 |
| Pictures | 4 |
| Finish | 6 |
| **Overall** | **6** |

## Old versus new
**Better** (not much better). The new page is clearer, better written, has a real turn and peak, and shows the product's core call. But it trades away the brand's most memorable asset (the Akita and the purple) for a familiar template. It also ends on a leftover picture from the page it replaces.
