# Fresh eyes, round 1: OpenFGA home page (redesign)

Strip frames are numbered 1 to 7 as in `strip.png`. Frame 1 is the hero, 2 the tuple list, 3 the model, 4 the "U R O" statement and the lit path, 5 the SDKs, 6 CNCF and logos, 7 the closing "Ask it on your own machine".

## 1. The idea
With frame 1 covered: the page asks one real access question, "Can user:charles read doc:2021-roadmap?", and spends the rest of the page answering it. It writes the relationships, defines what they mean, walks the path, then shows the same call from code. This is an idea, not a style.

## 2. Reach
The idea is at work in frames 1, 2, 3, 4, 5 and 7. Frame 2 draws the nine tuples as lines. Frame 3 is the model that gives those lines meaning. Frame 4 walks Charles's three hops. Frame 5 makes the same `check` call with the same arguments and draws the SDKs on the same dot grid. Frame 7 repeats the hero graph with the path lit and `true`. Only frame 6 could be lifted onto any other site unchanged: the CNCF paragraph and a 7×3 logo wall.

## 3. Figure
In the squint, the first screen has two figures of near-equal weight: the headline block on the left and the graph on the right. The graph's edges are a muted green-grey and only its nodes are bright, so it does not clearly win. Later frames:
- **Frame 2:** one dominant thing, the tuple list. The heading is properly secondary.
- **Frame 3:** two of equal weight, the code card and the right-hand note column.
- **Frame 4:** one, the gradient path. It is the strongest single figure on the page.
- **Frame 5:** none dominates. The code card has almost no edge against its band, and the SDK diagram is small and floats high on the right with empty space under it.
- **Frame 6:** the logo wall, as an even texture rather than a figure.
- **Frame 7:** one, the lit graph.

## 4. Emptiness
On the first screen the empty space is scattered. There is a band above the headline, a larger pool below the buttons, and a strip under the graph caption. These are three pieces, not one shape. Frame 4's opening, the single line "Does user U have relation R with object O?", is allowed to be quiet, and that works. But it is set in a lone pool of about 250 px above and below, with a dead stretch at the bottom of frame 3 before it, so the page goes slack just before its peak. The roughly 250 px gap after the closing buttons in frame 7 frames nothing, but it reads as a breath before the footer rather than as a failure.

## 5. Grouping
Alternating background bands (darker in 2 and 5, lighter in 3, 4 and 6) separate sections that distance and the change of figure would already separate. The code card in frame 5 is a box that is almost invisible, which gives you the cost of a box without its use. Frame 2's nine tuple rows are true equals, and the grey sentence above each one is a good touch. The 21 logos in frame 6 are not optical equals. Grafana is tiny and "eternal" and "zuplo" are heavy, so the grid looks uneven. The worst frame for left edges is frame 3, with five: heading and card at 128, code at 158, bullets at 814, note text at 850, and the "Does user U…" line indented on its own at about 242.

## 6. Tempo
The strip moves:
- **Setup:** frames 1 to 3 (question, data, rules).
- **Turn:** the top of frame 4, where the specific question becomes the general one, "Does user U have relation R with object O?"
- **Peak:** frame 4's lit path ending in `allowed: true`.
- **Fall:** 5 (code), 6 (proof) and 7 (the bookend).

Frames 2, 3 and 5 share one layout (heading top-left, content on the right or below), so in shape they are interchangeable. Only their contents tell them apart. Frame 6 is the one frame that stops the story to show credentials.

## 7. The ending
Frame 7 answers frame 1 directly and at the same weight. It is the same graph and the same question, now with Charles's path lit green-to-cyan and `true` after the question mark. That is the best move on the page. The resources line and the footer sit underneath at the right, small weight.

## 8. Pictures
The thing itself is shown. For an API the product is the model, the tuples and the `check` call, and all three appear verbatim. The graph uses the project's own Google Drive sample store, which makes it particular, not a sticker. Every drawing is by one hand: dot grid, 45° metro lines and mint nodes. The frame 4 path drifts slightly toward a second register (thicker, gradient, larger nodes, no labels on the grid), but it is earned as the climax. No text sits on a busy picture on desktop. On the phone, the graph labels sit on top of edges (see faults). The logos are necessarily stickers.

## 9. The mark of a person
`group:fabrikam#member viewer folder:product-2021` in frame 2, together with the line "`viewer from parent` is one hop. Whoever can view the folder can read what it holds." in frame 3. Only someone who knows Zanzibar-style usersets and tuple-to-userset rewrites would choose to underline that exact clause and then make it the third hop of the path. "These nine are the whole store." is another.

