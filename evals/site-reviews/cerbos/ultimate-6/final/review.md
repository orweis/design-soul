# Review: Cerbos home page (redesign)

Strip frames: 1 hero and empty grid; 2 logo row, "Ask who can approve an expense" problem grid and the "always the gap" list; 3 "One file answers the grid", YAML beside the lit grid; 4 quickstart command, then the beige band "Each answer is made next to your code"; 5 SDK/Hub/PDP/Synapse stack, quote, integrations, then three customer quotes; 6 pricing and the start of the yellow kill-switch band; 7 kill-switch grid with agent-7 refused, then "Every answer is on record" with the decision log; 8 compliance badges and the closing grid with the "you" row; 9 end of the closing grid and the footer.

## 1. The idea
With frame 1 covered, the page's idea is this: one permission grid (four identities, four actions on one expense report) starts all *deny* and is filled in, broken, revoked and logged as the page goes on. That is an idea, not a style.

## 2. Reach
The grid is at work in frames 1, 2 (each cell holds a file:line or a red "?"), 3 (rules 1 to 4 light named cells), 6 and 7 (rule 5 turns the agent-7 row red), 7 again (each cell becomes a log line) and 8 and 9 (the full grid plus a "you" row). It is weak in 4 and 5. The SDK call does use dev/approve/EXP-2291, but the grid itself is gone. Lift-off content: the logo row (2), the three-quote row "From teams running Cerbos" (5), the integrations sentence (5), the pricing table (6) and the compliance badge row (8). Any SaaS site could carry those unchanged.

## 3. Figure
In the squint, the first screen's figure is the three-line headline. The grid reads as a pale field under it, not as a figure. Its all-deny state is quiet on purpose, but in the blur it is a mass of grey with no focal point. The shield is a dark smudge stuck to the left edge. Later frames:
- 2: one figure, the problem grid.
- 3: two of equal weight, the black YAML block and the yellow-lit grid. The YAML wins on darkness.
- 4: none. A command block, a headline and white space.
- 5: several of equal weight: code block, card stack, quote, integrations, three quotes.
- 6: one figure, the yellow band with the big shield and headline.
- 7: the red agent-7 row is the figure, then the decision log and the portrait compete.
- 8: one figure, the closing grid with its yellow allow cells.
- 9: the footer.

## 4. Emptiness
On the first screen the empty space is the top right, above the paragraph and beside the headline. It is one clear block, and a deliberate one. There is also a dead strip of about 100px under the grid caption before the logos. Quiet frames: frame 4's beige opening and the white run-in to frame 8's headline. Gaps that frame nothing:
- In frame 2, about 200px under the grep grid, plus the whole right column below the "always the gap" list. This reads as a column that ran out.
- In frame 8, about 250px between the compliance badges and the closing headline. It reads as a section that did not load.

## 5. Grouping
Boxes are doing distance's work in three places:
- The Hub / PDP / Synapse card stack in frames 4 and 5. Three bordered cards with inner rules, where one ruled list would do.
- The pricing table in frame 6. Four bordered cells, the first in a tinted box, with an extra header row.
- The decision log in frame 7, which has a full border plus row rules.

The grids earn their rules because rules are the motif. Rows of false equals:
- The three quotes in frame 5 sit as equals but are not. The Salesroom "seven figures" quote is the strong one.
- The nine compliance badges in frame 8 are equal discs, though the page only ever talks about audit.

Frame 5 is the worst for left edges, with about five: code block, "Also in Python…", quote text, the card stack's inner padding and the integrations column.

## 6. Tempo
The page moves. The turn comes in frame 3, where the empty grid starts filling from the YAML. The peak is frames 6 and 7: the yellow band and the agent-7 row turning red with "Switch it off and agent-7 can view maria's report again." Frames 4 and 5 are a lull and are partly interchangeable: the beige "next to your code" band and the quote/integrations/three-quotes run could be swapped or cut without breaking the story. The badges at the top of frame 8 are filler between the log and the ending.

## 7. The ending
Frame 1 asks the question and frame 8 answers it at the same weight. The same three-line headline comes back as "Every identity authorized. Every action governed.", over the same grid, now filled, at the same size, with the shield in the same place. The new "you / Your stack, your identities" row carries the demo button inside the grid. This is a real answer, not a footer note.

## 8. Pictures
The thing itself is shown: the policy file, the SDK call, the docker command, the decision log and the grid are the product. The only made picture is the mascot shield, used three times, all by one hand. In frames 1 and 8 it hangs half off the page in the left gutter at x≈8. On the phone it floats alone between the buttons and the table. Either way it works as a sticker, not as a picture. The one photo (Rob Crowe, frame 7) is a cut-out greyscale head. It is fine, but it is the page's only photo and has no partner. No text sits on a busy picture. There are no generated-image faults.

