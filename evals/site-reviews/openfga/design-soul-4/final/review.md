# OpenFGA home page (redesign concept): review

Strip frames are numbered 1 to 7 as in `strip.png`. The old page's strip has frames 1 to 5.

## 1. The idea
Authorization drawn as a transit map. One real question, "Can `user:charles` read `doc:2021-roadmap`?", is asked on the first screen. The page then shows the tuples, the model and the path walk that answer it, and the last screen lights the route and says `true`. This is an idea, not just a style.

## 2. Reach
The idea is visibly at work in frames 1, 2 (the nine tuples drawn as small line segments), 3 (the DSL with `viewer from parent` underlined, plus the U/R/O question), 4 (the walk from Charles to the roadmap with "allowed: true", and the check call in code using the same Charles and roadmap), 5 (the SDK fan-in to OpenFGA and out to Postgres, MySQL and SQLite, drawn in the same dot-and-line hand), and 6 (the hero graph again, with the answer lit).

Content that could be lifted onto any other site unchanged:
- "Built in the open." with its CNCF paragraph, in frames 5 to 6.
- The 21-logo grid in frame 6.
- The resources line and footer in frame 7.

## 3. Figure
- **Squint:** the one figure of the first screen is the metro graph on the right, and it is clearly heavier than the left text block. The only rival is the OpenFGA wordmark, and it is a fair second.
- **Frame 2:** one dominant thing, the tuple column, with the heading as a quiet partner.
- **Frame 3:** two things at equal weight, the code block and the "viewer from parent is one hop" note. The "Does user U have relation R with object O?" headline then takes over the lower half and wins.
- **Frame 4:** one dominant thing, the gradient path. It is the brightest object on the page.
- **Frame 5:** several things at near-equal weight: the SDK diagram, the code block and "Built in the open." None of them leads.
- **Frame 6:** the logo grid first, then the lit graph. Two dominants that compete.
- **Frame 7:** none. It is just the footer.

## 4. Emptiness
- **First screen:** the empty space is one clear L-shape, below the CTAs and down the left of the hero, with an even margin under the graph caption. It is one shape, and it reads as intended.
- **Quiet frame:** frame 2's left column under the tuple paragraph is allowed to be quiet, and that works.
- **Failed gaps:** three gaps frame nothing and read as sections that failed to load:
  - about 250px between the end of the path walk (frame 4) and "Ask the same question from your code."
  - about 230px under the SDK code block before "Built in the open."
  - about 200px under the logo grid before "Ask it on your own machine."
- **Stranded heading:** "Built in the open." sits alone in the left half with nothing under it, so that half reads as empty rather than quiet.

## 5. Grouping
- **Boxes and bands:**
  - The band change between hero and tuples (a darker panel) does real work.
  - The code blocks are boxed, which is fair for code.
  - The rule above the footer is fine.
  - Most other grouping is done by distance. That is good, but the distances are too big in the places listed above, so groups drift apart instead of being separated.
- **Rows of false equals:**
  - The nine tuple rows in frame 2 are set as equals, but three of them (Charles to Fabrikam, Fabrikam to folder, folder to roadmap) are the ones the page is about. The list does not say so, and only frame 4 reveals it.
  - The 21 logos are honest equals.
  - The three captions under the path in frame 4 are equal in role but not in length. The third breaks the identifier `doc:2021-` / `roadmap` across two lines.
- **Left edges:** the worst frame is 4/5. It has the outer dots at about 35px, `user:charles` at about 98px, body text at 128px, centred captions starting about 195px, and the right-aligned SDK labels. That is five left edges. Frame 6's logo row adds a stray edge at 112px (Platform Mesh hangs left of the 128px column).

## 6. Tempo
- **Movement:** the strip moves.
- **The turn:** frame 3, where the large "Does user U have relation R with object O?" breaks the two-column rhythm.
- **The peak:** frame 4, the bright gradient path with "allowed: true".
- **The drop:** after the peak the page drops into a familiar run. Frames 5 and 6 (SDKs, "Built in the open", logos) are interchangeable in order and weight, and nothing in them builds on the peak.
- **The recovery:** the second half of frame 6 recovers by returning to the hero graph.

## 7. The ending
- **Side by side:** frame 1 asks "Can user:charles read doc:2021-roadmap?". Frame 6's last real section shows the same graph at the same size, with Charles's route lit in bright green to cyan, the labels on the route set bold, and a green `true` after the question.
- **Weight:** it answers the first at full weight, not as a note above the footer. This is the best structural move on the page.
- **Weakness:** the answer shares its frame with a Docker command and CTA buttons, so the left side reads as "install", not "answer". The resources line and footer that follow are small and correct.