## 10. Faults
- **Phone hero graph:**
  - Labels collide with edges: `doc:2021-roadmap` runs across a line, and `folder:product-2021` sits nearer the contoso row than its own node.
  - Five named nodes lose their names (beth, anne, contoso, public-roadmap, `user:*`), so the caption "each named dot is a user, a group…" is no longer true there.
  - The question breaks the identifier as "doc:2021-" / "roadmap?".
- **Phone first screen:** the header is one row and Quick start is reachable. The first screen shows the headline and the graph, but the one-sentence description of what OpenFGA is falls below the fold, under the graph caption.
- **Nav:** a row of eight small dots beside the logo, with the first one green, reads as a carousel or loading indicator. It is unexplained.
- **Frame 3:** "Powerful enough for engineers, and friendly enough for the rest of your team to read." is a stranded marketing line in small grey under two precise notes. It reads like leftover copy.
- **Frame 4:** the hop captions are right-aligned to the next node while the node labels are centred. The first caption ("Charles is a member of Fabrikam.") ends under group:fabrikam rather than under the segment it describes.
- **Frame 6:**
  - Clipped half-dots of the background grid peek out between the logo rows, at the top and bottom of each row. They look like a rendering slip.
  - "Built in the open, and run by these teams" says the logo companies run the project. They are adopters.
- **Frame 5:** the SDK diagram's labels are about 12 px and low-contrast.

## 11. Seen before
The overall shape is the standard developer-tool page of the last few years: a charcoal ground, mint accent, a geometric grotesk display face, text left and diagram right, a dark code card, a logo wall and a CNCF line. The metro-map diagram is a known move from pipeline and CI marketing. What is not template is that one data set runs the whole page and the ending replays the hero with the answer lit.

## 12. Against the old page
**What was lost.**
- The giant "OpenFGA™" wordmark. The name now appears only in the nav, so the hero says what the product is but not what it is called.
- The old saturated green-to-cyan dot field, which was a loud, recognisable brand image. The new hero graph is quieter and greyer.
- The old terminal panel. It was empty in the screenshot, so this is no real loss.

**Would a regular visitor know where they are?** Yes. The same logo, nav, colours, buttons, Ask AI and logos are all here.

**Which looks cared for, and which is memorable?** The new page, clearly, on both counts. The old one is a hero, a quick-start block, a six-card feature grid with icon tiles, and a boxed resources panel: a stack. Tomorrow I would remember "Can Charles read the roadmap? True."

## Verdict

### Three changes, in order of effect
1. **Give the phone its own hero graph.** Below about 600 px, draw only Charles's path: `user:charles → group:fabrikam → folder:product-2021 → doc:2021-roadmap`, plus the two or three edges it crosses. Draw it full width on the same dot grid, with every node labelled to its right and clear of lines. Put a line break before `doc:2021-roadmap` in the question so the identifier never splits. Move the one-sentence description above the graph so the first phone screen says what OpenFGA is.
2. **Tighten the turn into the peak.** Remove the dead space at the foot of frame 3 and the pool under "Does user U have relation R with object O?". Set that line on the 128 px edge as the heading of frame 4, directly above the path, and demote "OpenFGA answers by following the path." to its subhead. While there, centre each hop caption under its own segment. Delete the stranded "Powerful enough for engineers…" line in frame 3, or fold it into the frame 2 paragraph.
3. **Make frame 6 a quiet, correct proof band.**
   - Change "run by these teams" to "used by these teams" (or "adopted by", the old page's own wording).
   - Normalise the logos to one optical size: scale Grafana up and eternal and zuplo down.
   - Remove the clipped grid dots between the rows.
   - Drop the band colour change so the section is grouped by space alone.

   Do the same for the nav: replace the eight unexplained dots with nothing, or with the "OpenFGA" name doing the work.

### One thing to protect
The bookend. The hero asks "Can user:charles read doc:2021-roadmap?" over an unlit graph of the real sample store, and frame 7 replays that same graph with the path lit and `true`. Frame 4's walked path is part of the same thing. No revision should break that one data set running from top to bottom.

### One word
**composed**

### Scores
| | Score |
|---|---|
| Idea | 9 |
| Reach of the idea down the page | 8 |
| Use of empty space | 6 |
| Grouping | 7 |
| Tempo | 8 |
| Ending | 9 |
| Pictures | 8 |
| Finish | 6 |
| **Overall** | **8** |

**Old page vs this one:** this one is **much better**.
