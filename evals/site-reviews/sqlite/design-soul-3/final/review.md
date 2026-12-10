# Review: SQLite home page, redesign (design-soul-3, final)

Frames refer to the 8-frame strip. Frame 1 = first screen; 2 = "replacement for fopen()" + table; 3 = test code waffle + four facts; 4 = links tail, turn into the dark band, "Billions and billions"; 5 = deployment list + first hex band; 6 = "Over one trillion" + second hex band; 7 = public domain, blessing, sponsors; 8 = `$ sqlite3 ex1.db`, `^D`, footer.

## 1. The idea
The home page is laid out as a SQLite database file: a margin of byte offsets ("offset 0 / 16 bytes / the name", "page 2 / offset 4096", "end of file"), opening on the literal sixteen-byte header `SQLite format 3\000` and closing on the command that creates a new file. That is an idea, not just a style.

## 2. Reach
The idea is visibly at work in frames 1, 2, 3, 4, 5, 6 and 8. The offset margin runs all the way down. The hex band in 5 and 6 is the header repeated. The table in 2 is set as field/value/description rows. The "end of file / your file" ending in 8 closes the loop. Frame 7 is the weak one. The blessing is SQLite's own text, but the sponsor row under it could be lifted onto any open-source site unchanged. The four-fact grid in frame 3 (100%, 2004-06-18, 2050, LoC) is generic stat-tile layout too.

## 3. Figure
In the squint, frame 1's figure is the big monospace `SQLite format 3\000`. It is clear. The grey column of Common Links on the right is the only rival, and it is fainter.
- Frame 2: one figure, the "fopen()" statement. The table supports it.
- Frame 3: one figure, the waffle of 590 grey squares and the one blue one. The 2x2 facts under it are four equals.
- Frame 4: one figure, the "Every Android device / iPhone / Mac / Windows" stack. The small two-column list under it is subordinate.
- Frame 5: the hex band dominates. The tail of the list is a footnote.
- Frame 6: "Over one trillion" dominates. The second hex band then competes with it.
- Frame 7: several things of equal weight: the public-domain statement, the blessing, the sponsor logos.
- Frame 8: one figure, `$ sqlite3 ex1.db`.

## 4. Emptiness
On the first screen the empty space is one L-shaped area under the third offset row (from y≈620 down), wrapped by the sidebar list. It is one shape, not scattered. But below the fold it keeps going: about 400px of blank main column until the page 2 rule, there only because the sidebar is long. That gap frames nothing and reads a little like a section that failed to load. Frame 8 is allowed to be quiet: `^D` and then air before the footer, and that is right. The 150–200px gaps between "pages" are consistent and read as page boundaries.

## 5. Grouping
Hairline rules separate every offset block and every "page". That fits the file metaphor, but in frame 1 distance alone could split the three offset rows. In frame 3 the 2x2 facts are not equals. "100% branch coverage" and "2050" are strong claims. "LoC" is a weak one, and as a headline figure it reads as "lines of code", right after a caption full of KSLOC. In frame 4 the two-column small list mixes devices with languages ("PHP and Python") as if they were the same kind of thing. The worst frame is 3, with four left edges: 64 (margin), 232 (headline and blue square), 312 (waffle and caption), 754 (right fact column). The waffle also runs to 1376, past the text measure everything else keeps.

## 6. Tempo
The strip moves. Frames 1–3 are white, precise and documentary. The turn is frame 4, where the page drops into the dark band. The peak is frame 6, "Over one trillion SQLite databases", the largest type on the page. Frames 7–8 come back to white and quiet. Frames 5 and 6 are interchangeable in their lower halves: the same hex band twice, the second without the highlighted row. "Billions and billions" (4) and "Over one trillion" (6) are also two headlines making nearly the same claim, so the peak is announced twice.

## 7. The ending
First and last side by side: `SQLite format 3\000` and `$ sqlite3 ex1.db`, both large monospace, nearly the same weight. The caption says outright that the new file "will begin with the same sixteen bytes". The last frame answers the first at full weight, not as a small note. `^D` as the last word before the footer is a good joke. The Download button repeats there, small, which is fine.

