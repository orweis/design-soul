# Permit.io home page, redesign (p74)

## 1. The idea
Permit.io is shown as the answer to one question written like a sentence diagram: "Can [agent] invoice-assistant, acting for [human] Dana, [action] approve [resource] invoice 8841?" The page asks that question, takes it apart, denies it, and at the end asks it of the visitor. This is an idea, not just a style. The parsed sentence is the product's own data model (subject, action, resource), shown as type.

## 2. Reach
The idea is visibly at work in frames 1, 2, 3, 4, 6, 7, 8 and 9:
- frame 2 asks the same question as if/else code and then as one `permit.check()`;
- frame 3 asks "Can Dana approve invoice 8841, right now?" over the five-step flow;
- frame 4 shows the decision record and answers the question three ways (RBAC, ABAC, ReBAC);
- frame 6 asks it again with the agent, then "Then Dana's access is revoked", with allow struck through to deny at four enforcement points;
- frame 7 is "Deny";
- frame 8 asks "Can Permit.io pass your security review?";
- frame 9 asks "Can you start building on the Community plan? Yes."

Content that could sit on any site: the latency bars in frame 5, and the four trust items with the logo wall in frame 8. Only frame 8's heading is in the motif. The footer in frame 10 is generic, as footers are.

## 3. Figure
In the squint, the first screen has two masses of nearly equal weight: the white headline block on the left and the bright, warm dog on the right. The dog wins narrowly because it is the lightest area. The headline's lilac question words drop to mid-grey and lose their colour coding, so the sentence diagram does not survive the squint.

Later frames:
- frame 2: one, the headline, with the fire picture as a small second;
- frame 3: one, the headline, but it sits on the left half and the right half is empty;
- frame 4: several equal parts (decision box, "One question" heading, the three answer rows);
- frame 5: one, the two purple bars;
- frame 6: two equals, the question and the dog close-up;
- frame 7: one, the orange "Deny", the clearest figure on the page;
- frame 8: one, the question heading;
- frame 9: two equals, the question and the gate picture.

## 4. Emptiness
On the first screen the empty space is one L-shaped area: the column between the copy and the picture (about x 730 to 860), plus a band below the links. It reads as margin, not as a shape someone chose.

Frame 7 is allowed to be quiet: "Deny" on a dark field with one line under it. Frame 5 is half empty on the right, and that works because the bars run into it.

Frame 3 has the failure. "Authentication says who. Permit decides what." and its paragraph take the left half, and roughly 600 x 300 px to the right frame nothing. The old page centred this heading over a diagram, so the gap reads as a picture or diagram that did not load.

## 5. Grouping
Boxes:
- The two code panels in frame 2 are justified boxes, because they are a comparison.
- The "example decision" box in frame 4 is boxed, though a definition list on the background would do.
- The 5-step row in frame 3 and the four trust items in frame 8 each put a coloured rule on top of every item. Distance could do that work, and the rules make the steps look like tabs.

Rows of equals that are not equal:
- In frame 3, Identity, Request, Policy decision point, Decision and Audit are drawn as equals. Only the decision point is the product, and an orange rule is its only mark.
- The four trust items in frame 8 are not equal: SOC 2 and on-prem deployment carry far more weight in a security review than "built on open standards".
- The 7 x 2 logo grid is fine as a grid.

Left edges: the worst frame is 6, with five: heading and labels at 112, questions at 270, allow/deny at about 673, picture at 842, plus the centred "Deny" block below. Frame 4 has four (112, 143 inside the box, 256 for the answer column, 293 for the values).

## 6. Tempo
The strip moves:
- frames 1 to 2 make the problem;
- frames 3 to 5 explain the mechanics;
- the turn comes in frame 6, "Then Dana's access is revoked.";
- the peak is frame 7, "Deny", in large orange;
- frame 8 drops to a cream ground for trust;
- frame 9 closes on the question.

Frames 3, 4 and 5 are interchangeable: three explanatory blocks at the same weight in the same navy. "Can Dana approve invoice 8841?" is asked in frame 3's heading, then again in frame 4's heading with an "Example" pill, so the question loses force before the turn arrives.

## 7. The ending
Set side by side, frame 9 answers frame 1. It uses the same sentence form at the same size, with labels under the words ("developer", "action", "resource"). The answer is a "Yes." chip fused to the Start building button, and the picture is the same dog seen from behind, walking into a lit gate. That is a real answer at full weight, not a note above the footer.

Small faults:
- "on the" sits on its own line, which breaks the sentence rhythm the hero set up;
- "Can you start building" labels "start building" as the *action* while the hero labelled verbs alone, so the grammar slips.

## 8. Pictures
The product is shown as its interface for developers: the `permit.check` call, the decision record and the allow/deny table. The product's own editor UI is never shown.