## 8. Pictures
- **The thing itself:**
  - The product is an API, so the DSL, the tuples and the `fgaClient.check` call are the thing itself, and they are shown.
  - The playground that runs at port 3000 is mentioned but never shown. A real screenshot of it with this same Google Drive store would be the one true product image the page lacks.
- **One hand:** every made picture is by one hand: the hero graph, the tuple segments, the path walk, the SDK fan and the ending graph all use the same dot grid, line weight and green.
- **Particular or sticker:** each picture shows something particular. None is a sticker. The logos are stickers by nature.
- **Text on busy pictures:** labels sit on the pictures and are sometimes crossed by them:
  - In the hero, the line from Beth runs through `user:beth`.
  - The folder-to-public-roadmap line runs through `doc:public-roadmap`. The same happens again in frame 6.
- **Generated-image faults:** none.

## 9. The mark of a person
- **Notation:** `group:fabrikam#member` as a userset, `user:*` as the public wildcard, and `viewer from parent` underlined in the model.
- **The reasoning:** the step caption names `viewer from parent` as the reason the third hop holds. Only someone who knows ReBAC would draw the path step and the model line as the same thing.
- **Dates:** the CNCF history is given by real date: accepted 14 September 2022, incubating since 28 October 2025.

## 10. Faults
**Desktop:**
- Labels collide with lines: `user:beth` and `doc:public-roadmap` in frames 1 and 6.
- In frame 4 the identifier `doc:2021-roadmap` breaks across lines in the third caption.
- "allowed: true" floats on its own line above `doc:2021-roadmap` instead of sitting with it.
- The outermost dots of the path grid bleed toward the page edge, outside the 128px column.
- Platform Mesh's logo hangs left of the grid.

**Phone:**
- The header is one row (logo, Quick start, menu). All main links sit behind the menu, which is acceptable.
- The first screen shows what the page is about: the name, the line and the question with a four-stop path.
- In the path, the `group:fabrikam` label covers a dot and leaves a half-moon sliver to its right.
- `doc:2021-roadmap` runs to within a few pixels of the right edge.
- The CTAs are pushed below the fold, so only their tops show.

**Maker's notes:** the hero caption "An example: the Google Drive store from the project's samples" leans toward a maker's note but is useful to a visitor. "Unofficial design concept" in the footer is fine for a concept.

## 11. Seen before
- **Layout:** the dark developer-tool page with a split hero, a Space Grotesk-style display face, mono identifiers and a neon green accent is this year's template (Vercel, Linear, Supabase and many CNCF project sites).
- **Big move:** the metro-map graph motif is close to familiar transit-diagram dev illustrations. Here, though, it is fed by the product's real data, which makes it more than a template.

## 12. Against the old page
- **What the old page lost:**
  - The loud, memorable gradient dot field in the hero. It was decorative, but it was a strong brand image, and the new muted green graph is quieter.
  - The terminal mock.
  - The six-feature grid's scannability, where a skimmer could read six headings in one look.
  - The TM mark beside the wordmark.
- **Recognition:** a regular visitor would know where they are. The nav, name, headline, intro copy, buttons, Docker snippet, logos, CNCF and resources are all still there, mostly word for word.
- **Care and memory:** the new page looks far more like one person cared. It has one question, carried from top to bottom, with real tuples and a real model. The old page's dot field is the more striking single image, but tomorrow I would remember the new page's Charles-to-roadmap route.

## Three changes, in order of effect
1. **Mark Charles's tuples in frame 2.** In the tuple list, light the three tuples on Charles's path in the bright path colour and dim the other six, so the list sets up the walk in frame 4 instead of only being explained by it.
2. **Close the middle and give it a lead.** Cut the three dead gaps after the path walk, after the SDK block and after the logos to about half. Set "Built in the open." directly above its CNCF paragraph in one column, so the left half stops being an empty heading. Raise the SDK diagram to align with its heading.
3. **Fix the labels everywhere.** Move every label off the lines (`user:beth`, `doc:public-roadmap`), never break an identifier (`doc:2021-roadmap`), set "allowed: true" on the same baseline as the roadmap label, and clear the clipped dot beside `group:fabrikam` on the phone.

If a product picture is wanted, use a real screenshot of the playground on port 3000 running this same store. Do not use an invented one.

## One thing to protect
The hero graph that asks "Can user:charles read doc:2021-roadmap?" and comes back at the end with Charles's route lit and `true`.

## One word
**composed**

## Scores
| | |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 8 |
| Use of empty space | 6 |
| Grouping | 7 |
| Tempo | 7 |
| Ending | 8 |
| Pictures | 7 |
| Finish | 6 |
| Overall | 7 |

**Old vs new:** the new page is **much better**.
