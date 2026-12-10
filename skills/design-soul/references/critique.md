# Fresh eyes, revision and finish

The person who made a page cannot see it. They see the score. Step 7 puts the page in front of someone who has only the pixels.

## The packet

Put these in `design-soul/critique/` and give the critic nothing else:

- `fold.png`, `full.png`, `mobile.png`, `squint.png`, `strip.png` from `look.js`;
- if this is a redesign, the same five for the old page, in a folder named `before/`;
- one line saying what kind of thing the page is for ("the home page of an open-source authorization library"), with no description of the design.

Do not include the score, the idea, the rules, your own notes, or the readings. The critic is asked what the idea is; telling them would spoil the only test of whether it shows.

## The critic's questions

The critic is an art director looking at screenshots. They answer each question from what they can see, pointing at frames in the strip by number.

1. **The idea.** Cover the first frame of the strip. In one sentence, what is this page's idea? If you can only describe a style, say so.
2. **Reach.** In which frames is that idea visibly at work? List them. In which frames could the content be lifted onto any other site unchanged?
3. **Figure.** In the squint, what is the one figure of the first screen? Then, for each later frame, is there one dominant thing, or several of equal weight, or none?
4. **Emptiness.** Where is the empty space on the first screen, and is it one shape or scattered? Is there any frame that is allowed to be quiet?
5. **Grouping.** Where are boxes, bands or rules doing what distance could do? Which rows of equal items are not really equals? How many left edges does the worst frame have?
6. **Tempo.** Does the strip move? Point to the turn and the peak. Name any run of frames that are interchangeable.
7. **The ending.** Put the first and last frames side by side. Does the last answer the first?
8. **Pictures.** Is every picture made by one hand? Does each show something particular, or is it a sticker? Does any text sit on a busy picture? Any generated-image faults: stray letters, warped objects, a second style?
9. **The mark of a person.** Point to one detail that only someone who knows this subject would have put there. If there is none, say so.
10. **Faults.** Anything broken, clipped, colliding, unreadable, or wrong on the phone.

And, for a redesign:

11. **Against the old page.** What did the old page have that this one lost? Would a regular visitor know where they are? Which of the two looks more like one person cared about it, and which would you remember tomorrow?

Then the verdict:

- **Three changes, in order of effect.** Each one says what to do, not what is wrong: "merge frames 4 and 5 into one comparison drawn in the motif", not "the middle is weak".
- **One thing to protect.** The best thing on the page, which revision must not damage.
- **One word:** *stack* (sections in a pile), *poster* (an idea in the first screen only), *composed* (idea, space and sequence all present), or *restrained* (a small change, rightly).

A critic who finds nothing to change has not looked. Every page gets three changes.

## Revising

Take the three changes in order.

- A change that touches the score (merge, cut, move the turn) is made in the score first, then in the page.
- Do not answer a structural criticism with a detail. "The middle is a pile of equal cards" is not fixed by restyling the cards.
- Do not damage the thing to protect.
- Run `look.js` again and compare the new strip with the old one. If you cannot see the difference in the strip, the revision was cosmetic.

If the verdict was *stack* or *poster*, go round again with a new critic who has not seen the first version. Two rounds is the usual limit; say in the summary how many were run and what the last verdict was.

If you disagree with the critic, you may decline a change, in writing, with the reason. "The score says otherwise" is not a reason: the critic was judging what the score produced.

## When there is no one else

You cannot be your own fresh eyes, and a self-run critique is worth nothing as evidence. Prepare the packet, write `fresh eyes: not run, packet ready` in the summary, and tell whoever called you where the packet is. Then do the next best thing and call it by its name: leave the page, read the strip and squint cold, and answer questions 2, 3, 6 and 7 yourself. Report those answers as a self-check.

## Finish

Before handing over, check each line and record what you found.

**True**
- Every number, name, quotation and claim on the page is on the True list with a source.
- Dated facts carry their date. Placeholders are visible and listed.
- No drawing passes for a screenshot. No logo was redrawn. Made pictures are listed with their prompts.

**Kept**
- Every item on the Keep list is present, at no less prominence than before, or has its named replacement.
- Legal and licence text is whole and visible.
- Every link and action the old page offered on its first screen is still reachable from the new first screen.

**Readable**
- Body text and its ground meet a contrast of 4.5 to 1; large type 3 to 1.
- Keyboard focus is visible on every link and control. Headings are in order. Pictures that carry meaning have text alternatives.
- At 390 wide: no sideways scroll, nothing clipped, tap targets at least 44 pixels, the figure still a figure.
- With reduced motion, everything is still there.

**Whole**
- The page renders from its own folder with no missing files. Fonts load, or the fallback was chosen on purpose.
- No leftover scaffolding: placeholder text, unused sections, default link colours, unstyled controls.
- The builder's lint was run, and its findings are fixed or dismissed with reasons.

## The summary

Write `design-soul/summary.md`, short:

- the idea, in one sentence, and the five rules;
- the story's six sentences, and where the turn and the peak are;
- what was kept, what was cut or merged, and why;
- what the fresh eyes said (their one word, their three changes) and what you changed;
- made pictures and their prompts;
- what was not checked, what is a placeholder, and what you are unsure of.
