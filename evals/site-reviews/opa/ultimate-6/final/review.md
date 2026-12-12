# Open Policy Agent home page: redesign review

Strip frames run 1 to 7: (1) hero and the three scattered files; (2) the cream "One file" band with the Rego rule, input.json and `{"allow": true}`; (3) the Playground button and "And it remembers what it said" with the decision-log JSON; (4) "Payments was one question" and the API, Envoy and Kubernetes rows; (5) the AI-agent row, "The question never travels far" and the three deployment diagrams; (6) the diagram captions, the gap, the logo wall, the CNCF line and the closing "Your policy has one home"; (7) the rewritten three files, four community links and the footer.

## 1. The idea
Your authorization rules are scattered across three services in three languages, and OPA pulls them into one Rego file that every service asks. It is told as one worked example: Maria's €740 transfer, followed all the way through. This is an argument, not a style.

## 2. Reach
The idea is at work in frames 1, 2, 3, 6 and 7. Frame 1 shows the scatter, frame 2 gathers it into one file (each line is tagged with the file it came from, `transfer.go:41`, `checks.py:114`, `limits.yaml:9`), frame 3 logs Maria's decision, and frames 6–7 show the same three files rewritten to ask OPA, with `# moved: payments.rego:8`. Frame 4 extends the idea openly ("Payments was one question"), but its rows are generic Playground samples (Bob's pet, Envoy GET) that drop Maria. The deployment diagrams in frame 5 and the logo wall in frame 6 could be moved onto any CNCF project page unchanged. So could the four community links in frame 7.

## 3. Figure
In the squint the one figure is the three-line black headline. The orange "3 rules, 3 services, 3 languages" pull-quote is a weaker second mass, off on its own at the right edge. Later frames:
- **Frame 2:** one dominant thing, the large `{"allow": true}`. This is the best single figure on the page.
- **Frame 3:** the headline and the code panel are roughly equal.
- **Frame 4:** none. There are four rows of equal weight.
- **Frame 5:** the headline, then three equal diagrams.
- **Frame 6:** the closing headline and the big mascot. The logo wall competes with them.
- **Frame 7:** the code triptych, but weakly.

## 4. Emptiness
On the first screen, the empty space is one large shape: the upper-right quadrant above the pull-quote. It is a real shape, but the pull-quote floats low in it without being anchored, so it reads as leftover rather than held. Frame 3's right column beside the decision log is allowed to be quiet, and that works. Frame 6 has about 200px of nothing between the diagram captions and "Already answering at". It frames nothing and reads as a missing section.

## 5. Grouping
- Frame 4 uses hairline rules between the use-case rows where the spacing already separates them.
- Frame 1 puts the three code files in one boxed grey slab with dividers. Fine.
- The logo wall in frame 6 sits on a faint grey band that adds nothing.
- Frame 4's rows look like equals but are not. The AI-agent row has two deny messages and is the most current case; the API row's "the request has no method" is a non-event.
- The three diagrams in frame 5 are drawn as equals, but sidecar is the default and the other two are alternatives.
- Worst frame is 6, with five left edges: the captions, the logo band, the CNCF line with its inline logo and a stray "Apache License 2.0", the KubeCon link, and the closing headline beside the right-aligned mascot.

## 6. Tempo
The strip does move. The turn is frame 2 (scatter becomes one file) and the peak is the `{"allow": true}` in the same frame. After that it slows. Frames 4 and 5 are interchangeable "also" sections: an emoji icon, a two-line headline at left, a paragraph pushed to the right, and a row of examples. Frame 3 follows the same template. Three sections in a row with an identical layout is where the page turns back into a stack.

## 7. The ending
Frame 6's "Your policy has one home." answers frame 1's "Your policy is scattered through your code." in the same type at the same weight, and frame 7 repeats the three files from frame 1, now asking OPA. That is a real answer, not a footnote. It is weakened only because a logo wall, a CNCF line and a KubeCon link are wedged in right before it. After it come four small community links, which read as a footer above the footer.

## 8. Pictures
The thing itself, code and decisions, is shown throughout, which is right for a policy engine. The made pictures are not all by one hand:
- three glossy 3D emoji stickers (magnifier, gear, lightning) carried over from the old page;
- thin monospace box-and-arrow diagrams;
- the flat mascot;
- a Regal icon in frame 7 that renders as an orange bar plus a pale square, and looks like a broken image.

The stickers show nothing particular. The diagrams do show something particular (`:8181`, `svc a`/`svc b`, `function call`). No text sits on a busy picture, and there are no generated-image faults.

## 9. The mark of a person
Each extracted Rego line is tagged with its source `file:line`, and the rewritten `limits.yaml` keeps line 9 as `# moved: payments.rego:8`. The decision log reuses Maria's exact input and adds a bundle revision, ready to "replay next quarter". Only someone who has migrated scattered authz into OPA writes these details.

