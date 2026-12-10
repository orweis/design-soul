# Descope home page, redesign: fresh eyes, round 1

Strip frames as I read them: 1 hero and flow row; 2 logo wall, then the Screen card starts; 3 Screen card and Fig. 1; 4 Condition card (who is signing in); 5 auth methods and the Action card; 6 Connector card and "50+"; 7 developers, code panel and framework list; 8 the you.com pull quote; 9–10 the testimonial wall and G2 badges; 11 the End card ("Ready for liftoff?") and the footer; 12 the rest of the footer.

## 1. The idea
With frame 1 covered: the page is itself a sign-in flow. Each section is a node (Screen 01, Condition 02, Action 03, Connector 04, End), joined by one drawn thread, and the page ends on "session issued → session token (JWT)". That is a real idea and not just a style.

## 2. Reach
The idea is visibly at work in frames 1, 2 (the thread drops from Start), 3, 4 (the thread forks to Users / Business customers / Partners / AI agents, which is the best use of the motif), 5, 6, 7 (only as a thread running into the code panel), 10 (the thread drops again) and 11.
You could lift these unchanged onto any other site: frame 8 (a big quote on dark), frames 9–10 (a masonry testimonial wall with G2 badges) and frame 12 (the footer). The flow row in frame 1 promises "In your app" and "Customers" nodes, but those two sections never wear a node label like the first four do. The motif stops naming itself exactly where the page turns to proof.

## 3. Figure
Squint: the one figure is the headline. Nothing else on the first screen holds. The flow row at the bottom is a line of faint chips and does not register, and the right half is black.
Later frames: 2 has one figure, the logo grid. 3 has one, the Screen card's headline, with Fig. 1 as a clear second. 4 has one, the fork. 5 has two of equal weight: the headline at left and the Action card at right. 6 has one, the Connector card, with "50+" a weak echo. 7 has two equals: the text column and the code panel. 8 has one, the quote. 9–10 have none, nine quotes at mixed sizes with no lead. 11 has one, the End card.

## 4. Emptiness
On the first screen the empty space is one shape: the whole right half above the chip row. But it frames nothing. It reads as a missing hero picture, not as deliberate quiet. The old page filled it with the canvas.
Frame 8 is allowed to be quiet, and that works.
Gaps that frame nothing:
- The dark band with a lone horizontal rule between the you.com quote and "What our customers say" (top of frame 9) reads as a section that failed to load.
- On the phone, roughly 250px of nothing sits between the clipped chip row and "Powering auth for 1000s…".
- The Condition card (frame 4) has about 100px of dead space inside its own border under "B2C CIAM / Learn more".

## 5. Grouping
Every chapter is a bordered card on a tinted band. The border does what the node header and the thread already do. Frame 3 even adds an inner rule inside the card. Frame 6 puts a box on a second grey band, and "50+" floats outside the box, unattached.
The Condition card's four tabs look like equals, but only "Users" gets a body. Its left paragraph ("Simplify onboarding, improve conversions…") and right paragraph ("Improve onboarding and boost conversions…") say the same thing twice.
In the testimonial wall, the type size changes by quote length, not by importance. GoFundMe, Navan and Branch get display size, the rest body size. So the row reads as accidental.
The you.com quote appears twice: once as the frame-8 pull quote and again in the wall.
Worst frame for left edges is 7: 45, 457, 588, 719 and 851, so five edges, plus the code panel's inner indent.

## 6. Tempo
Frames 2–6 move well. Cards alternate left, full-width, right, left, and the thread swings between them. The peak is frame 4, the fork.
The turn is frame 8: dark, one quote, a breath. It is the best-made pause on the page.
Frames 9 and 10 are interchangeable: one wall of quotes cut in two. Frame 7 is also slack. The thread enters the code panel but the section is a list, not a node.

## 7. The ending
Side by side, frame 11 answers frame 1. The same chip row comes back, now inside the End card, closing on "→ session token (JWT)", and "End · session issued" heads the card. The weight is close to the hero's, not a footnote.
The one weakness is the headline. "Ready for liftoff?" belongs to a rocket, not to the flow the card completes.

