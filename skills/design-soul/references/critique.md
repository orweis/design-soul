# Fresh eyes, revision and finish

The person who made a page cannot see it. They see the score. Step 7 puts the page in front of someone who has only the pixels.

## The packet

Put these in `design-soul/critique/` and give the critic nothing else:

- `fold.png`, `full.png`, `mobile.png`, `squint.png`, `strip.png` from `look.js`;
- if this is a redesign, the same five for the old page, in a folder named `before/`;
- one line saying what kind of thing the page is for ("the home page of an open-source authorization library"), with no description of the design.

Do not include the score, the idea, the rules, your own notes, or the readings. The critic is asked what the idea is; telling them would spoil the only test of whether it shows.

## The critic's questions

They are in `references/fresh-eyes.md`, a file written to be handed to the critic whole. Give the critic that file and the packet, and nothing else from this skill.

## Revising

Take the three changes in order.

- A change that touches the score (merge, cut, move the turn) is made in the score first, then in the page.
- Do not answer a structural criticism with a detail. "The middle is a pile of equal cards" is not fixed by restyling the cards.
- Do not damage the thing to protect.
- Run `look.js` again and compare the new strip with the old one. If you cannot see the difference in the strip, the revision was cosmetic.

The usual faults of a revision, from the pages revised so far:

- **The first screen is left alone.** It is the hardest thing to recompose and the critic's first change is usually about it. Do it first.
- **A cut leaves a hole.** After merging or removing a section, read the strip for the gap it left.
- **The fix moves the fault.** Bringing a list into the first screen to shorten the middle scatters the first screen's emptiness. Check the squint after every structural change.
- **An invented fact is slipped in to satisfy the critic.** A critic sees only pixels and may ask for a date, a count or a picture you do not have. Decline that part, in writing.

Then a second critic, who has not seen the first version, looks at the revised page. They answer the same questions. If their word is *stack* or *poster*, or their first change is structural, revise once more. Two rounds is the usual limit; say in the summary how many were run and what the last verdict was.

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
- Every link and action the old page offered on its first screen is still reachable from the new first screen. Check this against the capture when the score is written, not only now: search, language, sign-in and download are the ones that go missing.
- Proof the old page showed (customers' marks, badges, portraits) is present as the real files, or its removal has a reason in the score.

**Readable**
- Body text and its ground meet a contrast of 4.5 to 1; large type 3 to 1.
- Keyboard focus is visible on every link and control. Headings are in order. Pictures that carry meaning have text alternatives.
- At 390 wide: no sideways scroll, nothing clipped, tap targets at least 44 pixels, the figure still a figure. The header is one row and every main link can be reached from it.
- With reduced motion, everything is still there.

**Whole**
- The page renders from its own folder with no missing files. Fonts load, or the fallback was chosen on purpose.
- No leftover scaffolding: placeholder text, unused sections, default link colours, unstyled controls.
- No notes to yourself on the page. Search the text for "not a real", "read on", "as read", "shortened from", "illustrative", "a drawing, not". Each is either rewritten as a label for the visitor or moved to the True list.
- Code and data shown are correct: blocks parse, line numbers count, answers were run or are labelled as illustrations.
- No gap of a third of a screen or more that frames nothing. No screen with more than three left edges, indented code aside.
- The builder's lint was run, and its findings are fixed or dismissed with reasons.

## The summary

Write it as the last section of `design-soul/score.md`, short:

- the idea, in one sentence, and the five rules;
- the story's six sentences, and where the turn and the peak are;
- what was kept, what was cut or merged, and why;
- what the fresh eyes said (their one word, their three changes) and what you changed;
- made pictures and their prompts;
- what was not checked, what is a placeholder, and what you are unsure of.
