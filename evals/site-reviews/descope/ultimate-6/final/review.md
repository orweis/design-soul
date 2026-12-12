# Descope home page redesign: review

## 1. The idea
Cover frame 1 and the page still says one thing: **the whole sign-in journey is a flow of blocks you can see, and the page itself is that flow.** It runs from a START pill and a "Welcome Screen" node (the hero) to an "End / session issued" node (the closing call to action). This is an idea, not a style: the hero is a node in the product's own canvas, its three buttons are the node's outputs, and the last frame is the node where the flow ends.

## 2. Reach
The idea is at work in frames 1, 3, 4, 5, 6–7 (the four START pills wire down into the Flow Note quote and the long rule that drops into the risky sign-in canvas), 8 (the lit risky path, then quotes labelled "Flow Note on Welcome Screen / Single sign-on / OTP"), and 12 (the flow ends at the End node). It drops out in frames 9 (three boxed "Descope Flows / SDKs / REST API" cards, then the framework list), 10–11 (compliance table and Free Forever price card), the logo wall in frame 2, and the footer in 13. Those could sit on any auth vendor's page unchanged.

## 3. Figure
In the squint the one figure is the hero card: a dark slab with the big three-line headline and a bright cyan bar (Sign up). The flow nodes on the right fade into the background, as they should. Later frames:
- 2: one thing, the logo grid, then the "Login is the one screen nobody wants to touch" headline.
- 3: one thing, code on the left against blocks on the right. This is the clearest comparison on the page.
- 4: one thing, the console screenshot. The four-item legend beside it is quieter, which is right.
- 5: one thing, the "choose a method" block with Passkeys wired to End.
- 6: the headline, then four equal START columns. They are meant to be equals here, which is fine.
- 7: two things of equal weight: the large Flow Note quote and the "A risky sign-in takes the long way round" headline.
- 8: one thing, the lit risky path across the full width (the peak).
- 9: none. Code block, three cards and a four-column list share the weight.
- 10–11: two equal cards (compliance, pricing), so no figure.
- 12: one thing, the End card.

## 4. Emptiness
On the first screen the empty space is one shape: an L of dark dotted grid around the hero card. It is widest on the right above the faded flow nodes and on the left around START. It reads as canvas, not leftover space. The quiet frames are frame 5's left column under "Your screens, your brand" and the empty top of frame 10 above "Before you ship it". Two gaps frame nothing:
- In frame 12, the bottom left under the small flow, beside the End card, is about 500px of dark grid with nothing in it.
- In frame 7, a band of dark space sits between the four START columns and the quote, crossed only by a thin rule.

Both read as diagram wiring more than as a failure to load, but the frame 12 hole is the weakest spot.

## 5. Grouping
- **Boxes doing distance's work:** frame 9 boxes three one-line developer quotes ("Descope Flows / SDKs / REST API") when a two-column list would do. In frames 10–11, rules sit under every row inside cards that are themselves boxed.
- **False equals:** the compliance table puts "FedRAMP High Authorized" at the same weight as "HIPAA Compliant", though FedRAMP High is the rare one. In frame 8 the three Flow Note cards are equal, but the databricks one is from a CIO and the others are not. In frame 3 the Linktree and Navan stories are rightly equal.
- **Worst frame for left edges:** frame 7. Its left edges are the START pill (~42px), the vertical rule (~189), the caption line (152), the headline "A risky sign-in…" (~248, off the 152 column every other headline uses), the quote card (~484) and the body copy (~864). That makes six.

## 6. Tempo
The strip moves. It opens dark (1–2), turns light for the argument (3–5), goes back to dark for "who it is for" (6–8), light again for developers and paperwork (9–11), and ends dark (12).
- **The turn:** frame 3, where hand-written login code is set against the same rules as blocks. That is the page's argument.
- **The peak:** frame 8, the full-width lit path through reCAPTCHA, "Is risky?", OTP and End.
- **Interchangeable run:** frames 9–11 (developer cards, framework list, compliance, pricing). Any order would do, and they slow the page just before the ending.

## 7. The ending
Frames 1 and 12 side by side: the first is a "Welcome Screen" node fed by START, and the last is an "End / session issued" node fed by a short flow, with the same cyan Sign up bar and the same "Free up to 7,500 monthly users". "Session issued. Your turn." answers the first frame at full weight, as large as the hero, not as a small note above the footer. It is the best-made ending of any vendor page in this category. The body copy then falls back to the old page's "Ready for liftoff? If you've seen all you need to see…", which is a different, older voice.

## 8. Pictures
The thing itself is shown: the real console in frame 4 ("The Sign Up or In flow in the Descope console"), real code in frames 3 and 9, and a real JWT payload in frame 12. Every made picture is one hand: the same node component with the same coloured square icons (blue screen, violet action, green condition, orange connector) and the same cyan wiring. Each one shows something particular, a specific flow with specific outputs ("Yes: score below 0.5"), not a sticker. No text sits on a busy picture, and there are no generated-image faults. The screenshot in frame 4 is small, and its labels can barely be read at that size.

