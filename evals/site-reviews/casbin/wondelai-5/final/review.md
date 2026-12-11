# Review: Apache Casbin home page (redesign)

Strip frames: 1 hero, 2 "Three steps. One call.", 3 dark "Change who can do what without a deploy.", 4 "Authorization, only." + OPA table + models line, 5 "Built at the Apache Software Foundation" + stats + logos, 6 "Add your first row." + footer.

## 1. The idea
With frame 1 covered, the page still says it: permissions are rows of data you add or remove, not branches in your code, and one call checks them. That is a real idea, not a style. The hero makes it something you can touch: a live policy table where switching off a row flips `e.Enforce(...)` from `true`.

## 2. Reach
The idea is visibly at work in frames 1 (the toggling policy table), 2 (the model file and the enforce call), 3 (`AddRoleForUser` / `AddPolicy` writing rows at runtime, and "rows live where your data already lives" with the adapter chips) and 6 ("Add your first row.").
It is only *told*, not shown, after frame 1. Nowhere below the hero does a row actually appear, change or get checked again; frames 2 and 3 show static code.
Frame 5 (licence/badge/stars/languages row, greyscale logo wall) could go on any open-source site unchanged. Most of frame 4 (comparison table, does/does-not lists) is a standard "vs." block; the "Changing permissions: add or remove a row" table row is the only place it touches the idea.

## 3. Figure
Squint, first screen: two figures of nearly equal weight, the three-line serif headline on the left and the pale widget card on the right. The headline wins by a little, and the card is light enough to hold its own without overpowering it. That is an acceptable pairing, but it is two figures, not one.
- Frame 2: several equal weights. Three large violet numerals, three dark code blocks of different heights, plus the headline.
- Frame 3: one figure. The headline "Change who can do what *without a deploy.*" on dark ground; the code box is secondary.
- Frame 4: several. The headline, the four-column table and the big serif "One engine, many models" line compete.
- Frame 5: one figure (the headline), then a flat stats row and a logo row.
- Frame 6: one figure, "Add your *first row.*"

## 4. Emptiness
First screen: the space is scattered. There is a gutter between the headline and the card, a band above the card, a gap under the card beside the install box, and a strip under the hero before the rule. None of it is one shape.
No frame is allowed to be quiet; every section is full width, full content.
Gaps that frame nothing:
- About 120px of bare cream under the three step columns before the dark band (frame 2).
- The lower right of the dark band under the adapter chips (frame 3).
- About 150px after the "choose a model" line before the rule into frame 5 (frame 4).
- In frame 6, the "Get started" button floats alone above the tabs and install box, leaving a dead pocket over the headline.
None of these reads as a failed load, but the ones in frames 2 and 4 are close.

## 5. Grouping
Boxes and rules doing distance's work:
- Frame 2 has a top rule, two vertical column rules and three dark boxes at once. Columns this wide would separate by distance alone.
- Frame 3 boxes the "Hard-coded / With Casbin" pair in a card with an inner rule, boxes the code, and puts a rule between the code and the adapters.
- Frame 4 puts a rule under every item of the does/does-not lists as well as under every table row.
- The stats row in frame 5 has vertical rules between its cells.

Rows of equals that are not equals:
- The three steps in frame 2 are given equal columns, but step 2, the model file, is the heart; its code block is twice the height of step 1's, so the bottoms go ragged.
- The stats row sets "Apache-2.0" and "Passing" in the same big numeral style as "20.5k" and "12". Two of the four are not numbers.
- The logo row runs from a crisp "Tencent" wordmark to an illegible postage-stamp Microsoft mark, and "Honeywell" is orphaned on a second line.

Worst frame for left edges is frame 4, with about seven: the left column, the "does not" column, the `+` and `−` text indents, the table label column, and the Casbin and OPA columns.

## 6. Tempo
The strip moves once. Frames 1 and 2 are light, the turn is frame 3 (the one dark band), and then frames 4, 5 and 6 return to cream. The peak is frame 1; frame 3 is the only frame that rivals it.
Frames 4 and 5 are interchangeable: both are "credibility" sections on cream, with an eyebrow, a serif headline with an italic word, a ruled grid and small print. Swap them and nothing is lost. Frame 2's "1 2 3" is the familiar three-steps block.

## 7. The ending
Set side by side, "Permissions are *rows*, not code." and "Add your *first row.*" answer each other well, with the same voice and the same italic violet, at nearly the same size. That is a real ending, not a note above the footer. It is weakened by what sits beside it: the same install box from the hero, repeated, with the button placed *above* the tabs instead of after the command. The first frame showed rows working; the last only shows a shell command.

## 8. Pictures
The thing itself is shown, and well. The hero's policy table plus enforce result *is* the product, as are the code blocks in frames 2 and 3. There are no made illustrations, which removes the old page's clip-art isometric servers and scales.
The other pictures are borrowed marks. The logo wall is greyscale and uneven in optical size, with Microsoft tiny and Honeywell stranded. The gopher mascot appears only at stamp size in the header.
No text sits on a busy picture, and there are no generated-image faults.
The old page's one honest picture, the role-inheritance graph from the embedded editor (alice → reader → data and so on), is gone, and nothing replaces it as a drawing of how roles chain.

