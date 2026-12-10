# Round 1: SQLite home page (redesign)

Strip frames: 1 fold (header, version), 2 "replacement for fopen()" table, 3 "590 times as much test code", 4 dark "Billions and billions" list, 5 hex field + "Over one trillion", 6 hex tail + empty band + "public domain" heading, 7 blessing + sponsors, 8 repeated version block + end-of-file footer.

## Answers

1. **The idea.** The home page is laid out as a SQLite database file: it opens on the 16-byte header string `SQLite format 3\000`, each section is a 4096-byte page with its offset in a mono gutter, and it closes at "end of file, offset 28672". That is an idea, not a style.

2. **Reach.** You can see it in frame 1 (header bytes, offset 0 and offset 96), frame 5 (the wall of repeated header hex with one record lit) and frame 8 ("end of file", offset 28672 = 7 x 4096). In frames 2, 3, 4, 6 and 7 it shrinks to a grey caption in the gutter. The fact table (2), the stats list (3), the "Every Android device" list (4) and the sponsor row (7) would work unchanged on any developer-tool site. The idea marks the sections without shaping them.

3. **Figure.** In the squint the figure is the headline `SQLite format 3\000`, a clear single bar. The right-hand Common Links column is a second grey mass almost as tall that pulls against it. Later frames: 2 has one (the fopen() headline); 3 has two of equal weight (headline and the black bar); 4 has none, because twelve list items in two columns all have the same weight; 5 has one (the trillion line), and it is the strongest frame; 6 has none (an empty band and half a heading); 7 has two (the blessing and the logo row); 8 has none.

4. **Emptiness.** On the fold the empty space is scattered: a dead rectangle under the version block (bottom left, about 1000 x 250 px), a gap between the gutter and the column, and the strip under Common Links. None of it is one deliberate shape. Frame 6 is the only quiet frame, but it reads as a hole rather than a rest: a lone rule floats in about 500 px of nothing between the hex field and the "public domain" heading.

5. **Grouping.** Hairline rules do all the work. Every table row in 2 and 3, every list item in 4, and every section break has one, even where 20 px of distance would do. In frame 4 the twelve "Every…" items look like equals but are not: "Every Android device" and "Every Mac" are far bigger claims than "Every instance of Skype". The dimmed "Most…" pair is the only place the hierarchy shows. Worst frame for edges is 3, with five left edges: gutter 64, headline 232, the tick and bar at 232, the stats list pulled back to 64, and the caption at 232. The fact list jumps into the gutter column, which breaks the page's one rule.

6. **Tempo.** It moves. The turn is frame 4 (light to dark). The peak is frame 5 (hex field and "Over one trillion"). Frames 2 and 3 are interchangeable: both are a headline over a ruled two-column fact table with a row of links under it. Frames 6 to 8 lose the momentum, going from hole to blessing to logos to a repeat of the fold.

7. **The ending.** Partly. "end of file / offset 28672" answers "offset 0" well. But the last real block is a copy of the fold's `3055000` version row, so the page repeats its first screen instead of answering it. The footer is a small nav line with the tagline. Nothing at the end is as strong as `SQLite format 3\000`.

8. **Pictures.** There are no images apart from the logo and the sponsor marks. The pictures are typographic: the hex wall (one hand, particular to the subject, good) and the to-scale test bar. The bar fails. The library "short mark" is a 2 px tick you have to hunt for, and the long bar runs straight off the right edge of the viewport, past the margin every other element respects. The logo sits on a white box that shows against the off-white page in frame 1 and on the phone. The sponsor logos are four different hands, which is unavoidable, but they sit in a loose row with uneven optical sizes: Bloomberg's two-part lockup is much taller than Bentley's.

9. **The mark of a person.** The offsets are right: 4096, 8192, 12288, 20480, 24576, and EOF at 28672, which is seven 4 KiB pages. `3055000` is labelled "offset 96, 4 bytes", which is the actual version-number field. Only someone who has read the file-format spec would do that. Also the hex dump's `|SQLite format 3.|` ASCII column, and the single highlighted record in the wall.

10. **Faults.**
    - The test-code bar overflows the right edge (frame 3).
    - The trillion section has no "page 5 / offset 16384" label, so the numbering skips 5 (frames 5 and 6).
    - The blessing breaks "forgive / others" with a widow (frame 7).
    - The logo shows its white background box (frame 1, phone).
    - The version block appears twice (frames 1 and 8).
    - On the phone the hex line wraps as "…74 20 / 33 00", which breaks the 16-byte header in the wrong place. Download and Prior Releases fall below the first screen, and Common Links is gone from the first screen with no sign of where it went.
    - The nav wraps to two rows on the phone (the old page collapsed to "Menu").

11. **Against the old page.** The old page showed everything on one screen: what SQLite is, public domain, latest release, sponsors and the full link tree. This one pushes public domain and sponsors seven screens down and makes the release block smaller. A regular visitor would still know where they are, because the logo, nav bar, tagline and Common Links are all kept in the fold, and that was done well. The new page clearly looks like one person cared about it, and it is the one you would remember tomorrow: "the home page is a database file". The old page is honest but carries no design intent at all.

## Three changes, in order of effect

1. **Make each page section look like the bytes it claims to be.**
   - Redraw the test-code comparison in frame 3 as a grid of 590 small cells with one filled for the library, kept inside the 232 to 1376 column.
   - Set the frame 2 fact table as a schema dump (`CREATE TABLE sqlite (server NONE, setup NONE, …)`).
   - Give each "Every…" item in frame 4 a byte-row in the hex style, scaled by how many copies it stands for.
   - The gutter label should explain each frame, not just caption it.
2. **Make the end answer the opening.** Delete the repeated `3055000` block in frame 8. Close on an end-of-file row set at the fold's headline size (for example, the last bytes of the file, then `EOF`, offset 28672), with the Download button there. The last screen then mirrors `SQLite format 3\000` instead of copying the release row.
3. **Close the hole and fix the sequence.**
   - Cut the empty band and stray rule in frame 6.
   - Fold the public-domain line into the blessing section as one page.
   - Label the trillion section "page 5, offset 16384" so the count doesn't skip.
   - Put frame 3's stat list back on the 232 column.
   - Merge frames 2 and 3 into one ruled table, or vary one of them, so they stop being twins.

## One thing to protect

The fold headline `SQLite format 3\000`, with the grey `\000`, the hex line under it and the "offset 0 / 16 bytes" gutter. It is the whole idea in one line, and it is true.

## One word

poster

## Scores

| | |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 5 |
| Use of empty space | 4 |
| Grouping | 5 |
| Tempo | 6 |
| Ending | 4 |
| Pictures | 5 |
| Finish | 5 |
| **Overall** | **6** |

## Against the old page

Better. The idea and the frame 4–5 peak lift it well above the old page. It loses some at-a-glance density and has finish faults, which keeps it from "much better".
