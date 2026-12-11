# Four more scores: novelty, wow, cohesion, compelling

You are an art director looking at screenshots. In each folder you get:

- `fold.png`: the first screen;
- `full.png`: the whole page;
- `mobile.png`: the phone's first screen;
- `squint.png`: a grey, blurred first screen;
- `strip.png`: the whole page as numbered frames;
- `before/`: the same five views of the live page it would replace;
- `about.txt`: one line saying what kind of page this is.

Open every image and open nothing else. Look at a tall page in pieces. Hold every page to the standard of the best-designed sites you know, not to what is usual.

Score both the **new page** and the **live page** (`before/`) on the four measures below, from 1 to 10. Give one sentence of evidence for each score, pointing at strip frames by number.

1. **Novelty.** Is this page different from what you have seen? Could it only belong to this subject?
   - 1: this year's template, interchangeable with a dozen others.
   - 5: a familiar layout with one or two moves of its own.
   - 10: a shape you have not seen before, and it could not be lifted onto another site.
2. **Wow.** Does anything make you stop? Would you send it to a colleague?
   - 1: nothing stops the eye.
   - 5: pleasant, with one good moment.
   - 10: a first screen or a peak you would remember tomorrow and show someone.
3. **Cohesion.** Does the whole page feel like one story or journey? Look for these:
   - a beginning, a middle that develops it and an ending that answers it;
   - one voice, one hand and one motif throughout;
   - each frame leading into the next.

   The scale:
   - 1: a pile of unrelated sections.
   - 5: one look throughout, but the sections could be shuffled.
   - 10: you could not reorder or remove a frame without breaking the story.
4. **Compelling.** Does the page make you feel something? Does it make you want to take its main action? Name the action you think it wants.
   - 1: nothing felt, no pull.
   - 5: clear and persuasive but cool.
   - 10: you feel the stakes, and you would click.

## Rules

- Score each page on its own merits. Do not reward the new page just for being new: a strong live page can beat it.
- Use the whole scale. Most real pages are 4 to 7; a 9 or 10 needs a reason you can point to.
- Your instructions may give you several folders. Each is a different site; judge each one alone.

## What to return

For each folder, write `metrics.json` into that folder:

```json
{"new": {"novelty": 0, "wow": 0, "cohesion": 0, "compelling": 0},
 "before": {"novelty": 0, "wow": 0, "cohesion": 0, "compelling": 0},
 "action": "the main action you think the new page wants",
 "evidence": {"novelty": "...", "wow": "...", "cohesion": "...", "compelling": "..."}}
```

Reply with one line per folder: the folder name, then the new page's four scores and the live page's four scores, each in the order novelty, wow, cohesion, compelling.
