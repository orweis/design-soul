# Wow: one designed screen, strong as a still

A page earns "show this to someone" from one screen, not from effort spread evenly. Spend the boldness in one place and keep everything else disciplined, so the bold screen reads as an event.

Most people meet the page as a still: a shared screenshot, a first glance before scrolling, a critic looking at a capture. So the technique must work with nothing moving.

## The boldness budget

- **One screen is designed to stop someone.** It is the first screen or the peak. Decide which, and write it in the brief.
- **The other of the two is strong, not loud:** one clear figure, the Look block held exactly.
- **Every other section is calm:** the system, applied with care.

If two screens compete to be the loudest, neither wins. Cut one back.

## Techniques that work in a still

Choose one for the wow screen. Take it from the subject, with a specimen behind it.

| Technique | What it is | Fails when |
|---|---|---|
| **Type as the picture** | one word, number or line from the subject at 60 to 120% of the screen's width, cropped by an edge or crossed by the object | the word is an adjective; it sits alone on a colour band |
| **Data art** | a drawing generated from the subject's own data: every release, every letter, every station, drawn once in SVG | the data is invented; it is a chart with axes and a legend |
| **Colour as an event** | tinted neutrals on every screen, then one saturated field on one screen | the colour already appeared in three sections |
| **The annotated figure** | the real thing, large, with leader lines and small notes pointing at its parts | the notes are marketing lines; the thing is too small to read |
| **Overlap** | type crossing the edge of a picture or plate; the object breaking out of its column | the overlap hides words; everything overlaps |
| **Small multiples** | dozens or hundreds of small consistent marks, one of them different | the marks are decorative and count nothing |
| **The real artefact, huge** | a document, cover, scan or screen the subject owns, at a size where its grain shows | it is a mock-up; it is cropped to chrome |

Two of these may combine on the one screen (data art with an annotation; type crossed by the artefact). Three is noise.

### Spent

These were used so often by pages made with this method that they no longer stop anyone. Avoid them unless a specimen demands one.

- A big number or a pull quote alone on a colour band.
- A hard cut to dark with one enormous word.
- A dark panel ending in a large verdict.

## The first screen is a poster

Whether or not it is the wow screen, the first screen must win a glance.

**Three studies, required.** Before building it, render three compositions of the first screen as rough tiles and capture them: the object dominant with the headline small; the headline dominant with the object crossing it; one full-bleed arrangement. Squint at all three. Keep the one where a single figure wins.

Rules for the kept one:

- **The signature object is the heaviest mass in the squint**, or the headline is and the object crosses it. Never two equals side by side.
- **The largest thing is three to five times the next largest.**
- **The opening state is drawn at full ink.** "Unanswered" must not look unloaded. No blank slots, grey placeholder grids, empty forms or dashed outlines as the main figure. Show the question itself, fully drawn: the request written out, the shelf full with one spine pulled, the route drawn with its last leg open. A visitor should read tension, not absence.
- **The one action is on this screen.**
- **Display type follows the Look block:** at least six times the body size, unless the block states a calm stance in which the object is the figure.

Two quick tests:

- **Delete the visual.** Cover the signature object. If the screen still works as well, the visual is too weak.
- **Hide the navigation.** Cover the header. If you can no longer tell whose page this is, the hierarchy and the brand's presence are too weak.

## The signature object changes each time it returns

The object appears at the opening, the peak and the ending, and each time its **scale or its role** is different.

| Return | Example of a change |
|---|---|
| opening → peak | from a figure beside the headline to the whole screen; from one item to all of them; from outline to filled |
| peak → ending | from the whole to one part held in the hand; from picture to working control; from large to a stamp beside the action |

The ending still answers the first screen, and the pair must be recognisable as a pair. It does not repeat the first screen's composition at the same size.

Between the three, the object's smaller echoes (a divider, a bullet, a margin mark) are the ornament system's job (`ornament.md`).

## Motion, narrowly

Motion is a bonus on top of a page that already works still.

Allowed, at most one of each:

- **one orchestrated load** on the first screen, under a second in total;
- **one scroll-tied change at the peak**, showing the object change state. Use CSS scroll-driven animation or a sticky block. Never take over scrolling;
- **one hover** that clarifies or reveals real data.

Rules:

- Name the motion's purpose in the brief before writing it. "It looks alive" is not a purpose.
- **Every motion rests in a state that is itself a strong still.** The capture at any scroll position must look finished. The resting frame is the most telling one.
- Interface motion under 300 ms, ease-out; animate transform and opacity only.
- All of it switches off under `prefers-reduced-motion`, and the page is complete with scripting off.
- No smooth-scroll library, no scroll hijacking, no custom cursor, no parallax on reading text.

## What goes in the brief

```
## Wow
The wow screen (first screen or peak):
Technique, and the specimen behind it:
First-screen studies (three, one line each) and the one kept:
Opening state at full ink — what is drawn:
How the object changes at the peak and at the ending:
Motion (purpose, resting still) or none:
```
