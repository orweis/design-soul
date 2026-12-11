# Descope home page, redesign: final review

Strip frames: 1 hero; 2 logo band and "Three steps"; 3 the You.com quote; 4 two smaller quotes and "Four kinds of identity"; 5 the four-row table and "Code as much, or as little"; 6 the three ways in, the dark closing band and the footer.

## 1. The idea
Covering frame 1, the idea is: **your login is a flow you redraw, not code you ship, so changing it costs zero lines and zero redeploys.** This is a real idea and not only a style. The hero states it ("Redraw your login. Skip the release.") and the demo acts it out. The app-code box stays the same while the flow changes, and the counters read "0 lines changed / 0 redeploys".

## 2. Reach
- **Idea at work:** frame 1 (the demo), frame 2 (only in words: "The third one repeats", a ↻ glyph and a gradient tick under step 03), frame 3 (the quote "done in 15 minutes" is the idea's payoff from a customer), and frame 6 (the closing line "Your next login change shouldn't wait for a sprint").
- **Could be lifted onto any other site:** frames 4 and 5. The four-row "kinds of identity" table and the three-column "Code as much, or as little" block are standard dev-tool parts. The flow diagram, which is the thing that carries the idea, appears once in the hero and never again.

## 3. Figure
- **Squint, first screen:** the two-line headline is the one figure. The demo panel is a clear second, and the order is right.
- **Frame 2:** two things compete, the black logo band and the "Three steps" headline.
- **Frame 3:** one thing, the giant quote. This is the best frame after the hero.
- **Frame 4:** weak. The two small quotes and the "Four kinds" headline sit at similar weight.
- **Frame 5:** two headlines of equal weight ("Four kinds" ending and "Code as much" starting), so none dominates.
- **Frame 6:** one thing, the dark closing band.

## 4. Emptiness
- **First screen:** the empty space is mostly one L-shape: right of the headline, then down the lower-left under the free-plan note, opposite the demo. It is used well. The headline gets air, and the demo pushes into it from the right and bleeds off the edge.
- **Quiet frame:** frame 3 is allowed to be quiet. The quote sits on a pale sage field with nothing beside it.
- **Failed-load gaps:** none. The roughly 130px under the three steps and the space under the demo caption read as pauses, not holes. Inside the demo, the code column has a dead patch between the counters and the hint text.

## 5. Grouping
- **Boxes and rules doing distance's work:**
  - The hero demo nests boxes inside boxes: a panel, then a code card, then two separate stat cards for two zeros. The two zeros could be one line of type.
  - The three steps and the three ways in each use a black top rule plus vertical hairlines, where column spacing alone would group them.
  - The four-kinds table rules every row, which is acceptable for a table.
- **Rows of equals that are not equals:**
  - Step 03 is the whole point ("repeats"), but it gets the same column as "Start free".
  - "AI agents & MCP servers" is the new, strategic row, and only a tiny NEW tag sets it apart from "Partners".
- **Worst frame for left edges:** frames 4–5 have five:
  - 112: numbers and headline
  - 216: row titles
  - 651: intro paragraph
  - 693: row descriptions
  - 956: third column

  The 651 and 693 edges are a near-miss: the intro and the descriptions should share one edge. In frame 2, the three-step columns at 550 and 956 also miss the 651 edge of the intro above them.

## 6. Tempo
The strip does move.
- **The turn:** the dark logo band at the top of frame 2.
- **The peak:** frame 3, where the "15 minutes" quote is set as large as the hero.
- **Interchangeable run:** frames 2, 4 and 5 reuse one template three times: a two-line display headline on the left, a grey paragraph on the right, a black rule, then numbered items ("Three steps", "Four kinds", "Code as much"). Swap their order and nothing is lost. That is the stack inside an otherwise shaped page.

## 7. The ending
Frame 6 next to frame 1: the last frame answers the first, at the same weight. It uses the same two-tone display headline, now white and grey on near-black, with the same "Start free" and the same free-plan line. "Shouldn't wait for a sprint" rhymes with the hero's "auth eat your sprints".

What it lacks is the picture. The flow that opened the page does not come back to close it. The G2 badges in its place are trophies, not the idea.

## 8. Pictures
- **The thing itself:** only half shown. The hero flow is an illustration, captioned "Illustration of a Descope flow, not a product screenshot". It is honest and well made, but the real console never appears. The old page at least showed the editor (old frame 4).
- **One hand:** yes. The one made picture is by one hand, consistent with the type and the mono labels.
- **Particular or sticker:** the picture is particular: real step names, WEBAUTHN / EMAIL / JWT tags, a real-looking `<Descope flowId>` snippet. The customer logos and G2 badges are real assets.
- **Text on a busy picture:** none.
- **Generated-image faults:** none.

## 9. The mark of a person
The fixed code box beside the changing flow, with the counters "0 lines changed / 0 redeploys". Someone who has shipped auth knows the pain is the redeploy, and this shows that the snippet does not change. "Three steps. The third one repeats." is a writer's line from the same person.

## 10. Faults
- **Wrong direction in the hint:** the demo says "Press a step below", but the "Add a step" chips are *above* it, in the panel header.
- **Demo crop:** the panel bleeds off the right edge at 1440, losing its right border. This reads more as a crop than a bleed, because the card has a rounded left corner and no matching right edge.
- **Phone header:** one row, but it holds only the logo, Log in and Start free. There is no menu, so Product, Docs, Customers and Pricing cannot be reached from the header. The first phone screen does say what the page is about. The demo starts below the fold, and its chip row wraps to two lines with "Reset" stranded on a third.
- **Footer tech list:** frame 6 wraps mid-group, leaving "Swift ·" with a dangling dot at the line end and "React Native · Flutter" orphaned on the next line.
- **Maker's notes:** "Illustration of a Descope flow, not a product screenshot" and the footer's "Unofficial design concept. Not affiliated…" are notes from the maker, not copy for a visitor. They are understandable for a concept, but they would need to go in a real build.

## 11. Seen before
Yes, I have seen this shape before. It is the current dev-tool template:
- **Headline:** a tightly tracked grotesk display with a two-tone headline, black first line and grey second (Vercel, Linear, Resend, Clerk).
- **Labels:** mono uppercase eyebrows with a short coloured rule.
- **Background:** warm off-white, with a black logo band.
- **Sections:** numbered ruled columns.

It is coherent, and it is this year's template. The interactive flow demo is the only move that belongs to Descope.

## 12. Against the old page
- **What the old page had that this one lost:**
  - **The brand teal.** It now survives only in the logo and a gradient hairline.
  - **The dark, glowing atmosphere.** The new page is light.
  - **Connector lines.** On the old page, flow connector lines ran between sections (old frames 1, 5, 9), so the flow motif travelled down the page, crudely but literally.
  - **Content:** an actual editor screenshot, the integrations section, and the auth-methods row (magic links, passkeys, social, One Tap).
- **Would a regular visitor know where they are:** yes, from the logo, nav and customer logos. But the move from dark-teal to light-grey would feel like a different company for a second.
- **Which one looks cared for:** the new page, clearly. It has a single argument, real sentences and a peak. The old page is a stack of twelve centred card grids that all weigh the same.
- **Which one I would remember tomorrow:** the new one, for "Redraw your login. Skip the release." and the "15 minutes" quote.

## Three changes, in order of effect
1. **Carry the hero's flow down the page.**
   - Draw "Three steps" as the same START → node → END spine used in the demo, with step 03 drawn as a loop arrow back into the flow.
   - Draw "Four kinds of identity" as four branches leaving one flow node (Users, Business customers, Partners, AI agents), with AI agents as the live branch, in place of the ruled table.
   - Close the dark ending band with a small version of the flow, its counters still at 0.
2. **Break the repeated section template in frames 2, 4 and 5.**
   - Keep "Three steps" in its current form.
   - Rebuild "Code as much, or as little" as three real code snippets side by side: the `<Descope flowId>` component from the hero, an SDK session call and a REST call, each taken from the quick start and SDK docs. They should be set in the same code card as the hero, so the comparison is shown rather than described.
   - Remove the right-hand grey intro paragraphs. Where a line must stay, align it to the item column's edge (693), not 651.
3. **Restore Descope's teal and fix the demo and phone.**
   - Put the brand teal on the active flow node, the Start free buttons and the ending band's rule, so regulars recognise the company.
   - Change "Press a step below" to "Press a step above".
   - Give the demo panel a real right edge or a deliberate full bleed.
   - Add a menu button to the phone header so Product, Docs, Customers and Pricing can be reached.

## One thing to protect
The hero demo: the flow changes while the app-code box stays the same, under "0 lines changed / 0 redeploys". It is the idea, the proof and the mark of a person in one object. No revision should shrink it, turn it into a static image or move it below the fold on desktop.

## One word
**Poster.** The idea is fully drawn in the first screen and spoken again at the end, but the picture that carries it never comes back, and the middle is the same section three times.

## Scores
| | |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 5 |
| Use of empty space | 7 |
| Grouping | 6 |
| Tempo | 6 |
| Ending | 7 |
| Pictures | 5 |
| Finish | 7 |
| **Overall** | **7** |

## Old page vs new
The new page is **better**. It has one argument, a real peak and an ending that answers the opening, where the old page was a pile of equal card grids. It falls short of much better because it dropped the brand teal, the travelling flow motif and the real product view, and its middle repeats one template.
