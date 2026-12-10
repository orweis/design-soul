# Fresh eyes, round 1: Open Policy Agent home page (redesign)

Strip frames are numbered 1 to 7 as in `strip.png`. Roughly: 1 hero and logos; 2 problem statement and "One language, Rego"; 3 application and Envoy examples; 4 Kubernetes example and the "not limited to yes/no" heading; 5 the AI-agent band; 6 the agent deny verdict, benefits and video; 7 closing call and footer.

## 1. The idea
With frame 1 covered, the idea is that the page is laid out like a policy decision. Each section puts what the service sends on the left and what OPA decides on the right. A hairline spine sits between them and an arrow crosses it. That is an idea, not just a style: "Your service asks. OPA decides. Your service enforces." is drawn as the page's own grid.

## 2. Reach
- **Where the idea works:** frame 1 (live inputs, an arrow to `{"allow": true}`), frames 3 and 4 (three input→policy→verdict examples), and frame 5 (the agent harness, then the red deny reasons). Frame 7 has an arrow into the closing list.
- **Where the content could go on any site unchanged:** the logo wall (bottom of frame 1), the three benefit paragraphs and the video (frame 6), and the Playground/Slack/Contribute rows (frame 7). In frame 6 the arrow points at an ordinary feature list, so the motif is decoration there and does no work.
- **Where the idea breaks:** the spine is missing exactly where it should be strongest. The rule stops at the top of "In your application" and is absent beside all three examples in frames 3–4. It comes back only around empty space.

## 3. Figure
- **Squint:** the four-line headline is the one figure. The `{"allow": true}` verdict is a distant second, and the code column reads as grey texture.
- **Frame 2:** one thing, the headline, but beside a void.
- **Frames 3 and 4:** several things of equal weight (three identical example blocks). Frame 4 has a second, orphaned figure: the large right-column "Policy decisions are not limited to simple yes/no…" heading.
- **Frame 5:** one dominant thing, the red "Tool Bash is not allowed / WebFetch can only load from HTTPS URLs". This is the strongest figure on the page.
- **Frame 6:** two equal things, the video still and the benefit list.
- **Frame 7:** one thing, "Now write the first policy for your own software."

## 4. Emptiness
- **First screen:** the empty space is one shape, a block at the top of the right column above the code (about 270px). It reads as waiting for something, not as a pause, because the code is pushed low to line up with the arrow.
- **Quiet frame:** none is allowed to be quiet on purpose.
- **Gaps that read as a failed load:** two.
  - Frame 2: the whole right column beside "Today policy is often a hard-coded feature…" and "One language, Rego…" is blank for about 800px, with only the spine running down it. It looks like a missing code panel.
  - Frame 4: below the Kubernetes verdict, the spine runs beside an empty left column next to a heading with no body. Then the blue band starts.
- **Before the footer:** about 150px of dead space under the closing list.

## 5. Grouping
- **Boxes and bands:** the blue band around the AI section (frames 5–6) does something distance and the red rule already do. It earns its place only because this is the peak. The three boxed header buttons (Light / Search / Ask AI) are boxes doing what spacing could. They also give the theme toggle the same weight as search.
- **Rows that are not equal:**
  - The three examples are styled as equals but are not. Application and Envoy return a boolean, Kubernetes returns a list of messages, and the agent example returns reasons. That progression is the page's argument, and it is flattened.
  - The logo wall is fine as equals.
  - In frame 7 each resource link ("Play with Rego", "Join us on Slack", "Get started") sits about 500px from its label at the far right edge. The rows fall apart into two columns.
- **Worst frame for left edges:** frame 7 has about five: 64 (headline), 569 (arrow), 621 (spine), 685 (icons), 733 (row labels), plus the right-aligned links. Frame 3 has four.

## 6. Tempo
The strip moves, but unevenly.
- **The turn:** frame 4, where "Policy decisions are not limited to simple yes/no" hands over to the agent band.
- **The peak:** frame 5, the big red deny reasons.
- **Interchangeable frames:** frames 3 and 4 (application, Envoy, Kubernetes) are the same block three times at the same size.
- **After the peak:** frame 6 drops straight into stock benefit copy and a video. It is the deflation between the peak and the ending.

## 7. The ending
- **Weight:** frame 7's "Now write the first policy for your own software" is set at almost the hero's weight and answers "decides for your software" directly. That is right.
- **Right column:** it does not answer the hero. The first frame offers a live policy, and the last offers three link rows with icons, a smaller and more generic thing.
- **The line that does answer:** "Start from `default allow := false`" is buried in body text.

