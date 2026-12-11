# Process: agents, the critique, revising, finishing

## Who does what

| Role | Does | Sees |
|---|---|---|
| **Lead** | owns the brief; chooses the idea; builds the peak, the first screen and the ending; revises; writes the summary | everything |
| **Sketcher** (optional, one per candidate) | three rough frames for one candidate idea: first screen, dullest middle section, ending | the Material, Keep, True and Art lists, the three lines, and its one candidate |
| **Builder** (optional, long pages) | the middle sections, from the beat table | the brief and the lead's finished peak, first and last screens |
| **Critic** (required) | reviews the page from screenshots and names three changes | screenshots and the questions only |

Each agent works in a folder of its own. Agents never share a temporary directory.

### Brief for a sketcher

> Make three rough HTML frames for this one idea: the first screen, the middle section named below, and the last screen. Real copy from the True list only; invent no facts. Show the signature object in its opening state on the first frame and answered, with the action beside it, on the last. Rough is right: no polish. Capture each at 1440 wide and the first at 390. Return the files and five lines: what the object is, its three states, what the middle frame does with the dull content, where the idea is weakest, and what it leaves out.

### Brief for a builder

> Build the sections listed, from the beat table. Each answers the objection named, with the proof named, and shows the motif in the state named. Use the tokens and rules already in the page. Do not add a section, a fact, a colour or a typeface. No frame may have the same shape as its neighbour. Return the sections and a list of anything in the table you could not build as written.

## The outside critique

### The packet

Put these in `ultimate-design/critique/` and give the critic nothing else:

- `fold.png`, `full.png`, `mobile.png`, `squint.png`, `strip.png` of the new page;
- the same five for the old page, in `before/`;
- one line saying what kind of page this is ("the home page of an open-source authorization library"), with no word about the design;
- Design Soul's `references/fresh-eyes.md`, whole;
- the four extra questions below.

Never include the brief, the idea, the signature object's name, or your own notes. The critic is asked what the idea is. Telling them spoils the only test of whether it shows.

If Design Soul is not installed, give the critic these in place of `fresh-eyes.md`: What is the page's idea, with the first frame covered? In which frames is it at work, and which could be lifted onto any site? What is the one figure of each frame? Is the empty space one shape or scattered? Does the strip move, and where are the turn and the peak? Does the last frame answer the first? Are the pictures real, particular and by one hand? What is broken, clipped or wrong on the phone? Are there notes on the page written for a maker and not a visitor? What did the old page have that this one lost? Then three changes in order of effect, each saying what to do; one thing to protect; and one word: stack, poster, composed or restrained.

### Four extra questions for the critic

1. **Novelty.** Have you seen this page's shape before? Which frames are this year's template, and which could only belong to this subject?
2. **Wow.** Which one screen would you show a colleague? If none, say so. Is the first screen one of them?
3. **Cohesion.** Is there one object or motif that returns in a changed state? Name each place it appears. Could any frame be moved or removed without loss?
4. **Compelling.** What action does the page want? Do you feel any reason to take it? Point to the line or the moment that makes you feel it, or say the page is cool.

### When you cannot start another agent

You cannot be your own critic, and a self-run critique is worth nothing as evidence.

1. Finish step 6.
2. Prepare the packet.
3. Write `Status: draft, critique packet ready` in the brief and the summary.
4. **Stop, and hand the draft back to whoever called you.** Say: the page is a draft; the packet is at this path; please have a separate agent, given only the packet, write `review.md` there, and send it back to me for one revision.
5. When the review arrives, revise once, and finish.

Do not continue past step 4 by reviewing the page yourself.

## Revising

Take the three changes in order, the first screen first.

- A change to the structure (merge, cut, move the peak) is made in the brief's plan first, then in the page.
- Do not answer a structural criticism with a detail. "The middle is a pile of equal cards" is not fixed by restyling the cards.
- Do not damage the thing to protect.
- Decline a change, in writing, only when it needs an invented fact, removes a kept brand asset, or breaks an Always rule. "The plan says otherwise" is not a reason: the critic was judging what the plan produced. When the critic and this skill's sequence rules disagree about where something sits, the critic wins.
- If the critic's word is *poster* or *stack*, or its answer to extra question 3 is "no", the first change you make is to bring the signature object back at the peak and the ending, whatever else was asked.
- If the word is *restrained*, the page has no visible idea. Go back to step 3.
- Capture again and compare the new strip with the old. If you cannot see the difference in the strip, the revision was cosmetic.

One revision is required. A second round with a new critic is worth running after a verdict of *poster*, *stack* or *restrained*.

## The finish list

Check each line and record what you found.

**True**
- Every number, name, quotation and claim on the page is on the True list with a source.
- No testimonial, price, guarantee, scarcity or urgency that the organisation does not publish.
- Shown answers were run, or the block is labelled an example. No drawing passes for a screenshot. No logo redrawn. No real face generated.

**Kept**
- Every Keep item is present at no less prominence, or has its named replacement.
- Every control and link from the old first screen is reachable from the new one.
- Brand art appears at the opening, the peak and the ending, where the art allows.
- Legal and licence text is whole.

**The four measures**
- The signature object appears three times, in three states, and the third is beside the action.
- With the first frame covered, no frame could be lifted onto another site.
- The first and last frames are a pair of equal weight.
- The internal-problem line is on the page. Each middle section answers a named objection.
- The sameness check still passes on the built page.

**Written for the visitor**
- Search the page text for: "not a real", "illustration", "read on", "as of" (outside a date a visitor expects), "source:", "from the docs", "concept" (outside the footer line), "below", "note:". Remove or rewrite each maker's note.

**Phone, at 390 wide**
- The header is one row, with a menu that opens and reaches every main section.
- The first screen shows the signature object and the action.
- No sideways scroll, nothing clipped, no code or command wrapping into ragged lines, tap targets at least 44 pixels.

**Usable**
- Body text contrast at least 4.5 to 1. Visible keyboard focus on every control. Headings in order. Meaningful pictures have text alternatives.
- With reduced motion, and with scripting off, everything is still there. Scrolling is the browser's own.
- Every working control does something. Failure and empty states were looked at.

**Whole**
- The page renders from its own folder with no missing files. Fonts load, or the fallback is deliberate.
- No placeholder text, unused sections, wrapped or overflowing blocks, or collisions.

## The summary

Write `ultimate-design/summary.md`, short:

- the idea, in one sentence;
- the signature object and where its three states are;
- the one action, and how many exits the old first screen had;
- the objections and the proof used for each, with any left unanswered;
- what was kept, cut, merged or moved, and why;
- the critic's one word and three changes, and what you did about each;
- every made picture, how it was made, and its prompt; any figure you derived, with the arithmetic;
- which skills were used, which were missing, and which of their instructions you overrode;
- status, and what was not checked.
