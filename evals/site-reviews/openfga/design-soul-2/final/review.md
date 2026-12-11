# Review: OpenFGA home page (redesign concept)

## 1. The idea
With frame 1 covered, the page's idea is this: authorization is a graph you can trace, and the motif is the actual permission path (user:anne, through viewer and parent_folder, to document:new-roadmap) drawn on the dot field, ending in a check that returns `{"allowed": true}`. That is an idea and not just a style. The dot field was already the brand pattern, but here it is made to carry real tuples.

## 2. Reach
- **Idea at work:** frame 1 (the traced paths and the check card), frame 3 (the same tuples rewritten as a tuple ledger beside the DSL, "The field, written down"), and weakly frame 6 (the perspective dot plane, which repeats the pattern but traces no path).
- **Could be lifted onto any site:** frame 2 (a stock Quick Start of terminal plus snippet), frame 4 (a logo wall), frame 5 (a two-column feature list with rules) and frame 7 (the footer). In frames 4 and 5 the motif shrinks to a three-dot eyebrow glyph.

## 3. Figure
- **Squint:** the one figure is the white L-shaped path from anne to folder:planning and down to new-roadmap, together with the team:contoso diagonal. It wins over the wordmark, which is good. The dense dot field all around it fights it, though: the squint shows a grey checkerboard with no calm field.
- **Frame 2:** one dominant thing, the black terminal.
- **Frame 3:** two things of equal weight, the DSL code blocks on the left and the tuple ledger on the right. Neither leads.
- **Frame 4:** none. It is an even logo grid.
- **Frame 5:** none. Five equal rows.
- **Frame 6:** one, the perspective plane.
- **Frame 7:** none (footer).

## 4. Emptiness
- **First screen:** the empty space is a single column-shaped area under the hero copy (left, y≈180–660). Everything else is filled to the edge with dots. Only the left column breathes, and the dots press up against it from below (the bottom-left tangle at y≈700).
- **Quiet frames:** frame 5 is allowed to be quiet, and it reads well.
- **Gaps that look broken:** the band between the hero and "Quick Start" (≈150px of flat dark) and the empty right half of frame 3's heading area (the right of "The field, written down") both read slightly as unfinished. The dark band above the closing plane, before "Since you're here", reads as a gap rather than a pause.

## 5. Grouping
- **Boxes and rules doing distance's work:** the hero check card is boxed when it could sit on the field. The DSL blocks in frame 3 are each boxed, and the tuple ledger is ruled on every row. In frame 5 there are rules between every feature row, where distance alone would do.
- **False equals:** in frame 5, "CNCF Incubation Project" (one line) and "Get Involved" (a call to action) are set as equals of "Model any authorization system", but they are not features. In frame 4, all 21 logos are equal weight, which is honest.
- **Left edges:** the worst frame is frame 3. It has left edges at 64 (copy and code), 648 (ledger rules), right-aligned tuple subjects at ≈930 that make a ragged left at ≈770–860, plus the ledger's right column at 1094. That is four edges.

## 6. Tempo
The strip moves early and then flattens.
- **Turn:** frame 3, where the drawing becomes code.
- **Peak:** frame 1.
- **Interchangeable run:** frames 4 and 5 (logos, then the feature list) could swap without loss.
- **Frame 6:** gives a second lift, but it is a picture, not a payoff.

## 7. The ending
Frame 1 ends in `{"allowed": true}`, a verdict. Frame 6 ends with "Since you're here, you might be interested in some ReBAC resources:" and three pill buttons, sitting above a generated plane. The plane answers the first frame in pattern and at about the same visual weight, which is better than most pages. But it answers in decoration, not in meaning. No path is traced and no check is run. The words are a small note above the footer.

## 8. Pictures
- **The thing itself:** it is shown. The product is the model DSL, the tuples and the check result, and all three appear (frames 1 and 3), drawn in the product's own vocabulary. This is the page's strength.
- **One hand:** mostly. The flat dot grid in frame 1 and the perspective 3D plane in frame 6 are two styles: the plane is soft, shaded and lens-blurred, while the hero is crisp vector.
- **Stickers:** the plane is close to a sticker. It shows no particular relation.
- **Text on busy pictures:** the hero labels (team:contoso, member, user:*) sit directly on dots. They are legible but crowded, and "member" at 798,355 is half on a dot.
- **Generated-image faults:** the plane is credited as generated. Its link segments are inconsistent in thickness, and a few connectors float without dots at the vanishing point. There are no stray letters.

