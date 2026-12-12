# Fresh eyes: Permit.io home page (redesign)

Strip frames are numbered 1 to 10 for the new page and 1 to 13 for `before/`.

## 1. The idea
One permission question, "Can invoice-assistant, acting for Dana, approve invoice 8841?", is asked at the top. Its parts are tagged as agent, human, action and resource, and the page then answers it: in code, as a decision record, three ways, for an agent, and finally with a revoked deny. This is an idea and not only a style. The page is one authorization request followed from start to end.

## 2. Reach
The idea is visibly at work in these frames:
- 1: the question, tagged.
- 2: "The same question, in application code" against "asked of Permit".
- 3: "Can Dana approve invoice 8841, right now?" over the five-step row.
- 4: the decision record, with subject, action, resource, reason and **allow**.
- 5: "Can Dana approve invoice 8841?" answered by RBAC, ABAC and ReBAC.
- 6: the agent version of the question across four enforcement points.
- 7: "Dana's access was revoked. Deny."
- 8: "Can Permit.io pass your security review?"
- 9: "Can you start building on the Community plan? Yes."

The content could be lifted onto any other site in these places:
- The latency bars at the end of frame 5 (a generic benchmark strip).
- The logo wall in frame 8.
- The "Developers first" row of four audiences in frame 10.
- The footer.

## 3. Figure
- **Squint, first screen:** the Akita's face is the figure. The tagged question is second, a grey block of three lines. The dog beats the idea.
- **2:** the fire picture on the first half, then the code pair. Two figures, with the picture winning.
- **3:** the headline and then the five-rule row. The row is five equals by design.
- **4:** the decision card. One figure.
- **5:** the three "Yes, because…" rows. One figure. The bars below it start a second, weaker frame.
- **6:** the magnifying-glass dog and the question are of equal weight.
- **7:** "Deny". One clear figure, the strongest on the page.
- **8:** the 14-box logo grid outweighs the headline.
- **9:** the question and the "Yes." chip, with the golden-gate dog beside them. Roughly one figure.
- **10:** none, which is right for a footer.

## 4. Emptiness
- **First screen:** the emptiness is one shape. It is the dark column under and around the question, with about 100px above the eyebrow and a band below the links. It works.
- **Quiet frames:** frame 5 ("One question. Three ways…") is allowed to be quiet, and it earns that.
- **Gaps that frame nothing:**
  - The right third beside the decision card in frame 4. The card stops at about two-thirds width with nothing beside it.
  - In frame 5, the right-aligned "5.6 ms / 11.3 ms" values sit far from the ends of their bars.
  - Frame 7 has a tall stretch of dark gradient between the agent table and the "Deny" line. Because the line above it ("Dana's access was revoked.") is small and grey, the space reads as a pause that went on too long, not as a drumroll.

## 5. Grouping
- **Boxes, bands and rules doing distance's work:**
  - Every logo in frame 8 sits in its own white box, which gives 14 equal boxes.
  - The four security facts in frame 8 and the five steps in frame 3 each carry a top rule, so the same device is used twice for different jobs.
  - Frame 2's code pair is boxed, which is fair since it is code.
- **Rows of equals that are not equal:**
  - In frame 3's five steps, "Policy decision point" is the product and the other four are context. The orange rule admits this, but the column width does not.
  - In frame 8, "SOC 2 Type II attested" carries more weight with a buyer than "Built on open standards".
- **Worst frame for left edges:** frame 7, with about four. These are the centred "Dana's access was revoked" and "Deny" block, the centred "Restore Dana's access" pill, the left-set Software Factory paragraph and the right-set "Explore" link.

## 6. Tempo
The strip moves.
- **The turn** is frame 6: the question is asked again, but now by an agent across four layers.
- **The peak** is frame 7, the orange "Deny".
- **Interchangeable runs:** frames 3 to 5 are three explanatory beats at the same pace (pipeline, decision record, three models). Frames 4 and 5 could swap places without anyone noticing.
- **The cream frame 8** is a hard brake. It is the only light band, and it is followed by a dark return in frame 9.

## 7. The ending
Frames 1 and 9 are deliberately the same shape: a tagged "Can…?" question on the left and the Akita on the right. Frame 9 answers it with "Yes." and a button, at nearly the same weight. That is a real answer. Then frame 10 adds "Developers first. The rest of the company can finally help." and four audience columns before the footer. That row is a small note above the footer, and it steals the last word from the "Yes."

## 8. Pictures
- **The thing itself:** the product's API is shown honestly through the `permit.check()` call, the decision record and the benchmark. The product's interface (the no-code editor, Elements, the audit log) is never shown.
- **One hand?** Not quite. The hero, the magnifying-glass dog and the gate dog are photoreal Akitas. The frame 2 fire scene is a saturated cartoon illustration in a second style: the "this is fine" meme, with flaming ghosts and a lettered mug.
- **Particular or sticker?**
  - The magnifying glass in frame 6 is a sticker for "inspection".
  - The gate in frame 9 is a sticker for "beginning".
  - Only the hero's collar tag, a purple check, ties a picture to the subject.
  - The collar tag changes shape between pictures: a round purple tag in the hero, a rectangular green check in frame 6, a blue glow in frame 9.
- **Text on busy pictures:** none. Text always sits on a flat dark field, which is good.
- **Generated-image faults:** the lens in frame 6 does not magnify what is behind it, and the mug lettering is mush at full size.

## 9. The mark of a person
The mono labels `agent / human / action / resource` under the hero words. Someone who knows authorization wrote a sentence as a policy request. Close behind:
- the comment `// ...the whole list again, for the agent?` in frame 2;
- the reason line "dana is finance-approver on example-co; amount 4,200 is under her 10,000 limit";
- "Restore Dana's access".

