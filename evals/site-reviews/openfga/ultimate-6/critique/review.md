# OpenFGA home page (redesign concept): fresh-eyes review

## 1. The idea
With frame 1 covered, the idea is still clear: an authorization check is one question ("can anne view the roadmap?"), and OpenFGA answers it by finding a path through a graph of relationships. This is an idea, not a style.

## 2. Reach
The idea is visibly at work in these frames:
- **1:** the question, with `user:anne` and `document:roadmap` circled in the dot grid.
- **2:** the `canView.js` if-ladder. Each line has a dim dot-bond in its gutter, and only the single `fga.check` line gets a lit green bond.
- **3:** "Types are dots. Relations are the bonds between them." The six use-case icons are drawn as small dot-bond diagrams.
- **5:** the path anne → acme → product → roadmap, `allowed: true`.
- **6:** the same chain with one bond cut, `allowed: false`.
- **8:** "Anne can. Now ask yours." The hero grid comes back with the path drawn.

Content that could be lifted onto any site unchanged:
- **Frame 7:** an 18-logo wall, plus the CNCF paragraph.
- **Frame 4:** the SDK table, about half of it. The fan diagram ties it to OpenFGA only loosely.
- **Frame 9:** the footer.

## 3. Figure
- **Squint, first screen:** the figure is the dot grid as a whole: an even field of texture. The two circled endpoints disappear, so the question is not in the picture, only in the headline. The headline is second.
- **Frame 2:** one dominant thing, the big headline. The code column is secondary, as it should be.
- **Frame 3:** the headline and the model code block share the weight. The icon row is weaker.
- **Frame 4:** several things at equal weight: the headline, the six-row table and the fan.
- **Frame 5:** one dominant thing, the green path. This is the best frame.
- **Frame 6:** no dominant thing. A paragraph and a small grey four-node bar sit on a large dark band.
- **Frame 7:** several things at equal weight: 18 logo tiles, then the quote, then the CNCF line.
- **Frame 8:** one dominant thing, the headline paired with the lit path.

## 4. Emptiness
- **First screen:** the empty space is one shape, a calm band under the hero copy and CTAs on the left. It works.
- **Quiet frames:** frame 5 is allowed to be quiet. There is a wide dark field above and around the path, and it earns that field.
- **Gaps that read as failed loads:** two. About 250px separates the icon row in frame 3 from "works with your code", and it frames nothing. The right half of frame 6's dark band, under the small bar, reads as a diagram that did not render at full size.
- **Frame 7:** the empty right side next to "Their permissions are relationships now, too." is fine.

## 5. Grouping
- **Rules doing distance's job:** the rules between SDK rows in frame 4 do work that spacing alone could do.
- **The band break:** the frame 5/6 change of band colour is right. It marks "the answer".
- **Rows of equal items that are not equals:** the logo wall in frame 7 shows 18 logos as equals, but Grafana is then given a quote. Grafana is also rendered at roughly half the size of the other logos, so the row is not even internally consistent. The six use-case icons in frame 3 are true equals.
- **Worst frame for left edges:** frame 3. The icon labels have a hanging first line: "User groups" starts to the right of its icon, while "permissions" and "objects" wrap back to the column edge. That gives each column two left edges, about 12 across the row, plus the page margin.

## 6. Tempo
The strip moves:
- 1 is the question.
- 2 is the pain.
- 3 and 4 are the mechanism.
- 5 is the turn and the peak: the band goes darker and the path lights up.
- 6 is the counter-beat.
- 7 is the proof.
- 8 is the reprise.

Frames 3 and 4 are interchangeable in shape: text on the left, code or diagram on the right, with a mono eyebrow above. Frame 6 should be a second peak, but it plays as a footnote.

## 7. The ending
Frames 1 and 8 side by side: the last frame answers the first, at the same weight. It uses the same lockup and the same grid, now with the path drawn from anne to roadmap, under "Anne can. Now ask yours." This is a real ending, not a note above the footer. The one weakness is that it repeats the full logo-and-wordmark lockup a second time, which makes it feel slightly copied rather than resolved.

## 8. Pictures
- **The thing itself:** shown, as the authorization model DSL, the `check()` call and its `{"allowed": true}` response. The Playground, which the page promises at localhost:3000, is never shown.
- **One hand:** the made pictures are mostly by one hand: grid, bonds and icons. The fan in frame 4 and the storage tree are a second hand. They use thin straight lines, not the fat rounded bonds, and they are a different cyan.
- **Particular or sticker:** the logo wall is the only sticker.
- **Text on busy pictures:** in frames 1 and 8, the `user:anne` and `document:roadmap` labels sit directly on the dots.
- **Generated-image faults:** none.

## 9. The mark of a person
There are several details only someone who knows the subject would put there:
- "Blocklists: a bond that says no"
- "Public access: everyone, as user:*"
- "ABAC, in CEL"
- the `viewer from parent` line
- "Take one tuple away and the answer changes with it."
- a Grafana quote that names the SQLite storage contribution

The best of these is the `canView.js` ladder (`if (await canViewFolder(user, folder?.parentId))`). It is exactly the recursive mess that people who write permission code recognise.

