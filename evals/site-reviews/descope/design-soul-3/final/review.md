# Descope home page, redesign (design-soul-3, final): review

Looked at: fold, full page (cut into pieces), phone first screen, squint and strip for the new page and for the old page in `before/`. Frame numbers refer to the 12-frame strip of the new page unless marked "old".

## 1. The idea
With frame 1 covered, the page still says one thing: **the home page is itself a sign-in Flow.** A single teal line runs down the left edge from a "Start" node, past "Condition" nodes, to an "End" node, and the section headings are set as nodes on it. That is an idea, not only a style.

## 2. Reach
The idea is visibly at work in frames 1 (the hero flow diagram and the Start node), 3 (the same Flow redrawn after one edit, with the magic-link screen struck out and replaced by passkeys), 4 (each auth method is a row branching off the spine: "each one is a node you drop into a Flow"), 5 (the "Who is arriving?" Condition node), 6 (the four audiences as four lanes dropping from that condition), and 11 ("End / Ready for liftoff?" closes the line that began at "Start").

Frames 7 to 9 (the testimonial run and "One platform for all your external identities") and frame 10's framework table could be lifted onto any other dev-tool site unchanged; there the spine is just a line going past. Frame 2's founder quote is specific in content but generic in form.

## 3. Figure
Squint, first screen: the headline block on the left is the figure. The flow diagram on the right is drawn in thin outlines and comes second, which is the right order. The logo row is a soft third.

Later frames:
- 2: one thing, the founder quote.
- 3: one thing, the edited Flow diagram.
- 4: none dominant. A list of ten equal rows, which is right for a list.
- 5: one thing, the "Who is arriving?" node.
- 6: several of equal weight. Four lanes, then the ATO box cuts across them, then three quotes. Three things compete.
- 7: the "One platform..." line, floating with nothing attached.
- 8 and 9: several of equal weight. Six quote cards.
- 10: one thing, the three persona rows.
- 11: one thing, the End node.
- 12: the footer.

## 4. Emptiness
On the first screen the empty space is one shape: an L of dark ground between the spine, the headline and the diagram, opening into the gap above the logos. It is held well. Frame 2 is allowed to be quiet (one quote on pale ground) and that works.

The gaps either side of "One platform for all your external identities." in frame 7 frame nothing. The quote grid above ends at three columns, leaving the fourth lane (AI agents) running into empty black. Then about 300px of nothing, the line, and another long gap before "Six more teams". It reads as a section that did not load rather than a rest. There is also a long empty dark tail under "Read our reviews on G2" in frame 9.

## 5. Grouping
- **Boxes doing distance's work.** The ATO box in frame 6 is drawn as an outlined bar laid over the lane lines. Its point ("every lane passes one check") would be clearer drawn as a node that the four lanes run through. The outlined boxes around the "Who is arriving?" and "Ready for liftoff?" headings are justified as flow nodes. Rules between the auth-method rows (frame 4) and the persona rows (frame 10) are light and fair.
- **Rows that are not equals.** The three lane quotes in frame 6 sit under Users, Business customers and Partners. They do not belong to those lanes, and AI agents gets none, so the alignment suggests a mapping that isn't there. Nine testimonials are split across two different treatments (lane quotes, then "Six more teams"), with nothing to say why three are in one group and six in the other. In the auth-method list, Passwords is the exception and is handled in the copy ("believe it or not"), which is nicely done.
- **Left edges.** The worst frame is 6: spine (~68), ATO box (~88), lane 1 text (~88), lane dots, lane 2/3/4 text starts, and the quote logos. That is 5 or 6 left edges within the first column alone.

## 6. Tempo
The strip moves for the first half.
- **Turn:** frame 3, where the hero's Flow comes back redrawn with one screen swapped. The page shows its claim instead of saying it.
- **Peak:** frame 5, the dark band opening with "Who is arriving?" and fanning into four lanes.
- **Stall:** frames 6 to 9 are an interchangeable run of dark quote grids and one orphan slogan. Any of them could swap places with no loss. Frame 10 recovers with a clean, well-made persona list, and frame 11 lands.

## 7. The ending
Set side by side, frame 1 opens with "Start" and a node and frame 11 closes with "End" and a node on the same spine. The last frame answers the first, and on purpose. Its weight is near the hero's: a large headline in an outlined node, two buttons and the "Chat with Sales" line. It falls short of the hero only because it has no drawing. A last "Signed in" dot to match the hero diagram would close the loop fully. It is not a small note above the footer.

