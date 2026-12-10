# Review: Open Policy Agent home page (redesign), design-soul-4 final

Frames are the seven numbered frames of `strip.png` (about 920 px of the full page each).

## 1. The idea
The page is a decision made in front of you: on the left, what your service sends; down a single vertical spine; on the right, the policy and the answer OPA gives back, so the page itself plays the part of the policy engine. That is an idea, not a style.

## 2. Reach
The idea is visibly at work in frames 1 (live form → arrow → `{"allow": true}`), 2 (ask / decide / enforce drawn as two arrows across the spine), 3 and 4 (Envoy, application and Kubernetes, each input → policy → result), 5 (the agent tool-call widget with its red reasons), and 7 (the empty policy answering `{"allow": false}`).
Frame 6 could be lifted onto any other site unchanged: a headline, a YouTube thumbnail and three benefit paragraphs (Developer productivity / Performance / Audit and compliance). The logo wall at the bottom of frame 1 is also generic, though that is expected.

## 3. Figure
Squint: the one figure is the four-line headline at top left. The mascot and the result `{"allow": true}` on the right are a weaker second voice, and the dark Evaluate button is a small third spot. It reads clearly.
- Frame 2: one dominant thing, the "Today policy is often hard-coded…" headline with its two arrows.
- Frame 3: two of equal weight (Envoy and application). They are equals, and that is the problem (see tempo).
- Frame 4: the red Kubernetes deny message, then the "Policy decisions are not limited…" headline. Two things, but they hand off cleanly.
- Frame 5: one dominant thing, the large red "Tool Bash is not allowed / WebFetch can only load from HTTPS URLs". This is the strongest frame on the page.
- Frame 6: none. The headline, the video and the three benefits all sit at the same weight.
- Frame 7: one: "Now write the first policy…" with its answer.

## 4. Emptiness
First screen: the empty space is one shape, the right half above and around the mascot, held by the spine. It is good space, except that the mascot floats in it with no job. The quiet frames are 2, where the right column breathes between its three labelled steps, and 7. Large gaps that frame nothing: the empty band of pale blue at the top of frame 6 (about 110 px) followed by about 260 px of white before "Security and platform teams". The spine also breaks for a moment near the bottom of frame 6, so the gap into frame 7 looks like something failed to load. On the phone, about 250 px of nothing sits below the Evaluate button's down-arrow before the mascot and policy appear, so the arrow points at a void.

## 5. Grouping
Distance does most of the work, and the page uses almost no boxes. That is right. The one band is the pale blue field in frames 4 to 6. It groups the "not limited to yes/no" agent example, but it starts with a heading stranded alone and ends with empty blue, so the band adds more than distance would. The red rule above "OPA answers deny" in frame 5 earns its place, because it is the moment the answer lands. The row of three examples (Envoy, application, Kubernetes) is presented as equals, and they are equals. The three benefits in frame 6 are not real equals: "Audit and compliance" is the one the agent example sets up, and it gets the same weight as the others. The worst frame for edges is 5, which has four left edges (64 text, 96 checkbox labels, 685 code, 716 code indent). That is disciplined. The small CNCF line and KubeCon link at the top of frame 2 are orphans: they belong to neither the hero nor the argument.

## 6. Tempo
The strip moves. The turn is frame 2 ("Today policy is often a hard-coded feature… Your service asks. OPA decides. Your service enforces."). The peak is frame 5, the red deny reasons at display size. Frames 3 and the top of 4 are an interchangeable run: three examples of the same shape, length and type size, where only the code differs. Frame 6 is a dip after the peak, a generic benefit list that slows the page just before its ending.

## 7. The ending
Set side by side, frame 7 answers frame 1 at the same weight: the same headline size, the same Evaluate → arrow → result, and an empty policy that answers `{"allow": false}` against the hero's `true`, with the caption "Nothing is allowed until a rule says so." It is a real answer, not a note above the footer. The community links (Slack, Contribute) have shrunk to a single sentence under it. That is a fair trade, but they are easy to miss.

