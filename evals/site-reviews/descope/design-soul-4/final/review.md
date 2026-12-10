# Descope home page, redesign: final review

Strip frames: 1 hero with flow diagram; 2 logo wall, then a line drops into "Screen 01"; 3 Screen 01 ends, "Condition 02" box begins; 4 Condition's four audiences, then "Action 03"; 5 the list of methods and Fig. 2; 6 "50+" and "Connector 04", the start of "In your app 05"; 7 code card and frameworks; 8 dark band with the big quote and "What our customers say"; 9 G2 badges, then the "End" box; 10 the chain of chips and the footer.

## 1. The idea
With frame 1 covered: **the page is itself a sign-in flow.** Each section is one node type of the product (Screen, Condition, Action, Connector), numbered and joined by a drawn line, and the page ends on "End · session issued". That is an idea, not a style.

## 2. Reach
The idea is at work in frames 1, 2, 3, 4, 5, 6, 9 and 10: there are node chips, colour-coded rules and connector lines, and Condition's line forks into the four audiences in frame 4. It is weaker in frame 7 ("In your app 05" is a chip, but the code card is a generic dark card). It vanishes in frame 8: the quote band and the three testimonials could be lifted onto any SaaS site unchanged, and no line crosses the dark band. The G2 badge row in frame 9 is also stock.

## 3. Figure
In the squint, the headline block on the left and the diagram on the right weigh almost the same. The diagram's dashed row of four audiences reads as a wide grey bar through the middle, so the figure is shared, not single. The headline wins only slightly.
Later frames:
- 2: logo wall dominates. One figure.
- 3: the Fig. 1 screenshot dominates. One figure.
- 4: the four audience columns are four equals, which suits them.
- 5: the method list and Fig. 2 compete. Two of equal weight.
- 6: "50+" and "We play well with others" compete. Two of equal weight.
- 7: the code card dominates. One figure.
- 8: the big quote dominates. One figure, the strongest after the hero.
- 9: "Ready for liftoff?" dominates. One figure.
- 10: footer. None, which is right.

## 4. Emptiness
On the first screen the empty space is one shape: the dark field above and below the headline, running into the gaps the diagram leaves on the right. It works. Frame 8's quote band is allowed to be quiet, and it is the best rest on the page.
The connector runs are a problem. The line between frames 2 and 3, the one between 5 and 6 (about 350px of pale field with only a curve), and the one leading into 7 frame nothing. They read as the drawing of a line rather than as space. Before "Ready for liftoff?" in frame 9 there is a tall dark gap with a single thin vertical line, and for a moment it reads as a section that failed to load.

## 5. Grouping
The boxes are inconsistent:
- Condition 02 wraps its headline and its four columns in a green-ruled box.
- Action 03 puts its headline outside, to the left, and only the method list inside a purple box.
- Screen 01 and Connector 04 have no box at all.

So the same rank of section is grouped three different ways. Inside the Action box, ten rows each carry an identical "Take me there" link. That is a rule-like repetition doing what the method name as a link would do. The "Fast / Flexible / Future-proof" lines in frame 3 sit under the node legend as a second list of equals that is not equal to it.
Frame 6 is the worst for left edges: the "50+" column, the Connector chip and headline, the two buttons, the two sub-columns (ATO prevention, Identity orchestration) and the line's end-dot give about five.

## 6. Tempo
The strip moves. It is dark (1), then pale (2 to 7), then dark again (8 to 10).
- **The turn** is frame 4, where Condition's line splits into four audiences. The diagram stops being decoration and starts sorting content.
- **The peak** is frame 8's quote, "It usually takes weeks but we were done in 15 minutes", set huge on dark.
- **Interchangeable frames:** 5 and 6. Both are a two-column block of feature names with small links, over pale ground, joined by a curve.

## 7. The ending
Frame 1 shows the flow as a vertical diagram. Frame 10 closes the flow: an "End · session issued" chip, then the whole path as a row of chips (Start, Screen, Condition, Action, Connector, In your app, Customers, End), then "→ session token (JWT)". It answers the first frame at nearly the same weight, inside a full-width cyan-ruled box with the CTA. This is the best ending of any version I have seen of this page. One flaw: "Customers" is not a node type, so in the chain it reads as a section name posing as a step.