## 8. Pictures
- **The product is never shown.** Both diagrams are drawn illustrations and say so ("Illustration... not a screenshot"). No actual Flows editor, SDK code or hosted login screen appears anywhere.
- **One hand.** The made pictures are by one hand: thin teal outlines, mono labels, the same node grammar in both diagrams.
- **Particular, not stickers.** Each shows something specific: a real reCAPTCHA Enterprise / Assess action, a risk condition, a step-up branch, and an edit that swaps a screen without redeploying.
- **Text on busy pictures and generated-image faults.** No text sits on a busy picture. No generated-image faults. The customer logos are the only other imagery.

## 9. The mark of a person
Frame 3's struck-through "Screen, replaced: Sign In / Magic Link / Email" card under "Screen, edited: Sign In / Passkeys", captioned "the app is not redeployed". Only someone who knows what Flows are for would draw the selling point as a diff. The hero's dashed "yes" branch to Step-up / OTP rejoining before "Signed in" is the same kind of knowledge.

## 10. Faults
- **Collision.** In frame 3 the curve into the end dot runs through the "Signed in" label.
- **Notes to self.** The two diagram captions, "Illustration of a sign-in Flow, not a screenshot. The solid line is the path taken." and "Illustration, not a screenshot: ...", read as the maker covering themselves rather than talking to a visitor. Keep "The solid line is the path taken"; drop the disclaimers. The footer's "Unofficial design concept. Not affiliated with Descope." is a concept marker, not page copy.
- **Empty lane.** The fourth lane in frame 6 ends in nothing under the quote grid (see 4).
- **Phone.** The header is one row (logo, Menu, Log in, Sign up), and every main link can be reached through Menu. The first screen shows the headline, the subline and both buttons, so it says what the page is about. The flow diagram only starts at the very bottom edge. The promo bar takes two lines.
- **Nothing broken or clipped** otherwise.

## 11. Seen before
Yes. Near-black dev-tool page, mono micro-labels, a single cyan accent, a geometric grotesk headline, and a vertical "timeline" spine with dots down the left are the current Linear/Vercel/Resend-era vocabulary, and the spine-with-dots is a common template move. What lifts it above the template is that the spine is the product's own grammar (Start, Condition, End nodes), not decoration. The testimonial grids and the "Use your favorite frameworks" table are stock.

## 12. Against the old page
- **What the old page had that this one lost.** A real product view: the old "Build / Manage / Secure" tab block shows the actual Flows editor (old frame 4). It also had a denser logo wall (old frame 2), colour-coded node chrome in the hero that looked like the real editor, the integrations band "We play well with others" (old frame 8), and the "Why customers choose Descope" trio (old frame 6). The new page keeps no screenshot of the product at all.
- **Would a regular visitor know where they are?** Yes. Same logo, same headline, same cyan, the same three hero nodes (Welcome Screen, reCAPTCHA Enterprise / Assess, Sign In / Magic Link / Email), the same section titles ("Auth that meets devs where they are", "Ready for liftoff?", "Your users' favorite auth methods...").
- **Care and memory.** The old page is a stack of glow gradients, wavy section dividers, icon-card grids and carousels, plus a floating Slack bubble over the hero. The new one looks like one person cared about it, and it is the one I would remember tomorrow: the line from Start to End and the struck-through screen.

## Three changes, in order of effect
1. **Turn frames 6 to 9 into one passage drawn in the motif.**
   - Run the four lanes through a single ATO node (a node on the lines, not a bar over them), then let them converge back into the spine at one node labelled "One platform for all your external identities". That line then becomes the join, not an orphan.
   - Put all nine customer quotes after the join, in one consistent grid, and drop the false alignment of three quotes under three lanes.
   - If there is no AI-agent customer quote, do not invent one. End that lane with the real Agentic Identity Hub / MCP link instead.
2. **Show the real Flows editor once, in frame 3.** Put an actual screenshot of the Descope Flows editor beside the drawn "edited" Flow, showing the same nodes in the product. The old page's Build tab already had one. Then cut both "not a screenshot" disclaimers.
3. **Close the line at the End node with the hero's own ending.** Draw the final "Signed in" dot (and the solid path into it) beside "Ready for liftoff?" so frame 11 visibly completes the hero diagram. At the same time:
   - shorten the dead dark space under "Read our reviews on G2";
   - move the "Signed in" label off the curve in frame 3.

## One thing to protect
The spine and node grammar: Start in the hero, "Condition: Who is arriving?", "End: Ready for liftoff?", and above all the frame 3 diagram with the replaced screen struck through. That is the page's idea and its mark of a person.

## One word
**composed**

## Scores (1 to 10)
| Aspect | Score |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 7 |
| Use of empty space | 7 |
| Grouping | 6 |
| Tempo | 6 |
| Ending | 7 |
| Pictures | 6 |
| Finish | 7 |
| **Overall** | **7** |

## Old page versus this one
This one is better: **much better**. It loses the old page's real product screenshot and its integrations band. It trades a generic stack of glow, wavy dividers and card grids for one idea carried from Start to End.
