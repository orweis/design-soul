# Review: Cerbos home page (redesign)

Frames are the twelve numbered frames of `strip.png`. "Old" means `before/`.

## 1. The idea

Every request passes one gate, and you can see who asked, what they asked for and what answer came back. Identities on the left, the yellow mascot gate in the middle, ✓/✕ answers on the right. This is a real idea, not a style: it is a diagram of what the product does, and the page keeps drawing it again.

## 2. Reach

The idea is clearly at work in:
- **1**: three requests, three answers.
- **4**: the same rows with no gate. Four requests "went through" a dashed empty box labelled "no decision point".
- **5**: the yellow PDP slab is the gate again, with Synapse feeding it and PEP enforcing its answers. Its use-case list is drawn as identity → line → ✓.
- **7**: the policy behind an answer, and Derek's request answered in the playground.
- **9**: the log table replays the hero's requests (customer/view/account, auditor/publish/report, ai-agent/approve/transfer) with ALLOW/DENY and the matched policy.
- **11**: the ending replays the gate, with "AI agent" denied and "You" allowed.

Frame 2's before/after code is close to the idea too, since it shows the scattered if-statements that the gate replaces.

These frames could go onto any other site unchanged:
- **3**: three "For X teams →" columns.
- **6**: a comparison table against "Generic policy engines".
- **8**: two standalone slogans.
- **9**: the bottom half, with its compliance badges and award laurels.
- **10**: testimonials in yellow-ruled boxes.

## 3. Figure

**Squint.** The one figure of the first screen is the headline block. The yellow gate column is a close second: a tall pale slab with the dark mascot in it. They don't fight, because the headline sits top right and the gate sits bottom left, but the gate is the more distinctive of the two and it is the one that's undersized.

**Frame by frame:**
- **2**: one thing, the headline over the split code.
- **3**: none. Three equal columns, then the next headline starts.
- **4**: one thing, the dashed empty gate with four arrows through it. This is the best frame after the hero.
- **5**: one thing, the yellow PDP slab.
- **6**: two of equal weight, the use-case list and the comparison table.
- **7**: one thing, the yellow band, though the policy card and the playground split it 50/50.
- **8**: two equal slogans with nothing under them.
- **9**: one thing, the log table, then a scatter of badges.
- **10**: one thing, the big Salesroom quote, then four equal boxes.
- **11**: one thing, the yellow ending.
- **12**: the footer.

## 4. Emptiness

**First screen.** The empty space is mostly one shape: the top-left quadrant above the gate, beside the headline. It is intentional, but it is a slightly dead rectangle. Nothing sits in it and nothing points into it. The space under the buttons, to the right, is scattered.

**Quiet frames.** Frame 8, "If an agent goes beyond its scope…", is allowed to be quiet, and that's earned in principle.

**Gaps that frame nothing.** The second half of frame 8 is the problem. "Every decision, on the record." sits far left. Its one line of body copy floats far right. Then there is a long gap before the yellow log table it introduces. That gap reads as a section that failed to load.

Two other gaps also frame nothing:
- **Frame 11, top**: the space between the last testimonial and the yellow band.
- **Frame 1**: the yellow hero column runs about 130px below the mascot tile as a bare slab beside the caption "Your IdP says who…".

## 5. Grouping

**Boxes and rules doing what distance could do:**
- The yellow left rules on the "Decided by any model" panel (frame 5).
- The yellow vertical rule splitting the code before/after (frame 2).
- The yellow left rule on every testimonial (frame 10).
- The tinted box around the "after" code (frame 2).
- The yellow dashes inside the identity lines of the use-case list (frame 5). They decorate without meaning anything: no gate stands there.

**Rows of equals that aren't equals:**
- **Use-case list (frame 5)**: "AI agent guardrails" and "Legacy application authorization" are not the same size of story.
- **Three team columns (frame 3)**: they are really one buyer argument cut three ways.
- **Compliance badges (frame 9)**: SOC 2 sits beside DORA as if equally earned. You can't tell which are certifications and which are "supports".
- **Testimonials (frame 10)**: the big quote correctly breaks the row, but the other four are a flat grid.

**Worst frame: 5, with about seven left edges.** They are 72 (heading), 148 ("Access control…"), the right-aligned labels ending at 292, 308 (lines), 452 (use cases), 852 ("Decided by…") and 900 (PEP), plus the centred PDP column. Frame 6 adds 357 and 889 for the table.

## 6. Tempo

The strip moves:
- **Turn: frame 4.** The same rows as the hero, but nothing stops them. "Went through" ×4. Then "Cerbos puts one decision point between every identity and every action."
- **Peak: frame 7.** The yellow band with the readable policy and the playground answer. Frame 9's log table is a second peak that pays off the hero.

**Interchangeable runs:**
- **3 and 6**: generic explainer modules that could swap places.
- **8**: two slogans in a row, either of which could be cut.
- **10 and the top of 11**: testimonials.

Also, the turn at 4 isn't resolved in the motif. Right after "one decision point", the page goes to architecture (5) instead of showing those four requests answered.

## 7. The ending

Side by side, frame 11 answers frame 1 at the same weight. It uses the same composition and the same gate, the headline inverts ("Authorize every identity" becomes "Every identity authorized"), and the line "The same example request, still denied by policy. Yours, allowed." is a real answer, not a note above the footer.

The execution is broken, though:
- The labels in "Try Cerbos" and "Book a demo" sit at the top of their boxes instead of centred.
- Two rows are both labelled "You", which reads like a bug.
- The "Try Cerbos" row's line stops at the mascot, while the "Book a demo" row's line runs straight past it, so one of your two allowed requests skips the gate.

## 8. Pictures

**The product is shown, three times:**
- Code at frame 2.
- A real YAML policy and the Cerbos Hub playground UI at frame 7.
- A decision log at frame 9.

