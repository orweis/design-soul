# Review: SQLite home page (redesign)

Strip frames: 1 = first screen (hero, shell, intro, Common Links), 2 = SQL Syntax band (SELECT railroad diagram), 3 = "SQLite competes with fopen()." with the 16 header bytes, then Sponsors, 4 = Version 3.55.0 files table and the closing teal panel with footer.

**1. The idea.** SQLite is a small thing that runs right here: the page shows its own artefacts (a live shell, its syntax diagram, the first bytes of its file, its release files) instead of describing it. That is an idea, not only a style, though the hero's look (condensed display type on a dark panel over a mono prompt) is a style too.

**2. Reach.** Visibly at work in frame 1 (the working `sqlite>` prompt under the motto), frame 2 (the railroad diagram drawn as SQLite's own docs draw it) and frame 3 (the hex bytes `53 51 4c ... 00` spelling "SQLite format 3\0"). Frame 4's files table is SQLite-specific but generic in form. Liftable onto any other site unchanged: the Sponsors logo row at the foot of frame 3 and the closing panel's shape in frame 4 (its words are particular, its form is not).

**3. Figure.** In the squint, the one figure is the dark hero block with "Small. Fast. Reliable. Choose any three." Frame 2: one dominant thing, the diagram. Frame 3: one dominant thing, the "fopen()" headline, with the hex strip as a clear second; the Sponsors band below has none. Frame 4: two things of near-equal weight, the files table and the teal closing panel, and the panel wins only by colour.

**4. Emptiness.** On the first screen the empty space is scattered: a strip under the release buttons, a wedge right of the intro text between it and the Common Links box, and the notch where the nav bar runs full width but the hero panel stops at the sidebar. Frame 3's area around the fopen headline is allowed to be quiet and that works. The gaps above the Sponsors rule and between the files table and the closing panel (each roughly 150 px) frame nothing; the second reads as a section that did not load.

**5. Grouping.** The bordered Common Links box does what distance could do; it is the old page's box carried over. The hero panel is a box that also has to hold the nav, so the nav bar and hero fuse into one odd L-shape. Sponsors gets a full-width rule plus a heading when a gap would do. Rows of false equals: the four file rows in frame 4 (the amalgamation is what most visitors want; the doc zip is not its equal), and the four sponsor logos are spaced as equals while Bentley's green shouts over the rest. Worst frame is 1, with about five left edges: logo/intro text at 64, nav text at 80, headline at about 98, prompt at 104, sidebar at 1060/1096.

**6. Tempo.** The strip moves. The turn is frame 2, where the page changes ground to pale blue and the diagram takes over; the peak is frame 3's "competes with fopen()" with the header bytes. After that it slackens: Sponsors and the files table (end of 3, start of 4) are interchangeable and could be swapped without anyone noticing.

**7. The ending.** First and last frames share the dark teal panel, so the colour answers. The weight does not: the hero speaks in huge condensed display type; the ending's "freely give, paying the debt forward" is set in regular body type at about a quarter of that size, with a disclaimer under it. It is a note above the footer, not an answer.

**8. Pictures.** The thing itself is shown three times: the shell, the grammar, the file bytes. Diagram and hex are by one hand, all in the one teal. Faults: the diagram is cropped at the right edge, so "common-table-express" loses its last letters, and its bottom is cut mid-arrow under "FROM table-or-subquery". That reads as a broken crop, not a bleed. The feather logo's glossy gradient is a second, older style beside the flat teal drawing. Sponsor logos are stickers, as logos are. No text sits on a busy picture; nothing generated.

**9. The mark of a person.** The 16 header bytes with spaces drawn as underscores and the final null as `\0`, captioned "Every valid SQLite database file begins with the following 16 bytes." Only someone who knows the file format would put that there. The "competes with fopen()" line beside it is the same kind of knowing.

**10. Faults.** Diagram labels clipped at the right edge and the diagram cut off at the bottom (frames 2-3). The footer line "Unofficial concept for the SQLite home page. Every fact and link is taken from sqlite.org as captured on 9 and 10 December 2026." is the maker's note, not something written for a visitor. Two button languages: the hero's outlined "Run" against the grey default-looking "Download" / "Prior Releases". The nav bar and hero panel widths disagree, making a notch beside the Common Links box. On the phone: the header is one row (Home, Menu, Search) and every main link is reachable through Menu; the first screen shows what the page is about and the shell; but "Run" wraps under the input and sits indented, aligned to nothing, and "Prior Releases" wraps onto its own line below "Download".

**11. Seen before.** The hero is this year's developer-tool shape: tall condensed display face reversed out of a dark rounded panel over a monospace prompt with a Run button; Bun, Deno, Turso and many database start-ups use this move. What saves it is what follows: a full-bleed railroad diagram (closer to json.org or Crafting Interpreters than any template) and the hex header are not things I have seen on a home page.

**12. Against the old page.** The old page lost nothing important but its compactness: everything (pitch, release, sponsors, every common link) fit in one screen of plain hypertext, and that plainness was itself the SQLite character. The new page keeps the logo, the nav, the Common Links box in the same place and the intro text word for word, so a regular visitor knows exactly where they are. The new one looks more like one person cared about the design, and it is the one I would remember tomorrow, for frame 3.

## Three changes, in order of effect

1. Draw the SELECT diagram whole: scale it to fit the content column and run it to its end node, so frame 2 reads as a drawing with every label intact, not a crop cut mid-arrow.
2. Set the closing "freely give, paying the debt forward" line in the hero's condensed display face at near-hero size so the last frame answers the first, close up the empty gap above that panel, and take the "Unofficial concept" note off the visitor's page.
3. Move the 3.55.0 files table up directly under "Latest Release", lead it with the amalgamation row set larger than the other three, restyle Download/Prior Releases in the Run button's outlined style, and drop Sponsors to one quiet grey logo row inside the footer panel.

## One thing to protect

Frame 3: "SQLite competes with fopen()." beside the 16 header bytes spelling "SQLite format 3\0".

## One word

**composed** (idea, space and sequence are present through frame 3; frame 4 slips back into a stack).

## Scores

| Measure | Score |
|---|---|
| Idea | 8 |
| Reach of the idea | 7 |
| Use of empty space | 6 |
| Grouping | 5 |
| Tempo | 6 |
| Ending | 5 |
| Pictures | 7 |
| Finish | 6 |
| Overall | 7 |

## Old page vs this one

This one is **better**: it keeps everything a regular visitor relies on and adds a real idea and a memorable peak, but the cropped diagram, the weak ending and the hero's template look stop it short of much better.