## 10. Faults
- **Broken Regal icon** (frame 7).
- **Cramped input.json header.** "Maria asks. Try another amount" wraps to three lines in a narrow column, and the editable `740 ,` leaves an odd gap before the comma (frame 2).
- **"Apache License 2.0" sits stranded** next to the CNCF logo (frame 6), and the CNCF line then repeats in the footer.
- **Copy that reads like the maker's notes.** "Bob is not Charlie, and does not need to be." and "The request has no method, so the body fails" read as notes to self, not as copy for a visitor. "Example" as the title of the decision-log panel is also a placeholder.
- **Phone.** The header is one row (logo, Play, Menu), and the main links are reachable through Menu. The first screen states the problem clearly, but the survey bar takes two lines and the code example falls below the fold.
- The pull-quote's orange rule and the survey bar's orange compete for the accent.

## 11. Seen before
The big Inter-style grotesk headline that states a problem, with three code panels in a row, is the Stripe/Vercel/"dev-tool problem-first" landing pattern of the last few years. The cream band and the "headline left, paragraph pushed right" sections are this year's template. What is not template is the argument told through one running example. The type and layout are familiar; the story is the page's own.

## 12. Against the old page
**What the new page lost:**
- The live, evaluable Rego editor in the first screen. Visitors on the old page could press Evaluate without leaving.
- The tabbed interactive examples, where you could edit both input and policy.
- The intro video.
- The plain one-line definition of what OPA is. The new hero never says "policy engine" until frame 4.

**Would a regular visitor know where they are?** Yes. The same nav, logo, survey bar, logos and footer are all there.

**Which looks more cared for?** The new page clearly looks more like one person cared, and it is the one you would remember tomorrow. The old page is a centred logo and slogan, a code box, a pile of feature blurbs and tabs.

## Three changes, in order of effect
1. **Rebuild frame 4 around Maria and cut the row template.** Keep the four real integrations, but have each one ask about the same transfer: the API gateway, the Envoy sidecar in front of payments-api, and the agent that tries to move money. Make the AI-agent row the largest, as the one exception. If those samples do not exist in the Playground, keep the current samples but drop "Bob is not Charlie" and "the request has no method". Instead, say in one line what each rule protects.
2. **Put the live Evaluate back into frame 2.** The old page could already run this exact policy. Make the "Try another amount" box the full-width interactive panel under the Rego file, with the `{"allow": true}` flipping to `false` at 1,500. Give it a readable header on one line.
3. **Clear the run-up to the ending.**
   - Move the logo wall and the KubeCon link below the closing triptych, or into the footer band.
   - Delete the stray "Apache License 2.0" and the duplicate CNCF line.
   - Close the 200px gap after the diagrams.
   - Replace the three 3D emoji stickers with small drawings in the diagrams' monospace line style, or remove them.
   - Fix the Regal icon.

## One thing to protect
The frame 1 → frame 2 → frame 7 chain: the three files with highlighted lines, the one Rego file whose lines are tagged with `transfer.go:41`/`checks.py:114`/`limits.yaml:9`, and the same files rewritten to ask OPA. Above all, protect the big `{"allow": true}`.

## One word
**composed**, though it drifts toward a stack in frames 3–5.

## Scores
| | Score |
|---|---|
| Idea | 8 |
| Reach of the idea | 6 |
| Empty space | 6 |
| Grouping | 6 |
| Tempo | 6 |
| Ending | 7 |
| Pictures | 5 |
| Finish | 6 |
| **Overall** | **7** |

**Against the old page:** the new page is **much better**. It has an argument, a running example and an ending that answers the opening, where the old page had a logo, a slogan and a pile of blurbs. It should win back the old page's live Evaluate.

## Four more scores (novelty, wow, cohesion, compelling)

**New page:** novelty 6, wow 7, cohesion 7, compelling 7.
- **Novelty 6:** familiar dev-tool problem-first layout and type, but the file:line tags and `# moved: payments.rego:8` in frames 2 and 7 could only belong to OPA.
- **Wow 7:** frame 2's huge `{"allow": true}` beside the tagged Rego lines is a moment you would show a colleague.
- **Cohesion 7:** opening (frame 1), turn (2) and answer (6–7) are tightly bound by the Maria example, but frames 4–5 could be shuffled or cut without breaking it.
- **Compelling 7:** you feel the "who may move money?" stakes and want to run the policy.
- **Main action:** run your first Rego policy in the Playground.

**Live page:** novelty 3, wow 3, cohesion 3, compelling 5.
- **Novelty 3:** a centred logo plus slogan, a code box, feature blurbs and tabs (frames 1–2) is a standard open-source project page.
- **Wow 3:** nothing stops the eye except the runnable code box in frame 1.
- **Cohesion 3:** the blurbs, video, tabs and cards in frames 1–3 are a pile that could be reordered freely.
- **Compelling 5:** the live Evaluate and interactive tabs make trying it immediate and persuasive, but cool.