That is the right material for this product.

**One hand.** The diagrams are by one hand (mono labels, thin black rules, green ✓ / red ✕, the mascot tile). The playground screenshot is dark, dense and unreadable at this size. It is the one picture that shows something particular but can't be read, and its own chat bubble is still visible in the corner.

**Stickers:**
- The logo walls (frame 2's "In production at", frame 5's integrations).
- The compliance discs and award laurels (frame 9).

The integrations at least sit where they mean something: identity sources feed Synapse, and SDKs and gateways sit under PEP.

**Text on busy pictures:** none. **Generated-image faults:** none.

## 9. The mark of a person

Several details show someone who knows the subject:
- `agents/tools.go`: `if agent.Scopes.Has("payments") { // TODO: who is it acting for?`
- The request rows "MCP client, for alice" and "Service, old token", and the vertical "no decision point" label.
- The log rows naming the matched policy, down to `resource.leave_request.v20210210/acme.corp`.

Only someone who has written authorization code writes "who is it acting for?" as the TODO.

## 10. Faults

**Broken or clipped:**
- **Frame 11**: the button labels are top-aligned in their boxes, two rows are both labelled "You", and one line passes the gate unbroken.
- **Frame 2**: the "after" code wraps badly (`},` and `"XX125" },` break onto their own lines). The left-hand "before" snippets each start at a different indent (112, 160, 128), which looks accidental rather than staggered on purpose.
- **Frame 2/3**: the caption "Example code." is orphaned at the top of frame 3, far from the code it belongs to.
- **Frame 1**: the yellow column overhangs below the mascot tile.
- **Frame 7**: the playground screenshot's text is illegible, and its UI chat bubble is left in.
- **Frame 1**: the third answer row has no ✕ beside "Transfer". The ✕ sits back on the gate edge while the ✓s sit next to their resources, so the deny looks less designed than the allows.

**Phone:**
- The header is one row (logo, Book a call, Menu), and every main link is reachable through Menu.
- The first screen shows what the page is about: headline, subhead, the "IdP says who" lines, then the diagram just below.
- The gate redraws vertically and still works.

**Maker's notes:** "Unofficial design concept. Not affiliated with Cerbos." in the footer is a note about the mockup, not something for a visitor. "Four example requests, and nothing in the way." and "Three example requests, three answers:" are slightly self-narrating, but acceptable.

## 11. Seen before

The shape is familiar:
- A Poppins-style geometric sans on cream with one brand yellow.
- Mono micro-labels.
- Headline-right, diagram-left, a feature comparison table, a logo strip.
- Alternating full-bleed colour bands.

That is the 2024–26 developer-tool template (Vercel/Linear/Resend descendants). The gate diagram reprised down the page is what lifts it out of the template. The middle (frames 3, 6, 9-bottom, 10) is the template.

## 12. Against the old page

**What the old page lost:**
- Its warmth. The mascot climbing out of a yellow box, the soft gradient hero, colourful product tiles and full-colour logos gave it a friendlier, more consumer-ish charm.
- The tabbed Security/Engineering/IAM hero.
- The proper "Why Cerbos? To control what happens after login" diagram with Identities and Actions boxes. The new page absorbed that diagram into its hero, which is the right steal.

**Would a regular visitor know where they are?** Yes. It has the same headline, mascot, yellow, nav and CTAs.

**Which looks more cared for?** The new page. It argues in order (scattered → gap → one gate → policy → record → proof → you), and it shows the product's own artefacts instead of icon cards. The old page was a pile of rounded-card sections behind a cookie banner.

**Which would I remember tomorrow?** The new one, for frame 4's requests sailing through an empty dashed box.

## Three changes, in order of effect

1. **Resolve the turn in the motif.** Directly after "Cerbos puts one decision point…", redraw frame 4's same four requests through the mascot gate with their answers:
   - salaries ✕
   - transfer for alice ✕
   - old token ✕
   - out-of-scope agent revoked ✕

   Use "Through policy, not a restart." as the caption of that last row. Then delete frame 8's standalone slogan, and set "Every decision, on the record." directly on top of the log table (frame 9) as its heading, with no gap between them.
2. **Fix the closing frame.**
   - Centre the button labels vertically.
   - Run both allowed requests through the gate.
   - Give the two rows distinct labels drawn from the CTAs themselves (for example "You, trying it" / "You, with your team"), so the reprise reads as deliberate.

   While in finishing mode, also fix the "after" code wrap in frame 2, move "Example code." under the code, and trim the hero's yellow column to end with the diagram.
3. **Cut the generic middle down to the motif.**
   - Fold the three "For X teams" columns (frame 3) into the use-case list (frame 5) as one identity → gate → answer list. Group its rows into "AI", "your product" and "older systems" by space, not by equal-weight rows.
   - Remove the decorative yellow dashes and the yellow left rules on the "Decided by" panel and the testimonials, and let distance do the grouping.
   - Separate certified compliance (SOC 2/3, ISO 27001) from frameworks supported, using whatever distinction Cerbos actually states rather than an invented one.

## One thing to protect

The request → gate → answer diagram and its replays: the hero rows, the empty "no decision point" box in frame 4, and the log table that replays the hero's requests with their matched policies. That chain is the page.

## One word

**composed.** The idea, space and sequence are all present, but the middle still slips back into a stack.

## Scores

| | Score |
|---|---|
| Idea | 8 |
| Reach of the idea | 7 |
| Use of empty space | 6 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 7 |
| Pictures | 7 |
| Finish | 5 |
| **Overall** | **7** |

## Old vs new

**Better.** The new page has an argument and a motif that carries down the page. The old page was a competent card stack. The verdict stops short of "much better" because of the generic middle and the broken finish in the ending.