All the pictures are made pictures of one Akita mascot, but they are not by one hand:
- The hero (frame 1), the close-up with the loupe (frame 6) and the gate (frame 9) are photoreal neon sci-fi.
- The burning server room in frame 2 is a saturated cartoon with fire demons, a second style. It is also a sticker: it illustrates "everyone is afraid to touch" generically.
- The frame 6 close-up is cropped so tightly that the loupe reads as a stray metal ring. Without the hologram human it was looking at on the old page, it shows nothing particular.

No text sits on a busy picture; the hero copy is on flat navy.

Generated-image faults:
- the gate in frame 9 has a ring of pseudo-letters ("SYNTUTH", "ЯЭRANT"-like glyphs) and fake runes;
- the city in the hero has smeared, warped towers on the left edge.

## 9. The mark of a person
Frame 2's if/else panel was written by someone who has maintained this code: `// + agents acting for users` / `if (caller.isAgent && caller.onBehalfOf) { // ...the whole list again, for the agent? }`. Frame 6's enforcement table is close behind ("May this query read this column?", with allow struck through to deny at the database row). So is the "Restore Dana's access" button under "Deny".

## 10. Faults
- **Frame 7:** the descender of the "y" in "Deny" runs into the word "agent" in the line below. The two collide.
- **Frame 5:** "658 RBAC checks a second on one 2 CPU pod" is a weak figure set right under "Answered in milliseconds". It invites a sceptical reading; either give it context or remove it.
- **Footer:** "Unofficial design concept. Not affiliated with Permit.io." is a note from the maker and cannot ship.
- **Fold:** the third link, "Securing AI coding agents? See how", repeats the top banner.
- **Hero labels:** the tiny grey mono labels ("agent", "human", "action", "resource") are about 11 px and close to illegible at desktop distance.
- **Phone:** the header is one row (logo and menu). The first screen shows the whole question, the allow answer, the body copy and both CTAs, so the page's subject is clear. The dog is pushed below the fold, which is right. The banner is shortened to "Software Factory Security is live". Main links sit behind the menu. Nothing is clipped.

## 11. Seen before
The shape is familiar. Dark navy with a violet-to-orange gradient accent, a geometric grotesk, a split hero with copy on the left and an image on the right, a cream-ground logo band, and a mega-footer: that is the 2024 to 2026 developer-tool template (Clerk, Resend, WorkOS, Vercel-adjacent).

The big move is the sentence with underlined, labelled tokens. Grammar-diagram heroes have appeared before, but rarely tied to the product's real data model. That tie, plus "Deny" as a full-frame word, is what lifts the page off the template.

## 12. Against the old page
**What was lost:**
- the moving hero scenes (the old video changed from an industrial harbour to a castle to a city, which gave a sense of eras);
- the policy-editor picture ("Banker / Loan" checkboxes), the only view of the product's UI;
- the Software Factory Security section as a full feature with four points;
- the "Watch the decisions" monitoring section;
- the teams grid (developers, architects, security, product);
- most of the old page's dozen repeated CTA rows. That loss is welcome.

A regular visitor would know where they are: same logo, banner, nav, dog, colours, fire picture and "Authentication says who" heading.

The new page looks more like one person cared. The old one is a 13-frame stack of alternating image/text blocks, each ending in the same three buttons. The new page is the one I would remember tomorrow, for the parsed question and "Deny".

## Three changes, in order of effect
1. **Merge frames 3 and 4 into one diagram.** Put "Can Dana approve invoice 8841?" once, as the parsed hero sentence. Run the five steps beneath it as a horizontal path whose middle node, the decision point, is the only element drawn large. End the path in the example decision record, with "allow" in the same violet check as the hero. Then delete the second "Can Dana approve invoice 8841?" heading and its "Example" pill, and fill the empty right half of frame 3 with the path instead of leaving a gap.
2. **Replace frame 6's cropped loupe dog with the product itself.** Show the real policy editor (the "Banker / Loan" view the old page already had) with Dana's role switched off. Or, if no screen is available, set the allow/deny table wider so that it is the figure. Redraw or drop the frame 2 fire cartoon so every picture is in the hero's photoreal style. Retouch the pseudo-letters off the gate ring in frame 9.
3. **Bring frame 5 and the trust band of frame 8 into the motif.** Title the latency section as the question timed: "Can Dana approve invoice 8841? 5.6 ms." Drop the bare 658 checks/second figure, or state what it measures against. Head the trust items with the security reviewer's own questions, each answered "Yes" with the same check chip as the ending. Rank the items by weight: SOC 2 and on-prem first, larger.

## One thing to protect
The parsed question in the hero, with the labelled tokens under the words and the mono "allow" answer under them, and its return in frames 6, 7 and 9. That sentence is the whole design.

## One word
**composed**, just. The idea, a turn and an answering ending are all present. The middle (frames 3 to 5) still stacks.

## Scores
| Measure | Score |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 7 |
| Use of empty space | 6 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 8 |
| Pictures | 5 |
| Finish | 6 |
| **Overall** | **7** |

**Against the old page: better.** It is clearly better in idea, sequence and ending. It loses some product UI and breadth, and still carries the old page's stock-style AI pictures.
