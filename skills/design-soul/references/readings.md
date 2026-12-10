# Readings: what `look.js` tells you

```
node scripts/look.js <url or file> <outPrefix>
```

It writes the first screen, the whole page, the phone screen, the text, a **squint** (the first screen in grey and blurred), a **strip** (the whole page as a row of small frames, one per screen) and a file of numbers.

The two pictures matter more than the numbers.

## The squint

Open it and answer without looking at the real page.

- What is the one figure? If you cannot say, or there are two, the screen has no dominant.
- Where is the emptiness, and is it one shape?
- In what order do you notice things? Does it match the order written in the score?

## The strip

Open it and answer without reading any text.

- Does anything change from frame to frame, or is it one texture all the way down?
- Can you point to the turn? To the peak? Are they where the score put them?
- Is the motif visible in most frames?
- Do the first frame and the last frame look like a pair?
- Are there three frames in a row you could swap without anyone noticing?

Compare the strip with the beat table row by row. Where they differ, one of them is wrong.

## The numbers

They describe. They point at things to look at. Passing them does not make a page good, and several admired pages miss several of them.

The ranges below were measured with this script in December 2026 on nineteen reference pages (five developer-tool sites, five software sites, five editorial and cultural sites, and four chosen as plain examples of the category default) and on twenty-eight pages built with earlier versions of this skill.

| Reading | What it is | Reference pages | What to do with it |
|---|---|---|---|
| Consolidation | the largest quiet rectangle as a share of all quiet area in the first screen | composed first screens 0.25 to 0.45; centred stacks 0.13 to 0.18 | This one separated composed pages from stacks. Under 0.2, the space is spread round a centred stack: gather it. A full-bleed picture reads low here even when its sky is calm, so check by eye. |
| Largest quiet rectangle | its share of the screen | composed 0.17 to 0.45; stacks 0.08 to 0.14 | The script prints where it is. Is that where the score put the emptiness? |
| Centre of mass, headline offset | where the weight sits left to right | half the reference pages hang the headline left of centre | 0.45 to 0.55 with offset 0 is a centred screen. Is it centred on purpose? |
| Display : body | largest type on the first screen over body size | 1 (one-size pages), 3 to 6 (calm headline), 16 to 19 (two sizes far apart) | Which stance did the score choose? A value near 3.5 with five sizes on screen is the default, not a stance. |
| Type sizes, first screen | distinct sizes | 1 to 5 on most; the busiest reference had 11 | More than five: remove the middle ones. |
| Ground changes | times the page's background jumps in value | 0 to 5 | Earlier builds from this skill had 6 to 13 and read as chopped. Each change is a place to stop. Keep the hard cut for the turn. |
| Density by frame, and its range | share of each frame that is busy | ranges from 0.12 to 0.53 | A range under 0.15 means one texture from top to bottom. Find where the silent beat and the dense beat were meant to be. |
| Value by frame | how light each frame's ground is | varies by brand | Read it as a line. Does it have one dip or one rise where the turn is, or does it flicker? |
| Longest pause : median pause | vertical gaps between things | 1 to 4.3 | Under 1.7, every section has the same padding. Very large values are often a blank capture: look before trusting. |
| Section height variation | spread of section heights | 0.26 to 1.28 | Under 0.3 the sections are near-equal. Is the peak the tallest? |
| Boxes | elements with a border, shadow or own fill | 0 to 85 in the first two screens | Counts vary wildly on good pages, so the number alone means little. Go through them and ask of each whether distance would do the job. |
| Rows of equal items | three or more equal siblings side by side | 0 to 16 | Admired software pages use many, and are stacks where they do. For each row: are these true peers? |
| Left edges per screen | distinct left starts of text | 1 to 3 on most screens | Four or more: find the edges that carry one item each and move those items onto a shared line. |
| Characters per line | running text | 37 to 94 | Outside 45 to 90, fix the measure. |
| Phone overflow | sideways scroll at 390 wide | 0 | Anything else is a bug. |

| Left edges, worst frame | the most distinct left starts of text in any one screen of the page, and which frame | 2 to 4 | Five or more: go to that frame. Indented code is not counted. |
| Dead gaps | bands of a third of a screen or more with nothing in them, and where | 0 to 2, each beside a large figure | For each: what is it framing? If nothing, close it. |
| Ruled rows | lists whose every row carries its own hairline | few | Rows on an even pitch do not need a rule each. |
| Phone header | its height at 390 wide, and whether a menu control or a scrolling row of links is present | under 80 pixels, links reachable | Taller, or links missing: rebuild the header. |
| Faces | the font families the first screen actually rendered in | the ones you chose | If a system fallback is listed, the web font did not load. |

### Reading them for the kind of page

The ranges above came mostly from story pages. For other kinds:

- **A list or index page** reads low on consolidation and density range and high on ruled rows, and that is its nature. Read left edges, characters per line, the phone readings and the squint. Ignore the rest.
- **A page with a full or half-width picture, a pattern ground or a dim background drawing** reads as busy where a person sees calm. Consolidation and the quiet rectangle are unreliable there: use the squint.
- **A page with no pictures** has a density that hardly moves. Its tempo has to come from scale and from how full each screen is; check that in the strip.
- **Ground changes** count picture panels and grounds the old page already had. Count the ones you added.

## What the script cannot see

- Whether the idea is there. No number detects an idea.
- Whether a picture is good.
- Emptiness inside a photograph or painting, reliably.
- Pages that move sideways, pin the screen or reveal on scroll. Capture those by hand and look.
- Anything about the words.