## 9. The mark of a person
The tuple ledger in frame 3 reuses the exact tuples drawn in the hero (user:anne viewer folder:planning, folder:planning parent_folder document:new-roadmap, user:* member team:product). It cites "From the Direct Access guide", and the sentence under it explains why anne can view the roadmap. Only someone who knows ReBAC would make the hero diagram resolve into its own tuples. The `user:*` wildcard node is a nice expert touch too.

## 10. Faults
- **Hero card:** the second button reads "Field is still", which is a clipped or placeholder label and reads as a maker's toggle note. "Tuples from the docs" is underlined like a link but sits beside it as if it were a tab.
- **Footer note:** "Illustration generated for this concept from the openfga.dev pattern." is a maker's note to the reviewer, not visitor copy.
- **Terminal:** the log timestamps are 2022-06-17 on a 2026 page. That is fine as a sample, but it dates the page.
- **Wordmark:** the large "OpenFGA™" in the hero repeats the header logo directly above it.
- **Phone:**
  - The header is one row (logo plus Menu), which is good.
  - The main links are behind Menu.
  - The first screen shows the name, the tagline, two buttons and, below the fold, the start of the anne path, so it does say what the page is about.
  - The phone path's "viewer" and "parent_folder" labels are cut by the white connector strokes.
  - The page loses the check result on the first phone screen.

## 11. Seen before
The dark charcoal page, green-to-cyan gradient, Space Grotesk-style display face, a terminal block, a logo grid, and a rule-separated two-column feature list are the 2023–25 developer-tool template (Vercel, Supabase and many CNCF project sites). The perspective dot-plane closer is a common "network floor" stock move. The traced-tuple hero is its own.

## 12. Against the old page
- **What the old page had that this one lost:**
  - A cleaner hero. The old dot pattern was one clean square block with open space around it, which made a calmer figure.
  - Icons that gave each feature a handle. The new list removed them.
  - A clear "Features" label.
  - The old page was also shorter (5 frames against 7).
- **Would a regular visitor know where they are?** Yes, immediately: the same nav, copy, logo, palette and sections.
- **Which looks cared for, and which would you remember?** The new page looks more like one person cared, because the hero and frame 3 are about authorization, while the old page's pattern was pure decoration. The new one is the page I would remember tomorrow, for the anne path. It is also noisier: the old hero was more composed as an image.

## Three changes, in order of effect
1. **Clear the hero field.** Remove roughly half of the untraced dots in frame 1, especially the bottom-left tangle and the right-hand decorative links. Then only the anne→roadmap path, the team chain and user:bob remain, on a sparse grid. Move the check card onto the field at the end of the path, unboxed, so the figure reads as one path ending in "allowed: true". Delete the "Field is still" button, or give it a real label such as "Show tuples".
2. **Make the ending answer the beginning.** Replace the generated perspective plane in frame 6 with one more traced check, drawn in the same flat hand as frame 1, using a real tuple from the docs (for example user:bob editor document:meeting_notes.doc). End it in the Quick start and GitHub buttons rather than a resource pill row. Move the ReBAC resources into the footer area as plain links, and delete the "Illustration generated…" note.
3. **Merge frames 4 and 5 into one tighter band.** Put the logos as a single quiet row under the feature list, or above it at a smaller size. Pull "CNCF Incubation Project" and "Get Involved" out of the feature rows into one closing line. Drop the hairline rules between features in favour of spacing. Let one feature ("Model any authorization system") lead at a larger size, with a small motif drawing of RBAC/ABAC/ReBAC as three paths.

## One thing to protect
The link between the hero diagram and the frame 3 tuple ledger: the same tuples, drawn and then written down, with the docs citation.

## One word
**poster**. The idea lives in frames 1 and 3, then the page reverts to a stack.

## Scores
| idea | reach | space | grouping | tempo | ending | pictures | finish | overall |
|---|---|---|---|---|---|---|---|---|
| 7 | 4 | 4 | 5 | 5 | 4 | 6 | 5 | 5 |

## Old vs new
**better.** The new page has an idea where the old had decoration, and frame 3 is a real gain. But it is noisier at the fold and still a stack below frame 3.