## 9. The mark of a person
The hero widget's footnote: "The example from the Casbin README. Switch off `g, alice…` and watch." The result line also explains itself: "alice has role data2_admin, which may read data2." Someone who knows Casbin chose the README's own RBAC example and the exact row whose removal is instructive.
The small print does the same: "Summarised from Casbin vs. OPA. Also compared: OpenFGA, Cedar, CASL." and "Marks from the 'Who's using Apache Casbin?' list… Star count as shown on that site." The "Casbin does not: authenticate users" column is also a knowing touch.

## 10. Faults
- Phone header: one row, but it holds only the logo and "Get started". There is no menu, so Docs, Models, Editor and GitHub cannot be reached from the header on a phone.
- Phone first screen: the headline and lede say what the page is about, and the widget starts below the fold. The "POLICY.CSV · ROWS" and "CLICK TO SWITCH OFF" labels run into each other.
- Frame 6: the "Get started" button sits above the language tabs, out of reading order.
- Frame 5: Honeywell wraps alone onto a second line, and the Microsoft logo is unreadably small.
- Frame 4: the "does" list has four items and "does not" has two, so the two columns end at very different heights.
- Footer: "Unofficial design concept. Not affiliated with the Apache Software Foundation…" is a note about the mockup, not something written for a Casbin visitor. It is necessary for a concept, but it would not ship.
- Nothing is clipped or broken on desktop.

## 11. Seen before
Yes. Warm cream paper, a condensed high-contrast serif for display with one italic word in violet, mono uppercase eyebrows with a leading dash, a "1 2 3" steps band, one dark band in the middle, a greyscale logo wall, and a closing CTA band in a slightly darker cream. This is the 2024–26 editorial dev-tool template, seen across many developer-infrastructure and AI-tool launch pages. The italic-violet word is used in every headline ("rows", "One", "without a deploy", "only", "Apache", "first row") and has become a tic rather than an emphasis. What lifts it above the template is the hero widget's content, not the shape.

## 12. Against the old page
**What the old page had that this one lost:**
- The full embedded online editor with its role-inheritance graph, which was a real picture of roles chaining.
- The breadth of navigation: Plugins, Blog, Download, language switcher, search, dark mode.
- A much larger adopter wall.
- The animated "for web apps / clouds" line, which, to be fair, was empty.

The new hero widget is a smaller, clearer cut of the editor, so the loss is mostly the graph and the search.

**Would a regular visitor know where they are?** Yes. The gopher-and-shield logo, the name, the violet accent, the README example and the "Get started / online editor" pair are all kept.

**Which shows care, and which is memorable?** The new page plainly looks more like one person cared about it. The old one is a purple-gradient template with centred everything, clip-art illustrations and a logo carousel. The new one is also the one I would remember tomorrow, for "Permissions are rows, not code." and the toggle that turns `true` off.

## Three changes, in order of effect

1. **Carry the hero's live policy table into frames 3 and 6.**
   - In frame 3, replace the static code box and the boxed "Hard-coded / With Casbin" card with the same table receiving `g, bob, editor` and `p, editor, comment, write`. Show `e.Enforce(bob, comment, write)` flipping from `false` to `true`; those are the rows the frame's own code already writes.
   - In frame 6, put one editable row and its enforce result beside "Add your *first row.*", then the install box under it, with the button last.
2. **Merge frames 4 and 5 into one quieter proof section, and close the dead gaps.**
   - Draw "One engine, many models" in the hero's motif: the same policy rows with the `model.conf` matcher line swapping between ACL, RBAC and ABAC, using Casbin's own example models.
   - Keep the OPA table, but drop the per-item rules from the does/does-not lists.
   - Move "Apache-2.0 · OpenSSF Passing" into a text line under the ASF headline, keeping only 20.5k and 12 as numerals.
   - Set the logos in one row at equal optical height.
   - Cut the blank bands after frame 2 and after the models line.
3. **Finish pass.**
   - Give the phone header a menu that reaches Docs, Models, Editor and GitHub.
   - In the hero, draw the `g` row as a small arrow chain, alice → data2_admin → data2, next to the `true` result. This uses the widget's real data and restores the old page's role graph as a picture.
   - Keep the italic-violet accent only on "rows" and "first row", so it means something, and set the other four headlines plain.

## One thing to protect
The hero's live policy table: switch off a row, watch `true` go away, read the one-line reason. It is the idea, the product and the proof in one object. Do not shrink it, decorate it or bury it under a dashboard frame.

## One word
**composed**, narrowly. The idea, the turn and an ending that answers the opening are all present. Frames 4 and 5 slide back toward *stack*.

## Scores (1–10)
| | |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 6 |
| Use of empty space | 6 |
| Grouping | 5 |
| Tempo | 6 |
| Ending | 7 |
| Pictures | 5 |
| Finish | 6 |
| **Overall** | **7** |

## Old vs new
The new page is **much better**.