## 9. The mark of a person
"If the answer starts with grep, nobody really knows", and the grid that answers it with `expenses.ts:88`, `rules.py:17`, a red "?" and agent-7 "inherits maria". Only someone who has hunted authorization checks through a codebase writes that. The same goes for the policy condition `P.attr.acting_for == R.attr.owner` and the note that agent-7 may view "only because it acts for maria".

## 10. Faults
- **Shield placement:** in frames 1 and 8 the shield sits outside the content column, flush to the window edge, and looks clipped or mispositioned.
- **Cramped grid cells:** in the kill-switch grid (frame 7), "✓ allow" touches the right edge of its cell. The action columns are too narrow.
- **Header wrap:** "2 files loaded" wraps to two lines in the small grid (frame 3), and the header row is taller than the others.
- **Fold gap:** a dead strip of about 100px under the grid caption on the fold.
- **Phone:** the header is one row (logo, star count, burger). The first screen states the product and both actions. The table keeps all four columns legibly as ✕ marks. The orphaned shield above the table wastes about 180px.
- **Small consistency slip:** the hero CTA is "Try Cerbos free", the header says "Try Cerbos" and the closing grid says "Or try Cerbos free".
- **Footer line:** "Unofficial design concept. Not affiliated with Cerbos." is a note from the maker, not something written for a visitor. It must not ship.

## 11. Seen before
The frame is this year's developer-tool template: the geometric grotesk (Poppins-like), the split hero with headline left and paragraph plus two buttons right, black rounded code blocks, a beige band, a full-bleed brand-yellow band, three quotes in a row and a four-tier pricing strip. Clerk, Resend and a dozen Vercel-adjacent sites have the same shape. The grid that carries the story is not from the template. It is what lifts this page above its frame.

## 12. Against the old page
**What the old page lost:**
- The playful mascot illustrations: the box, the hub diagram with identities flowing to actions.
- The "Security / Engineering / IAM" audience tabs and the "See how Cerbos works for your team" cards.
- The integration logo wall, the awards laurels and the "generic policy engine vs Cerbos" comparison table.
- The faces in the testimonial cards.

**Would a regular visitor know where they are?** Yes: same logo, nav, headline, yellow and mascot.

**Care and memory:** the new page looks more like one person cared about it. It tells one story with one example, where the old one is a centred, card-heavy stack of 13 frames opening under a cookie banner. The new page is also the one you would remember tomorrow: "the grid that starts all deny".

## Three changes, in order of effect
1. **Put the grid into frames 4 and 5.** Next to the SDK call, show the grid with only the dev × approve cell turning yellow, in place of the "allow: approve" chip in the card stack. Turn the Hub/PDP/Synapse cards into a ruled three-line list. Cut the three-quote row to the Salesroom quote alone, placed under the grid. The grid is then never off screen for more than a frame.
2. **Make the shield part of the grid, not a sticker in the gutter.** Seat it in the grid's corner cell ("Policies loaded"). Grey or outlined in frame 1, when no policy is loaded. Yellow in frames 6 and 8, once rules are in. On the phone, drop the free-floating shield above the table.
3. **Close the dead gaps and give the grids room.** Remove the empty run under frame 2's grep grid and the 250px before frame 8's headline. Merge the compliance badges into the decision-log section as a single line of text ("Audit-ready for SOC 2, ISO 27001, HIPAA…"). Widen the action columns of the kill-switch grid so "allow" and "deny" have padding. Delete the maker's disclaimer line from the footer.

## One thing to protect
The single grid that runs from all-deny (frame 1) through rules lighting cells (3) and the agent-7 row turning red (7) to the filled grid with a "you" row and the demo button (8). Its continuity, the same four people, four actions and expense EXP-2291, is the page.

## One word
**composed**

## Scores (new page)
| | score |
|---|---|
| Idea | 8 |
| Reach of the idea | 7 |
| Empty space | 6 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 9 |
| Pictures | 5 |
| Finish | 6 |
| **Overall** | **7** |

## Old page or this one
**This one, much better.** The old page is a competent stack of cards in a centred template, with a cookie banner over its first screen. The new page has one idea that is carried from the first screen to the last, and an ending that answers the opening. It loses the old page's breadth (audiences, integration logos, awards, comparison) and its warmth of illustration. That is a fair trade, but the illustration should come back through the shield inside the grid, not as a sticker.