## 8. Pictures
The thing itself is shown. Fig. 1 and Fig. 2 are the real flow canvas, and the code panel shows the real SDK call. Both figures are by one hand: dark canvas, coloured node borders. The captions are particular ("An OAuth action, then a check for bot attacks, and the menu that offers the four kinds").
- Fig. 1 is cropped so a half "…reen" node hangs off its left edge. That looks like a crop accident, not a choice.
- The G2 badges are stickers.
- No text sits on a busy picture, and I see no generated-image faults.
- There is no product picture on the first screen at all.

## 9. The mark of a person
The code comment `// the flow you drew, called by its ID` above `flowId="sign-up-or-in"`, and the closing `→ session token (JWT)`. Only someone who knows how this product is wired would end a home page on the token. The unexplained blue dot beside "Passkeys" in the Action card wants to be such a mark, but it says nothing.

## 10. Faults
- "This page, as a flow" above the chip row reads as the maker's note to themselves. So do the chip labels "Screen · Canvas", "Condition · Who" and "Connector · Tools", which read like a legend for the designer.
- Phone: the header is one row (logo, Book a demo, menu) and every link is reachable through the menu. The first screen does say what the page is about. But the chip row is clipped at the right edge ("Condition" cut mid-word), with no sign that it scrolls.
- "Read case study" and "Read our reviews on G2" are stacked touching, at two different sizes (bottom left of frame 10).
- In the Action list, one row says "Learn more" where all the others say "Take me there".
- The footer line "Unofficial design concept. Not affiliated with Descope." is a maker's note in a visitor's footer.
- The squint is nearly all black: the mint buttons and the headline are the only values on the first screen.

## 11. Seen before
Yes. Dark left-aligned hero in an Inter-like grotesk, mint pill buttons, light middle, dark testimonial masonry with G2 badges, dark footer: this is the 2024–26 developer-tools template (Vercel-, Linear-, Clerk-adjacent). The node-and-thread move is less common, but workflow products (n8n, Zapier pages) use connector lines between sections. What lifts this page above the template is that its nodes are numbered, coloured and named after the product's own block types.

## 12. Against the old page
What the old page had that this one lost:
- A picture on the first screen: the flow canvas glowing across the fold.
- Atmosphere: teal gradient and texture.
- All four identity-type descriptions shown at once.
- The "Build / Manage / Secure" product overview.

It also had carousels, icon tiles, highlighter text effects and a floating Slack chat bubble. Those are all template.
A regular visitor would know where they are: same logo, same headline, same mint buttons, same section titles.
The new page looks much more like one person cared about it, and it is the one I would remember tomorrow, for the thread and the JWT ending. The old one is a stack of SaaS sections. The new one is better, but it gave away the strongest first-screen picture the old page had.

## Verdict

**Three changes, in order of effect**
1. **Put the flow in the first screen as the figure.** Draw the chip row large in the empty right half of the hero as a real canvas: the Start node, then the Screen, Condition, Action and Connector nodes, with the thread leaving Start, using the same product canvas the old hero and Fig. 1 already show. Delete "This page, as a flow" and rename the chips to plain block names. On the phone, stack the nodes vertically down the left edge instead of clipping them off the right.
2. **Carry the node labels through frames 7–10.**
   - Give the developer section the "In your app 05" node header, and the customer section the "Customers 06" header, so the motif keeps naming itself through the proof.
   - Cut the wall to one row of three quotes set at one size, with a link to the rest.
   - Drop the duplicate you.com quote from the wall.
   - Remove the empty dark band and rule above "What our customers say".
3. **Let distance do the boxes' work.**
   - Remove the card borders from Screen and Connector and keep only the node header, the thread end-point and the type.
   - Shrink the Condition card to its content. Under the fork, show all four identity types' own one-line descriptions (the old page has the real text for each) instead of one tab plus a repeated paragraph.
   - Set "50+" inside the Connector section's grid as its lead number.

**One thing to protect:** the single thread that leaves Start, forks at "Who is signing in?", and ends in the End card's chip row and "→ session token (JWT)".

**One word:** composed. The idea, the sequence and an ending are all there. But the first screen and frames 9–10 are where it slips toward poster-in-reverse and stack.

## Scores
| | |
|---|---|
| Idea | 8 |
| Reach of the idea | 6 |
| Use of empty space | 5 |
| Grouping | 5 |
| Tempo | 6 |
| Ending | 8 |
| Pictures | 6 |
| Finish | 6 |
| Overall | 6 |

**Old vs new:** the new page is better than the old one.