## 8. Pictures
The product is shown: Fig. 1 (adding a block, the block menu) and Fig. 2 (a magic-link flow) are real Descope editor screenshots with good captions ("Fig. 2 One method, drawn as a flow: sign in, send the magic link, wait, end."). The code card is real usage.
The drawn diagram, chips and lines are by one hand throughout. Nothing is a sticker except the G2 badges and the logo wall, which are evidence, not decoration. No text sits on a busy picture. I see no generated-image faults.
The two screenshots are dark, glowing panels dropped onto a pale ground. They are a second style next to the flat line drawing, though they are honest.

## 9. The mark of a person
The ending chain finishing in "→ session token (JWT)", and the "End · session issued" label. Only someone who knows what an auth flow actually returns would end the page on the token. The code comment "// the flow you drew, called by its ID" is another.

## 10. Faults
- **Footer note:** "Unofficial design concept. Not affiliated with Descope." is the maker's note, not something written for a visitor.
- **Hero:** the diagram's last line runs off the bottom of the first screen (fold) with nothing under it. Fine as a lead-on, but on the full page it ends in empty space before the logo wall.
- **Mobile:** the header is one row (logo, Book a demo, menu), and every main link sits behind the menu. The first screen shows the headline, the subline and both CTAs, so it says what the page is about. The flow nodes below are about 70% wide and left-aligned, which leaves a ragged empty right edge. They should span the column.
- **Frame 6:** "50+" is set in grey and lighter than the headline beside it, so it reads as a leftover.
- Nothing is clipped or colliding.

## 11. Seen before
The dark hero with a node graph on the right, Inter-like grotesque, and pale feature sections with small icon chips is a familiar 2024–26 dev-tool shape (Linear-, Vercel-, Supabase-adjacent). What lifts it out of the template is the numbering of sections as node types and the line that carries through to a JWT. The structure is borrowed; the spine is not.

## 12. Against the old page
**What it lost:**
- The cyan highlighter on "Identity journeys", the old page's one signature mark.
- The atmospheric teal glow.
- The Build / Manage / Secure tabs, so Manage and Secure content no longer has a home.
- The databricks quote in the carousel.

**Would a regular visitor know where they are?** Yes. The logo, the headline wording, the cyan buttons, the nav and the same screenshots are all kept.

**Care and memory:** the old page is a stack of centred sections with tabs, cards and a carousel. It is competent but could be any CIAM vendor. The new one looks more like one person cared about it, and it is the one I would remember tomorrow, for the line that runs from Start to the session token.

## Three changes, in order of effect
1. **Fix the line's dead stretches.** Cut the connector runs between frames 2–3, 5–6 and 6–7 to about a third of their height. Run the line straight through the dark quote band in frame 8 to the testimonials and on to End, so the thread never breaks and no gap reads as unloaded.
2. **Give the four step sections one form.** Either box all of Screen, Condition, Action and Connector in their node colour, or box none, with the headline always beside its chip in the same place. In Action 03, make each method name the link and delete the ten "Take me there" labels.
3. **Restore the old page's cyan highlighter under "journeys" in the hero headline.** Make that the one brand mark, and remove the "Unofficial design concept" line from the footer. Also drop "Customers" from the ending chain, or replace it with a real step such as "Session" (Start → … → In your app → End → session token), so every chip is a true node.

## One thing to protect
The flow-as-page spine: hero diagram → numbered node-type sections → "End · session issued" chain ending in "session token (JWT)". Revision must not soften it back into ordinary sections.

## One word
**composed**

## Scores
| Measure | Score |
|---|---|
| Idea | 8 |
| Reach of the idea | 7 |
| Use of empty space | 6 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 8 |
| Pictures | 7 |
| Finish | 7 |
| **Overall** | **7** |

**Old vs new:** the new page is **better** than the old.