## 8. Pictures
- **The thing itself:** the product is shown, as real Rego, real inputs and real verdicts, and that counts.
- **The one photograph:** the video still of the maintainer. It is a real person and particular, not a sticker. But it has a baked-in lower-third over a busy townscape and no play affordance, so it reads as a photo rather than a video.
- **Everything else:** logos.
- **Generated-image faults:** none.
- **One hand?** No second hand, though the colourful Slack and GitHub icons in frame 7 sit oddly in an otherwise monochrome page.

## 9. The mark of a person
- "Alice is not the owner, and no method was sent." under `{"allow": false}`.
- "A GET to the root path is public, whoever sends it."
- "Change the amount above 1000 and evaluate again."
- The harness described as the Policy Enforcement Point and OPA as the Policy Decision Point.

Someone who knows OPA wrote these.

## 10. Faults
- **Kubernetes verdict (frame 4):** it is set in a bold proportional sans with literal backticks: ``["Costcenter must start `cccode-`; found `engineering`"]``. Every other verdict is monospace. The backticks read as unrendered markdown.
- **Verdict formats differ:** the hero returns `{"allow": true}`, Envoy returns bare `true`, and Kubernetes returns a bracketed string. A visitor cannot tell this is deliberate.
- **Agent form (frame 5):** the WebSearch row's results field ("5") wraps onto its own line under the label and looks broken.
- **KubeCon link (frame 1):** it floats unattached between the hero and the logo wall and belongs to neither.
- **"Light" header button:** it is unclear whether it names the current state or the action.
- **Phone:**
  - The header is one row and Menu is reachable. The first screen says what OPA is and shows the inputs.
  - The vertical arrow from Evaluate stabs through a horizontal rule and lands on the label below. It looks like a collision.
  - The banner takes two lines.
- **Maker's notes:** none to the visitor. The footer disclaimer is honest, not a stray note.

## 11. Seen before
The shape is familiar. A left text column and a right code column split by a hairline, a plain grotesk with a matching mono (Plex-like), and boxed ghost buttons in the header. This is the 2024–26 "technical editorial" template seen on Stripe-docs-style product pages and many devtool landing pages. The motif (arrow across the spine into a verdict) is what lifts it, and only where it is used.

## 12. Against the old page
- **What was lost:**
  - Syntax-highlighted code (the new code is grey monotype and harder to scan).
  - The editable policy: you could Edit the Rego, and now only the inputs are editable.
  - The tabbed examples, which kept four cases in one place.
  - The large Viking-helmet mark, which was the old page's one memorable picture.
- **Would a regular visitor know where they are?** Yes. The survey banner, nav, logo wall, video, benefits and community links are all still there.
- **Which looks cared for?** The new page looks like one person cared about it. It has an argument, a peak and real explanatory sentences. The old page is a centred stack of cards and emoji-style icons.
- **Which would you remember?** The new page, for the red deny reasons.

## Verdict

**Three changes, in order of effect:**

1. **Fill frame 2's empty right column and keep the spine unbroken.** Draw the ask, decide, enforce sequence there, using the hero's own request: the input JSON, OPA, then `{"allow": true}` going back to the service, as three stations on the spine. Then carry the hairline continuously through all three examples in frames 3–4, so the rule the page is built on is present where the decisions happen. That removes the 800px void and the frame-4 gap.
2. **Make the examples an escalating series that leads into the turn.**
   - Set every verdict (hero, application, Envoy, Kubernetes, agent) in one monospace style at one size, and fix the Kubernetes backticks.
   - Order them so the verdict grows from a boolean, to a boolean with a reason, to a list of messages.
   - Move the orphaned "Policy decisions are not limited to simple yes/no or allow/deny answers." to the head of the blue agent band, so it introduces the peak instead of floating beside empty space.
   - Fix the wrapped WebSearch results field while there.
3. **Close the sag after the peak, and give the ending a policy rather than a link list.**
   - Move the video and the three benefit paragraphs out of frame 6, either up beside frame 2's problem statement or down to one line each.
   - Make frame 7's right column a blank starter policy (`package mine` / `default allow := false`) with "Open in Playground". Put Slack and GitHub as a single line under it, each link next to its label.
   - This needs nothing invented: the starter line is already in the closing copy.

**One thing to protect:** the hero's live evaluation. That is the editable inputs on the left, the arrow crossing the spine, the large `{"allow": true}`, and "Change the amount above 1000 and evaluate again." It states the whole idea in one screen and lets the visitor prove it.

**One word:** composed. The idea, a peak and a matching ending are all present, but the middle has holes and the run after the peak sags.

## Scores (1–10)

| Criterion | Score |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 6 |
| Use of empty space | 4 |
| Grouping | 6 |
| Tempo | 6 |
| Ending | 6 |
| Pictures | 4 |
| Finish | 6 |
| **Overall** | **6** |

**Old vs new:** the new page is **much better** than the old one.