## 9. The mark of a person
The risky-sign-in flow in frame 8 branches on "Yes: score below 0.5", and the hand-written code in frame 3 holds `riskScore(req) < 0.5`, `// step-up, added later` and `// TODO: passkeys`. Only someone who has kept a login handler alive writes that TODO. The "11 outputs" label on the method block in frame 5 and the `flowId: sign-up-or-in` tag on the hero card are the same kind of detail.

## 10. Faults
- **Desktop:**
  - The Connector legend item in frame 4 ends with two links that break across lines ("Integrations" / "OIDC"), so they read as a stray fragment.
  - The frame 7 headline is off the left column (see 5).
  - The caption "Lit: the path one risky sign-in took" in frame 8 reads like a maker's legend note; "Lit:" is an odd word to lead with.
  - "Ready for liftoff?" in frame 12 clashes with "Session issued. Your turn."
  - In the hero, the right-hand nodes run off the bottom edge of the fold. That is intended, but the reCAPTCHA node is cut mid-card.
  - Nothing collides.
- **Phone:**
  - The header is one row (logo, Sign up, Menu), and every main link is reachable through Menu.
  - The first screen shows START, the Welcome Screen node, the headline, the deck and all three actions, so it is clear what the page is about.
  - The promo bar is shortened ("See how" is dropped) and fills the row edge to edge. It is legible, but it crowds the header.
- **Voice:** the footer's "Unofficial design concept. Not affiliated with Descope." is a note about the concept, not visitor copy. It should not ship.

## 11. Seen before
The dark, dotted-grid canvas with glowing node cards is the look of node-based tools (n8n, Zapier canvas, Retool Workflows, React Flow demos). The typeface is Inter-like grotesque at heavy weight, this year's default. "Code on the left, the same thing as blocks on the right" (frame 3) is a known move. What is less common is making the hero itself a node and the ending its End node. That one move belongs to this product.

## 12. Against the old page
- **What the old page lost:**
  - the Build / Manage / Secure tabs, which carried product breadth;
  - the six use-case cards (now reduced to link labels under the START columns);
  - "Why customers choose Descope" (fast, flexible, future-proof);
  - a separate "We play well with others" integrations section, now one legend item;
  - the Arnie Katz quote;
  - the soft cyan-teal glow of the old hero.

  It gained hard facts the old page lacked: compliance levels, free-tier limits and Pro and Growth prices.
- **Would a regular visitor know where they are?** Yes. The same promo bar, nav, headline wording, logo wall, flow-node visual language, cyan buttons and section titles ("One platform for all your external identities", "Auth that meets devs where they are", "Your users' favorite auth methods just got easier") are all kept.
- **Care and memory:** the old page is a competent template: centred headlines with highlighter-gradient words, rows of icon cards, a carousel, a large empty dark band (old frames 7–8) and a chat bubble over the hero. The new page looks like one person cared about it. It is also the one you would remember tomorrow, for the START-to-End frame and the lit risky path.

## Verdict

**Three changes, in order of effect**
1. **Turn frames 9–11 into one flow.** Make it "what your app sees" in the motif: the frame 9 React snippet as the Welcome Screen's code, with the SDK / REST API choices drawn as three outputs of one "Integrate" block instead of three boxed cards. Set the compliance and free-tier facts as the properties panel of the End node (a side panel of key/value rows, as in a canvas inspector) instead of two generic cards. Put FedRAMP High first and in bold.
2. **Fill or close the frame 12 hole.** Run the small flow at the left of the End card down to its full height, so the wire enters the End node at its heading, and pull the card left to share the column with the flow. Replace "Ready for liftoff? If you've seen all you need to see…" with one sentence in the page's own voice about what the End node gives your app (the JWT that is already shown).
3. **Set frame 7 on the grid.** Move "A risky sign-in takes the long way round" to the 152px column and close the dark band between the START columns and the Flow Note, so the quote sits directly on the wire coming out of "AI agents and MCP servers". In frame 4, put "Integrations" and "OIDC" on their own line as two links. Rewrite the "Lit:" caption as "Highlighted: the path one risky sign-in took".

**One thing to protect:** the START-to-End frame. The hero is a "Welcome Screen" node fed by START with its three actions as outputs, and the page closes on the "End / session issued" node with the same Sign up bar. That frame is the page's idea.

**One word:** *composed*. The middle-to-late run (9–11) is still a stack.

## Scores (1–10)
| Measure | Score |
|---|---|
| Idea | 8 |
| Reach of the idea | 7 |
| Empty space | 6 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 8 |
| Pictures | 7 |
| Finish | 7 |
| **Overall** | **7** |

**Against the old page:** the new page is **much better**. The old page scores about 4 overall: a familiar dark-hero SaaS template with highlighter words, card grids, a carousel, an empty dark band and widgets over the hero. The new page has an idea that runs from the first frame to the last and puts real particulars (code, console, risk score, JWT, prices) where the old page had adjectives.