## 8. Pictures
The thing itself is shown, as far as a library can be: its file header in bytes, its version integer (3055000), its command line. The made pictures (the waffle, the hex bands) are by one hand: same slate and blue, same mono. Each shows something particular. The waffle is a real ratio from a cited source. The hex is the actual header. No text sits on a busy picture, and the hex band carries no overlay. The sponsor logos are the only second style: four colour brand marks dropped into a monochrome page. They are unavoidable, but they read as stickers. No generated-image faults.

## 9. The mark of a person
The "page 2 / offset 4096" labels. Pages fall at 4096-byte steps, the default page size, so the section numbering is the file format's own. The single highlighted row of real header bytes inside the hex band is another. So is the closing `^D` with "usually Control-D".

## 10. Faults
- Desktop frames 1–2: about 400px of blank main column under "offset 100", left over from the long sidebar.
- Frame 1: the third offset block is labelled "the schema / what it is". Offset 100 is where the header ends, so "the schema" is a loose stretch of the conceit. It is minor.
- Frame 3: "LoC" as a headline figure is ambiguous (see 5). The waffle overruns the text measure.
- Frame 6: the second hex band repeats the first and dilutes the peak.
- Phone: the header is not one row. The nav wraps to two rows (Home…Download / License…Search), though every main link is reachable and Search is visible. The first screen does say what the page is about: the logo, the tagline and the file-header headline, with the version and Download just below. "Common Links below" on the phone is a bare instruction link that reads slightly like a maker's note but works.
- Footer: "Unofficial design concept. Not affiliated with SQLite or Hwaci." This is fine for a concept, but it is the one line written for a reviewer and not for a visitor.

## 11. Seen before
The body has a shape I have seen before. A narrow monospace marginalia column with large grey-black sans statements, then a full-bleed dark band with a ticker of monospace code, then back to white. That is this year's developer-tool long scroll (Vercel/Linear/Oxide-style landing pages, many "annotated margin" editorial sites). The typeface pairing (system sans + DejaVu-like mono) is plain. What saves it from being a template is that the margin labels are true offsets and the ticker is the real header. The original logo, tagline and nav bar are kept, so it still looks like sqlite.org at the top.

## 12. Against the old page
The old page had compactness. Everything (what it is, license, latest release, sponsors, Common Links) fit on one screen, and the Common Links sat in a box you could find by reflex. The new page keeps the logo, the tagline, the nav and the Common Links in the same place, so a regular visitor knows exactly where they are. Their first click, Download or a Common Link, is still in the first screen. The sponsors lost the most: they move from the first screen to frame 7. The new page looks far more like one person cared about it, and it is the one I would remember tomorrow: the sixteen bytes and the fopen() line stick. The old page is honest and fast but anonymous.

## Three changes, in order of effect
1. **Merge frames 4–6 into one dark spread with a single hex band.** Let "Billions and billions" run straight into the device list and then "Over one trillion". Put one hex band (with its highlighted real row) after the trillion paragraph as the peak's floor, and delete the band between the list and the trillion headline.
2. **Close the dead gap under the first screen.** Set the Common Links sidebar in a tighter form (two columns, or the nested SQL/C sub-lists run in as comma lines) so it ends near the "offset 100" block, and the "page 2" rule rises to meet the bottom of the first screen.
3. **Rebuild frame 3 on two left edges.** Start the waffle at 232 with the blue square as its first cell and stop it at the text measure (≈1040). Lead with "100% branch coverage" as the one large fact, then set 2004-06-18, 2050 and "Library of Congress recommended storage format" (spelled out, not "LoC") as a plain list under it.

## One thing to protect
The bookends: `SQLite format 3\000` with its offset margin on the first screen, answered by `$ sqlite3 ex1.db` / `^D` at the end. That sentence of a page is the whole idea. Keep it intact.

## One word
**composed**

## Scores
| | |
|---|---|
| Idea | 8 |
| Reach of the idea | 7 |
| Use of empty space | 6 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 8 |
| Pictures | 6 |
| Finish | 7 |
| Overall | 7 |

**Old versus new:** this page is **better** than the old one.