## 8. Pictures
The thing itself is shown throughout. For a policy engine, the product is the policy, the input and the decision, and these are on every frame but 6. The only made pictures are the mascot and the maintainer's YouTube thumbnail. The thumbnail is a busy photo with its own name caption burned in, and it is in a different hand from everything else. The mascot in the hero is a sticker: it shows nothing particular, and it repeats the logo in the nav. There are no generated-image faults, because there are no generated images.

## 9. The mark of a person
The Kubernetes example returns the actual message `["Costcenter must start \`cccode-\`; found \`engineering\`"]`. The application example explains its own false: "Alice is not the owner, and no method was sent." The ending's "Nothing is allowed until a rule says so" states default-deny, which only someone who writes Rego would choose as the closing line. The agent section names the harness the Policy Enforcement Point and OPA the Policy Decision Point, which is also insider knowledge used well.

## 10. Faults
- The phone header is one row (logo plus Menu), and the main links sit behind Menu. The first screen shows the headline and the form, so the subject is clear. But the result is pushed far below Evaluate, past a blank gap and a repeated mascot.
- The orphan CNCF/KubeCon lines at the top of frame 2.
- The spine breaks at the frame 6/7 seam.
- The empty blue strip at the top of frame 6.
- "Three of them below, each answer as the Rego Playground returned it: a yes, a no with its reason, and a list of messages" (frame 2) reads half as the maker's note to themselves.
- The code is unhighlighted. That is fine and consistent, but the long JSON inputs in frames 3 and 4 are grey walls.
- Nothing is clipped or colliding.

## 11. Seen before
The two-pane "prose left, code right" structure with a hairline between is the Stripe API reference, and lately many developer-tool landing pages. The neutral grotesque with a mono partner is this year's default. What is not template is the live input form and the arrows that run across the spine, and above all the decision rendered at headline size in red. That big move I have not seen on a policy or infrastructure site.

## 12. Against the old page
Lost:
- The three community cards (Playground, Slack, Contribute), now a single line.
- Syntax colouring.
- The tabs that kept four examples in a compact space; the page is now about 2.5 times longer.
- The old page's mascot and wordmark lockup. The new page puts the mascot alone in empty space, which is weaker.

A regular visitor would know where they are: the same banner, nav, mascot, logo wall, video, Playground links and footer. The new page looks far more like one person cared about it. The old one is a stack of standard parts (centred hero, code box, beige KubeCon pill, emoji-style benefit icons, tabs, cards). The new one is the page I would remember tomorrow, for the red "Tool Bash is not allowed".

## Three changes, in order of effect
1. **Replace frame 6's benefit list with one more decision drawn on the spine.** Turn "Audit and compliance" into the decision-log entry that OPA writes for the agent evaluation just above it: the input, the result and the decision ID in the format OPA really emits, with an arrow from the frame 5 deny. Fold "Developer productivity" and "Performance" into single lines under the headline, and move the video to a text link beside them.
2. **Compress the run in frames 3 and 4 into one frame.** Give Envoy, application and Kubernetes the same three-row rhythm, with the input collapsed to the one or two fields the rule reads and the policy trimmed to the deciding rule ("Open in Playground" keeps the full version). Then let the three results (`true`, `{"allow": false}`, the red costcenter message) line up on one horizontal line as the frame's figure.
3. **Close the dead gaps and drop the floating mascot.**
   - Remove the empty blue strip and the white gap before "Security and platform teams", and keep the spine unbroken into frame 7.
   - Move the CNCF/KubeCon lines from the top of frame 2 down beside the logo wall.
   - On the phone, put the result directly under Evaluate, before the policy.
   - Remove the hero mascot, so the right column opens on "OPA evaluates data.payments…" and the squint reads headline → arrow → answer.

## One thing to protect
The spine with its arrows, and the decision rendered as the headline: above all, the agent widget in frame 5, where the red reasons land at display size.

## One word
**composed**

## Scores
| | |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 7 |
| Use of empty space | 6 |
| Grouping | 7 |
| Tempo | 7 |
| Ending | 8 |
| Pictures | 5 |
| Finish | 7 |
| Overall | 7 |

**Old vs new:** the new page is **much better**.