## 10. Faults
- **Hero labels (frame 1):** the `user:anne` label covers two dots, which show as half-ovals. The `document:roadmap` label slices the top halves off the row of dots above it. The same clipping comes back in frame 8.
- **Fan (frame 4):** the six fan lines do not start at the six SDK rows. They begin about one row too high, the top line at headline level, so the diagram does not connect to the table it illustrates. The fan lines also run through the "HTTP :8080 · gRPC :8081" label.
- **Icon labels (frame 3):** the first lines are indented, while wrapped lines return to the column edge.
- **Logo wall (frame 7):** the Grafana logo is undersized.
- **Phone:** the header is one row (logo, Quick start, Menu), and every main link is reachable through Menu. The first screen shows the question and the grid, but the grid takes about 60% of the screen and pushes the explanation and the CTA below the fold.
- **Maker's notes to themselves:** none seen.

## 11. Seen before
Yes, in part:
- **This year's template:** a dark developer-tool landing page with mono lowercase eyebrows ("today", "works with your code"), text on the left and code on the right, a six-language SDK table and a logo grid. That is the 2024–26 infrastructure-startup page (Vercel, Supabase, Temporal and their imitators). Frames 2, 3, 4 and 7 are built from that kit.
- **Only this subject:** the question headline, and a single grid that becomes the graph of one check and then loses one bond (frames 1, 5, 6, 8). That could only belong to an authorization graph.

## 12. Against the old page
**What was lost:** the old page had a Playground panel, which showed the product as a tool, and "Blazing fast" as a named claim. Both are gone or demoted: speed survives only as a quoted phrase inside a paragraph in frame 4.

**Would a regular visitor know where they are:** yes. The header, the colours and the dot grid are kept.

**Which looks cared for, and which would you remember:** the new page looks far more like one person cared about it. The old page is a stack of eight equal feature cards in a ruled grid. The new one is the page I would remember tomorrow, because of anne and the roadmap.

---

## Critic's four

**1. Novelty.** I have seen the shape before. Frames 2, 3, 4 and 7 are this year's template, as described in section 11. Frames 1, 5, 6 and 8 could only belong to this subject: a question asked of a graph, answered by a path, and un-answered by removing one bond.

**2. Wow.** Frame 5, the lit path from `user:anne` through `organization:acme` and `folder:product` to `document:roadmap` with `allowed: true`. The first screen is close but not quite a wow. Its grid is decorative texture with two circles, and in the squint the question is not in the picture.

**3. Cohesion.** Yes. One object, the anne-to-roadmap check on a dot grid, returns in changed states:
- **Frame 1:** asked. The endpoints are circled and there is no path.
- **Frame 2:** collapsed from an if-ladder into one lit bond.
- **Frame 3:** named ("Types are dots. Relations are the bonds").
- **Frame 5:** answered with a full path.
- **Frame 6:** broken: one bond is dotted and the answer is false.
- **Frame 8:** answered again, as the invitation.

Frames that could be moved or removed without loss: frame 7's logo wall could shrink to a single line with no loss, and frames 3 and 4 could swap order without anyone noticing.

**4. Compelling.** The page wants me to press Quick start and run the docker command. I do feel a reason to. Two moments make me feel it:
- the frame 2 ladder of `if` lines collapsing into one `await fga.check(...)`;
- the frame 6 line "Anne leaves acme. Nothing else is edited, no code is deployed, and the same check returns false, everywhere it is asked."

That line is the reason, and the page then undersells it with a tiny grey bar.

---

## Three changes, in order of effect

1. **Redraw frame 6 as the second state of frame 5, at full size.** Use the same wide grid and the same path, with the anne–acme bond drawn broken or dimmed and `allowed: false` at the size of `allowed: true`. It can follow directly in the same dark band, or as a toggle on frame 5's diagram. Delete the small four-node bar. The page's strongest sentence then gets its peak.
2. **Make the question the figure of the first screen.** Dim the hero grid to the 30–40% level it already uses in frames 5 and 8, so that only `user:anne` and `document:roadmap` stay bright. Move both labels into gaps so they no longer cover or clip dots. The squint should then show two points and a headline, not a texture, and the ending's lit path will read as the answer to that exact picture. On the phone, shorten the grid to about 7 rows so the explanation and CTA reach the first screen.
3. **Draw frame 4's fan in the motif and attach it to the table.** Start each of the six bonds at its SDK row's cyan dot. Use the fat rounded bonds of the grid, not thin lines, and run them into the OpenFGA node. Move "HTTP :8080 · gRPC :8081" clear of the lines, and draw the storage tree the same way. While in this part of the page, cut frame 7's logo wall to one row of the real adopters already shown, at even optical size. Let the Grafana quote be that frame's single dominant thing.

## One thing to protect
The anne-to-roadmap thread: the frame 1 question, the frame 5 path and the frame 8 "Anne can. Now ask yours." The page is built on that single check traced through the grid, and no revision should replace it with generic feature copy.

## One word
**composed**

## Scores

| Measure | Score |
|---|---|
| idea | 8 |
| reach | 7 |
| space | 6 |
| grouping | 6 |
| tempo | 7 |
| ending | 8 |
| pictures | 7 |
| finish | 6 |
| overall | 7 |
| novelty | 6 |
| wow | 7 |
| cohesion | 8 |
| compelling | 7 |

**Against the old page:** much better.