## 10. Faults
- **Frame 6 shows the result before the cause.** The agent table already shows **deny** on all four layers before "Dana's access was revoked" is said. A reader takes it as "agents are always denied", which contradicts the allow in frame 4.
- **The hero pill is frozen in its loading state.** "Asking the policy decision point in your VPC…" sits on the first screen as a spinner and is never answered there.
- **Frame 5 benchmark bars:** the labels, bars and values are spread across the whole width and do not read as one chart.
- **Phone:**
  - The header is one row (logo and hamburger) under the NEW banner, and every link can be reached through the menu.
  - The first screen spends about 500px on the dog photo before the question starts. The question and "Start building" do appear, but the subject only becomes clear in the lower half.
- **Maker's note:** "Unofficial design concept. Not affiliated with Permit.io." sits under the footer. It is a note about the concept, not text for a visitor, and must go before this ships.

## 11. Seen before
The shell is this year's developer-tool template: a dark navy field, one violet accent plus one orange, a geometric grotesk with mono eyebrows, a hero split into text left and art right, a five-step rule row, a 4-up trust row, a boxed logo wall and a four-column audience row. I have seen it at WorkOS, Clerk, Inngest and every Vercel-adjacent launch. The tagged question and the Deny reversal are not template.

## 12. Against the old page
- **What was lost:**
  - The old page showed the product's UI. Its frame 6 had the "Banker" Elements panel with View, Approve, Decline and Archive checkboxes, and that panel is gone.
  - The old page drew the agent passing through gateway, API and database shields (its frames 8 and 12). It also had the morphing-world hero video (castle, then factory, then future city), which was a memorable if vague moment.
- **Would a regular visitor know where they are?** Yes. The nav, the banner, the Akita, the "Runtime Access Control for the AI Era" eyebrow and the purple and orange are all kept.
- **Which looks cared for:** the new page. The old one is 13 frames that pile up sections with a CTA cluster after nearly every one.
- **Which I would remember tomorrow:** the new one, for "Can invoice-assistant, acting for Dana, approve invoice 8841?" and "Deny". From the old one I would remember only "a dog in front of a castle".

**Verdict: the new page is much better.**

---

## Brief questions

1. **Novelty: 6.** I have seen the shape before (see question 11): the dark split hero, the rule rows, the trust row, the logo grid and the audience columns are this year's template. These frames could only belong to this subject:
   - 1, the request parsed into roles;
   - 2, the if/else comment that ends "for the agent?";
   - 4, the decision record with a reason;
   - 6 and 7, revoke the human and the agent stops.
2. **Wow: 7.** I would show a colleague the first screen, the tagged question, and yes, it is the first screen. The "Deny" frame (7) is a close second and would win if the gradient gap above it were shorter.
3. **Cohesion: 9.** One object returns in changed states: the permission question about invoice 8841.
   - 1: asked and tagged, waiting.
   - 2: asked in application code and in `permit.check`.
   - 3: "right now?"
   - 4: answered "allow" with a reason.
   - 5: answered three ways.
   - 6: asked by an agent at four layers.
   - 7: answered "Deny" after revocation, with an offer to restore.
   - 8: turned on Permit ("pass your security review?").
   - 9: turned on the visitor ("Yes.").

   The Akita's collar check is a weaker second motif. Frame 10's audience row and frame 8's logo wall could be moved or removed without loss. The benchmark half of frame 5 could too.
4. **Compelling: 7.** The page wants "Start building". The pull comes from frame 2: the left box growing comment by comment to `// ...the whole list again, for the agent?`, beside the six-line `permit.check()` that "stays the same when the policy grows." A developer who has written that if/else feels it. "Free forever: 1,000 monthly active users, 20 tenants" and the "Yes." chip close the loop. It is more than cool.

## Three changes, in order of effect

1. **Put revocation first in frame 6.** Set "Dana's access was revoked." above the agent table as the event. Show the four layers as **allow** first, then flip each to **deny** with the revocation. Pull the giant "Deny" up close under the table so the gradient gap closes. The turn then reads as cause and effect, not as "agents are always denied".
2. **Answer the question on the first screen and make it the figure.** Replace the frozen "Asking the policy decision point…" pill with the answer from frame 4, set inline: ✓ allow · "dana is finance-approver on example-co; amount 4,200 is under her 10,000 limit". Set the Akita back or crop it narrower so that in the squint the question outweighs the dog. On the phone, put the question above the photo.
3. **End on "Yes."** and redraw or remove what is off-hand.
   - Remove frame 10's "Developers first" audience row, or move it up into frame 3 as the five-step row's caption, so frame 9 is the last thing before the footer.
   - In frame 8, drop the 14 white logo boxes for one unboxed row of marks.
   - Replace the cartoon fire scene in frame 2 with a photoreal Akita in the same hand as the other pictures. Or drop it and let the if/else code box be the frame's figure.

## One thing to protect
The hero question with its mono role tags (`agent`, `human`, `action`, `resource`), and the way that same question returns in a changed state in every frame down to "Yes."

## One word
**Composed**

## Scores (1 to 10)

| Measure | Score |
|---|---|
| Idea | 8 |
| Reach | 8 |
| Space | 6 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 7 |
| Pictures | 5 |
| Finish | 7 |
| **Overall** | **7** |
| Novelty | 6 |
| Wow | 7 |
| Cohesion | 9 |
| Compelling | 7 |

**Redesign against the old page: much better.**
