# Fresh eyes: Descope home page (redesign)

Frames refer to `strip.png` (13 frames); the old page's strip has 12.

## 1. The idea
With frame 1 covered, the page says: **your whole sign-in is one flow of blocks that runs from START to a session token, and this page is that flow.** That is an idea, not a style. The hero is the "Welcome Screen" node (`flowId: sign-up-or-in`, a START pill wired into it, its three buttons acting as the node's outputs). The close is the "End" node, marked "session issued", with a JWT payload.

## 2. Reach
- **The idea is at work in** frame 1 (hero as Welcome Screen node, outputs wired to Magic Link and reCAPTCHA nodes). Frame 3: hand-written `login()` beside "the same journey, as blocks". Frame 4: the real console screenshot plus the Screen/Action/Condition/Connector legend. Frame 5: auth methods as "Sign Up or In / choose a method, 11 outputs". Frame 6: four START pills merging into one wire. Frame 8: the full flow with the risky path lit. Frame 9: `flowId="sign-up-or-in"` in the React snippet, the same id as the hero. Frame 11: the End node.
- **Could sit on any site unchanged:** frame 2 (logo wall), frame 10 (compliance and pricing tables), frames 12–13 (testimonial grid, "We play well with others", footer). Frame 7's quote card wears a "Flow Note" label but is a plain pull quote.

## 3. Figure
- **Squint:** one figure. The hero card, with the bright cyan Sign up bar as its brightest part. The side nodes on the right are rightly dimmed.
- Frame 2: the logo grid; the headline below it belongs to the next frame. Frame 3: two equal things, code and blocks. That is fine here, because the comparison is the point. Frame 4: the console screenshot is dominant. Frame 5: the method block is dominant. Frame 6: none; four equal columns plus a bracket. Frame 7: the quote. Frame 8: the lit flow, clearly dominant. Frame 9: none (code, three boxed options and a framework list all at equal weight). Frame 10: two equal tables. Frame 11: the End card. Frames 12–13: none (nine equal testimonial boxes).

## 4. Emptiness
- **First screen:** the empty space is the dark dot-grid field to the left of the card and above the right-hand nodes. It reads as one L-shaped canvas, not scattered pieces, and the canvas meaning earns it.
- **A quiet frame:** frame 7 (one quote, a lot of dark) is allowed to be quiet, and it works.
- **Gaps that frame nothing:** two.
  - Frame 5: the left column holds a paragraph, then a tall hole, then "Your screens, your brand" stranded at the bottom to match the method block's height. It reads as a missing element.
  - Frames 6→7: the four-START bracket closes into a horizontal rule. Below it, a separate vertical rule runs beside the quote and ends in nothing. A wire that goes nowhere, on a page whose argument is wires, looks like a section that failed to load.

## 5. Grouping
- **Boxes doing distance's work:**
  - The dashed borders on all nine testimonials (frames 12–13).
  - The three bordered "Descope Flows / SDKs / REST API" cards in frame 9.
  - The two bordered tables in frame 10, where the row rules already group.
  - The rule between frame 3's comparison and the Linktree/Navan proof row.
- **False equals:**
  - Frame 6's four audience columns. "Users" and "AI agents and MCP servers" are not the same weight of news; the second is what the headline promises.
  - The nine testimonials (frames 12–13). Databricks and GoodRx get the same box as everyone else.
  - In frame 5, the eleven methods are equal rows. That is honest for a list of outputs, but Passkeys is plainly the one the page cares about and has no emphasis.
- **Worst frame for left edges:** frame 9, with about five: section text, code block, the right-hand option cards, the quote text inside those cards, and the four framework columns.

## 6. Tempo
- **The strip moves.** Dark hero (1) → light problem/argument (2–5) → dark platform and peak (6–8) → light reference (9–10) → dark close (11) → dark tail (12–13).
- **The turn** is frame 3: "Login is the one screen nobody wants to touch", with the hand-written rules (`// TODO: passkeys`) set against four clean blocks.
- **The peak** is frame 8: the whole flow with one risky sign-in's path lit, "Lit: the path one risky sign-in took."
- **Interchangeable runs:**
  - Frames 4 and 5 both explain "it's blocks" and could swap.
  - Frames 9 and 10 are both spec sheets.
  - Frames 12–13 are a tail that comes after the ending has already been played.

## 7. The ending
Side by side, frame 11 answers frame 1 at the same weight, and that is the best structural decision on the page. The START → Welcome Screen card becomes the End card, "session issued", with the token your app receives. The same Sign up bar and "Free up to 7,500 monthly users" are carried through.

Then the page keeps going. A full testimonial wall and an integrations line follow the End node, so the true last frame before the footer is "We play well with others", a small note. The answer is made, then buried. The headline "Ready for liftoff?" is also stock copy carried over from the old page, not written for an End node.

## 8. Pictures
- **The thing itself is shown.** Frame 4 has a real screenshot of the Descope console's Sign Up or In flow. The drawn node diagrams (frames 1, 3, 5, 8, 11) are clearly one hand, in one node style, with consistent icon colours per block type (blue Screen, purple Action, green Condition, orange Connector).
- **Each picture is particular.** These are real block names ("reCAPTCHA Enterprise / Assess", "Yes: score below 0.5"), not stickers.
- **Faults:** no text sits on a busy picture, and there are no generated-image faults. One small drift: the console screenshot is darker and lower in contrast than the drawn nodes, so two renderings of the same thing sit near each other.

## 9. The mark of a person
- `// TODO: passkeys` in the hand-written login function in frame 3: only someone who has maintained an auth codepath writes that.
- Runners-up:
  - The hero's `flowId: sign-up-or-in`, which returns as the React prop in frame 9.
  - The JWT payload with `"amr": ["email"]` in the End card.
  - "Before you ship it: the settings you'll be asked about" framing compliance as the questions security review will ask.

## 10. Faults
- **Dangling wire:** the frames 6→7 rule (see 4).
- **Frame 5 hole:** the stranded "Your screens, your brand" block.
- **Clipped node:** on desktop, the "reCAPTCHA Enterprise / Assess" node in the first screen is cut by the right edge of the viewport. It reads as bleed, but its label is clipped mid-word on narrower desktops.
- **Copy that reads as an internal note:**
  - "There is no separate orchestration layer. The flow is the orchestration." (frame 8) answers an objection the visitor never raised. It reads like a product-team argument.
  - "Believe it or not – implementing password auth also got easier" (frame 5) is leftover jokey copy that contradicts the passkey-forward tone.
- **Phone:**
  - The header is one row (logo, Sign up, Menu), and the first screen says what the page is about.
  - The hero card fills the whole phone screen, and the flow nodes beside it are gone. The START pill and wire survive, so the idea holds, but no second node is visible.

## 11. Seen before
- **Familiar:**
  - Dark navy with a dot grid, Inter, a cyan accent and a node-graph canvas are this year's dev-tool template (n8n, Clerk, Supabase, Vercel-adjacent).
  - The logo wall (2), the alternating light/dark bands, the "Auth that meets devs where they are" SDK block with a framework list (9), the two-table pricing/compliance block (10) and the masonry testimonial wall (12) are all stock.
- **Particular:** making the hero itself a node of the product, and making the CTA the End node with the token. I have not seen that on an auth site.

## 12. Against the old page
- **What the old page had that this lost:**
  - The six-card use-case grid gave ATO prevention and Identity orchestration equal billing; here they are demoted to "Also:" links.
  - The Build / Manage / Secure tabs signalled that there is more than flows (user management, security). This page is almost entirely about Flows.
  - The "Real person here" Slack chat bubble, a human touch, is missing from these screenshots.
- **Would a regular visitor know where they are?** Yes. Same headline, logo, cyan, dark hero and logo wall.
- **Which looks more cared for:** the old page is a generic gradient-and-wave SaaS template, with highlight-underlined words ("endless", "choose Descope"), icon tiles and tabbed cards. The new page looks like one person cared, and it is the one I would remember tomorrow (the hero node and the lit risky path).
- **Verdict:** the new page is **much better**.

---

## Novelty
I have seen the shape before: dark dev-tool page, logo wall, light/dark bands, SDK grid, pricing tables, testimonial wall. Frames 2, 9, 10, 12 and 13 are this year's template. Frames 1, 3, 8 and 11 could only belong to an identity-flow product: the hero as a Welcome Screen node, login code beside blocks, a risky sign-in's lit path, and a CTA that is the End node issuing a JWT.

## Wow
**Frame 8** is the screen I would show a colleague: the whole sign-in flow with one risky sign-in's route lit in cyan through reCAPTCHA → "Yes: score below 0.5" → Verify it's you → OTP → End, while the untaken branches stay dim. The first screen is a close second, and yes, it is one of them. It earns a look because the headline lives inside the product's own node.

## Cohesion
Yes. The flow node, with its START pill, returns in changed states:
- frame 1, Welcome Screen node with START;
- frame 3, blocks replacing code;
- frame 4, real console nodes and legend;
- frame 5, one Action block with 11 outputs;
- frame 6, four START pills merging;
- frame 8, the full flow lit;
- frame 9, `flowId="sign-up-or-in"` in code;
- frame 11, End node, "session issued", with the JWT.

Frames that could be moved or removed without loss:
- Frame 7's quote could move anywhere.
- Frames 12–13 could be cut to three quotes without loss.
- Frame 10 could move earlier or later without anyone noticing.
- Frames 4 and 5 could swap.

## Compelling
The page wants **Sign up** (free up to 7,500 MAU), with Book a demo second. I do feel a reason. The moment is frame 3, where the hand-written `login()` with `// TODO: passkeys` sits next to four clean blocks: any developer who owns a login path recognises that function. Frame 8 seals it with "Move the branch on the canvas; your app doesn't redeploy." The pricing line "Free up to 7,500 monthly users" sitting on the button itself removes the last excuse. This is persuasive, not merely cool.

---

## Three changes, in order of effect
1. **End the page on the End node.**
   - Move the testimonials above the close. Keep three (Linktree is already used, so GoodRx, Databricks and you.com, with their real quotes) and set them between frames 8 and 9, or pin them as "Flow Notes" beside the nodes they describe.
   - Fold "We play well with others" into frame 4's Connector legend entry ("50+ third-party tools").
   - Frame 11, START-to-End answered, is then the last thing above the footer.
   - Rewrite "Ready for liftoff?" as a line an End node would say, for example "Session issued. Your turn."
2. **Connect the dangling wire.**
   - The four START pills in frame 6 merge into a rule that stops. Run that one wire down past the Linktree quote, with the quote hanging off it as a real Flow Note, and into frame 8's START pill.
   - Four kinds of visitor then visibly enter the one flow that gets lit. That closes the gap in frame 7 and makes 6 → 7 → 8 one continuous move.
3. **Close the hole in frame 5 and give the list one lit output.**
   - Move "Your screens, your brand" up under the intro paragraph, so the left column ends when its text ends.
   - Light one output of the 11-output block (Passkeys) in cyan, with its wire leaving the block, the same treatment as frame 8's lit path.
   - Cut "Believe it or not –" from the copy.
   - This uses only content already on the page.

## One thing to protect
The rhyme between the first and the closing screen: the hero as the "Welcome Screen" node (START pill, `flowId: sign-up-or-in`, buttons as outputs) and the close as the "End" node with "session issued" and the JWT. Every revision must keep both ends of that wire.

## One word
**composed** (narrowly: the tail after the ending and the frames 6–7 gap keep it from being fully so).

## Scores
| | |
|---|---|
| Idea | 8 |
| Reach | 7 |
| Space | 6 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 6 |
| Pictures | 7 |
| Finish | 7 |
| **Overall** | **7** |
| Novelty | 6 |
| Wow | 7 |
| Cohesion | 8 |
| Compelling | 7 |

Against the old page: **much better**.
