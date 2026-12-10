# Composition

Stage 6 plans the whole piece and its opening before anything is built.

## Storyboard the whole

Write the piece as a sequence. For a page, each row is a section. For an app, each row is a state on the critical path. For a document, each row is a spread or a page.

```
# | Question the reader has now | Answer | Evidence shown | Form | Volume | Leaves open
```

- **Question.** What the previous part left unanswered. If two adjacent rows answer the same question, merge them.
- **Evidence.** A real thing from the material inventory. A row with no evidence is a claim, and a claim needs a reason to be there.
- **Form.** Chosen for the evidence. Two measurements want an aligned comparison. A procedure wants a sequence. One striking object wants a whole frame. A decision wants a control. Adjacent rows do not share a form, and the default run of hero, three features, logos, testimonial and call to action is not available.
- **Volume.** Loud, medium or quiet. Mark where the pace slows enough to read. A piece that is loud all the way through has no loud part.
- **Leaves open.** The hook to the next row.

Plan the ending as its own composition. It should return to the idea, not trail off into a sign-up band and a link farm.

Then list the unglamorous places the idea must reach, and the states that must exist: empty, loading, error, success, the 404, the share card, the favicon.

## Keep the content honest

On a redesign every fact, claim, price and link the current piece carries is inventory. Nothing is invented to fill a slot. If a section wants proof that does not exist, change the section. Wording may be tightened from facts already present, and each change is listed for the owner.

## Write the words

Copy is half the design and it has an owner: the lead, at this stage.

- Write every heading and the first-screen lines now, in the voice on the intent card, inside the builder's budgets. Read the headings alone, in order. They should tell the story without the body.
- A headline has a shape of its own and carries a fact or a stance. No line survives that a competitor could use unchanged. Avoid the rebuttal cadence ("Not a tool. A platform.") and any sentence about an enemy that the subject has not said itself.
- Write a welcome, a wait and a recovery line and read them in sequence. The recovery line must still say what happened and what to do.
- On a redesign the existing words are the owner's. Tighten from facts already on the page, never reword legal or consent text, and list every changed line, before and after.

## Inventory the assets

List every picture, mark and moving thing in the plan with its source.

| Source | Use |
| --- | --- |
| Supplied by the user | As given |
| Captured from the real product or site | Preferred for anything that acts as evidence. Use `scripts/capture.js` or the builder's capture tool. |
| The builder's licensed library | Stand-ins in slots the owner's files replace, credited |
| Generated (`scripts/genimage.py`, or the host's image tool) | Illustrative only: atmosphere, texture, an abstract or scenic picture. Never a product screenshot, a person presented as a customer or staff, a place presented as the subject's, or anything a visitor could take as evidence. List each generated image in the delivery so the owner can disclose or replace it. |
| An ask to the owner | When the piece needs a real thing nobody has supplied. Leave a labelled slot. |

Name the one authored motion moment and what it explains, or state that there is none. Everything else uses the builder's defaults and honours reduced motion.

## The hero

The first frame has about five seconds to say what this is, show why this one, and offer the next step. It carries the idea by doing something. Choose the move the subject has earned.

| Move | Earned when | Risk |
| --- | --- | --- |
| **Demonstrate.** The product doing its one job, live or captured in a telling state | The mechanism is the difference and it can be shown truthfully | A faked interface. Capture the real thing or build it at full fidelity and say so. |
| **Invite.** A control the visitor can try in the first frame | The value is felt in seconds of use | A toy that is not the product |
| **Show.** One true image, large | The subject is a place, an object, a person or a moment | Stock, or a picture that could be anyone's |
| **State.** Type as the picture | The position is the difference and the words are strong enough to be looked at | A category claim set large |
| **Index.** The content itself is the first frame | People come for the listing, the archive, the document | Looking unfinished. The system and the type must be exact. |

A sixth move was missing from the first version of this table and its absence showed. **Stage the world**: the subject's own scene, cast, pattern or excess fills the frame and the words sit in it. Earned when the character ledger says amplify. Risk: decoration with no product in view, so the second screen must show the thing.

The move says what the frame does. It does not make the frame worth looking at: see the spectacle rule in `character.md`.

The three sketches at stage 4 are the hero candidates, each built on a different move. The chosen one is rebuilt properly by the builder as the first thing it makes.

**The first-screen gate.** Before any other section is built, the builder's rendered first screen must pass:

- The five-second read: a stranger says what it is, who it is for and what they would do next, and is right.
- The swap test: with the name covered, it could not be a competitor's.
- The idea is visible, and something in the frame leads to the next section.
- The headline, its sentence and the main action are visible without scrolling at 1280 by 800 and in the first screen at 390 wide.
- It does not match the generated baseline, and it is not the demonstration every peer in the category could open on.
- Set beside the old first screen, it is the one a stranger would remember.

A hero that fails goes back to its move, its material or its composition, in that order of suspicion.

**Facts with a date.** A live count, a day's listing or a star total is true only when captured. Print the date beside it, say in the report that the idea depends on a live feed, and name who would have to supply it.

**The idea below the hero.** Before building, mark in the plan each row where the idea shows. Both rounds produced heroes that carry the idea and a middle that is an ordinary feature tour. Two rows in the middle and one ordinary place (footer, 404, empty state) is the minimum.

## Sections and pacing

- Each section has one thing strong enough to be its reason: a figure set large, a picture, the product at work, something to try.
- Vary alignment, density and ground between neighbours. Carry one element across a boundary so that sections join.
- Scroll is the control. Anything essential that depends on hover or on a scripted sequence is treated as unseen.
- Review at three scales. As a thumbnail, trace the order of attention without reading. At natural size, read it aloud and do the task. At detail size, check the edges.

## App screens and documents

An interface used many times a day does not get a hero. The arresting first frame is the one that makes the most urgent item unmistakable. Carry less of the world: its type, its colour meanings, its voice in empty and error states, and the device at most once. A document puts the finding where someone opening it in the middle can find their bearings, and is judged at delivery size and in print.
