# SQLite home page: fresh-eyes review

Strip frames are numbered 1 to 6 as in `strip.png`. Frame 1 is the first screen. Frame 2 is the zoomed timelines and "A file format of your own". Frame 3 is "590 lines of test code" and the public-domain quote. Frame 4 is the sponsors and the start of the blue "379 releases" band. Frame 5 is the tall barcode, the 2050 promise and the start of the grandchildren quote. Frame 6 is the closing chart, the Download button and the footer.

## 1. The idea
With frame 1 covered, the idea is this: **every SQLite release is a tick on one line that starts in 2000 and is promised to run, dashed, to 2050, so a file you write today will still open then.** That is an idea and not a style. The release record is the picture, and the promise is the dashed part of the line.

## 2. Reach
- **The idea is at work in** frame 1 (2000–2050 hero chart), frame 2 (two zoomed release strips, "today" and "3.42.0", and the `fopen` versus `sqlite3_open` contrast about keeping a format forever), frame 3 (a 2000–today strip bracketed "public domain"), frames 4–5 (the tall barcode from 1.0, the 3.0.0 bracket, the dashed run to a huge "2050"), and frame 6 (the hero chart again, now with a second dashed line, "`your.db`, still opening in 2050").
- **Content that could be lifted onto any site unchanged:** the four test bullets in frame 3, a two-column list of dashes that could belong to any infrastructure product; the sponsor logo row in frame 4, a standard "trusted by" strip; and the "Already there today" list in frame 2, which is the usual credibility list but at least is specific.

## 3. Figure
- **Squint, first screen:** the two-line headline "Small. Fast. Reliable. / *Choose any three.*" is the figure. The dark nav bar is a strong second, and the hero chart and the Download button come next. The chart, which carries the idea, is the weakest of the four in the squint: a grey smudge at lower left.
- **Frame 2:** two dominant things, the headline and the right-hand list behind its blue rule, plus two hairline timelines that compete as dividers. There is no single figure.
- **Frame 3:** one figure, the solid navy bar (92,053 KSLOC) against a hairline for the library. Good.
- **Frame 4:** none. A quote, a paragraph and four logos have equal weight, then the blue band begins.
- **Frame 5:** one figure, the tall barcode against "2050". This is the strongest frame on the page.
- **Frame 6:** one figure, the grandchildren quote, with the chart and Download button under it.

## 4. Emptiness
- **First screen:** the empty space is one clean L-shape, under the headline to the right of the body copy and running down beside the chart toward the sidebar rule. It works. A second empty patch sits below the Download button and is just leftover space.
- **Quiet frames:** the blue band in frames 4–5 is allowed to breathe, and the empty right half next to "2050" is the right kind of quiet, because the dashed line crosses it.
- **Gaps that frame nothing:** there are three. About 120 px above the lone 2022–2024 strip at the bottom of frame 2, where the strip floats like a misplaced divider. About 150 px of white under the sponsor logos before the blue band (frame 4), which reads like a section that didn't load. And the right half of frame 3, beside the test bullets and under the public-domain quote, which is empty without purpose.

## 5. Grouping
- **Rules doing the work of distance:** the vertical blue rule beside "Already there today" (frame 2) and the sidebar rules in frames 1 and 6 are acceptable as a docs habit. The light-blue band in frames 4–5 earns its keep, because it marks off the one chart that is the subject itself.
- **Rows of equal items that aren't equals:** the four test bullets in frame 3. "100% branch test coverage" and "every branch tested in both directions" are the headline facts, yet they are set at the same weight as "four harnesses". The four sponsor logos are equal by necessity, but Bloomberg's two-part lockup breaks the row's baseline.
- **Left edges, worst frame (frame 1):** five. Body and headline at 48. The italic "Choose any three" starts optically about 4 px right of that. The "3.55.0" label is centred over the release tick. The Download button is centred at about 482. The sidebar is at 1116. The centred button and label are the ones that feel unplanned, because everything else on the screen hangs left. In frames 4–5 the 168 px indent hangs from the 3.0.0 tick, which is deliberate and good.

## 6. Tempo
The strip does move. **The turn** is frame 2's "A file format of your own is a promise you have to keep forever", where the page stops describing the product and starts arguing. **The peak** is frame 5, the tall barcode against the outsized 2050. **The interchangeable run** is frames 3–4: tests, public domain and sponsors are three proofs in a row and could be put in any order. The two small zoomed strips in frame 2 also repeat the frame-1 move at a smaller size without saying why they zoom to those years.

## 7. The ending
Set side by side, frames 1 and 6 make a clear rhyme. The same chart and the same Download button return, and the ending adds a second dashed line, "`your.db`, still opening in 2050", under the grandchildren quote. The ending answers the opening at nearly the same weight, not as a small note above the footer. The weakness is that it is almost a copy of the hero: the change between first and last state is one thin dashed line. The ending also sits under a sidebar of help links, so the closing screen splits its attention.

## 8. Pictures
- **The thing itself:** there is no screenshot of SQL or a CLI. The closest thing to "the product" is the release record, drawn honestly from real dates, and the two lines of real C (`fopen`, `sqlite3_open`) in frame 2, which do more than an image would.
- **One hand:** every chart shares one navy-and-blue language, hairline ticks, monospace version labels and dashed futures. The sponsor logos are the only outside hand, as they must be.
- **Particular or sticker:** every chart is particular. Nothing is a sticker.
- **Text on busy pictures:** none.
- **Generated-image faults:** none. One reading ambiguity: the zoomed strips label their ends "2024 … 2027" and "2022 … 2024". The marks only fall at the right dates (today in December 2026, 3.42.0 in May 2023) if the right label means the *end* of that year. A reader who takes it as January sees "today" sitting in early 2026.

## 9. The mark of a person
"`SQLite competes with fopen()`" set against the two real function calls, and the frame-5 caption: "3.0.0, 2004-06-18. Every SQLite 3 release since, 273 of them, reads and writes a database file made by this one." Both could only come from someone who knows that the file format is the product. The detail that the authors' affidavits "are stored in a firesafe" is another.

## 10. Faults
- **Search appears twice** in the first screen: a "Search Documentation" dropdown, a text field and a Go button above the nav, then "Search" again at the right end of the nav bar.
- **The library bar in frame 3** is drawn as a single 1 px vertical line at 306 px. It is true to scale but reads as a stray rule, not as a bar.
- **The zoomed-strip year labels** are ambiguous, as noted in section 8.
- **The sidebar sub-links in frame 1** begin with a bare "·" glued to the word ("·Date & time functions"), which looks like unfinished markup.
- **The footer** reads "Unofficial design concept. Not affiliated with SQLite." It is the maker speaking, not the site. It is fine for a concept, but it is not a sentence a visitor to sqlite.org should see.
- **Typeface:** headlines and body appear to be the system default sans (a DejaVu-style face). At 80 px in frame 1 it looks like the font nobody chose.
- **Phone:** the header is one row (logo and Menu button), and every main link sits behind Menu. The first screen shows the headline, the 2000–2050 chart and a large Download button, so it is clear what the page is about. That is a clear win over the old phone page. The chart stays legible with three year labels.

## 11. Seen before
The shape is this year's "manifesto" landing page: a giant two-line sans headline, one big claim per section ("For every line of the library, 590 lines of test code."), a stat bar, a logo row, then a pull-quote ending. The docs sidebar is the old site's furniture kept on purpose. The release barcode, the dashed run to 2050, and the `fopen` versus `sqlite3_open` pair could only belong to SQLite. Frames 1, 2 (top), 5 and 6 are this subject's. Frames 3 and 4 are template.

## 12. Against the old page
- **What was lost:** density. The old page put everything on one screen with no scrolling: the description, the latest release, sponsors and the full Common Links box. The new page gives one viewport to the headline and pushes sponsors four screens down. The old page also didn't bother to sell. That bluntness is part of SQLite's character, and the new page's "Make the content you store… grandchildren" tone is warmer than SQLite usually sounds, though it is the project's own line.
- **Would a regular know where they are?** Yes. The same logo, the same nav bar in the same navy, the same Common Links list in the same place, and the same opening paragraph.
- **Which looks more cared for, and which would you remember?** The new one, clearly. The old page is a well-kept README. The new one has an argument and a picture of it, and I would remember the 2050 barcode tomorrow.
- **Verdict:** **better**. Not "much better", because the middle third is generic and the first screen undersells its own best image.

## Novelty
I have seen the overall shape (big-claim sections, a stat bar, a logo strip, a quote close) on many developer-tool sites this year. Frames 3 and 4 are that template. What only SQLite could have is the release barcode and its dashed future (frames 1, 5 and 6), the zoomed strips (frame 2), the "public domain" bracket over the whole history (frame 3), and the `fopen` contrast (frame 2).

## Wow
Frame 5: the tall release barcode, with the 3.0.0 bracket running under 273 releases and then dashing out across empty blue to a huge "2050". That is the screen I would show a colleague. The first screen is not one of them. It carries a short, squat version of the same chart that reads as a sparkline under a headline borrowed from the old tagline.

## Cohesion
Yes, one motif returns in changed states: the release line.
1. Frame 1: 2000 to 2050, current release lit, future dashed.
2. Frame 2 top: zoomed to 2024–2027, "today".
3. Frame 2 bottom: zoomed to 2022–2024, 3.42.0 picked out.
4. Frame 3: 2000 to today under a "public domain" bracket.
5. Frames 4–5: tall, full chronology from 1.0, the 3.0.0 bracket and 2050.
6. Frame 6: the hero again, plus "`your.db`, still opening in 2050".

**Could any frame go?** The bottom strip of frame 2 (2022–2024, 3.42.0) could be removed with no loss. Nothing says why 3.42.0 matters. The top strip of frame 2 is nearly as weak. The sponsor half of frame 4 could move next to the license text without loss.

## Compelling
The page wants you to download SQLite, or more exactly to trust it with data you want to keep. I do feel a reason. The moment is frame 5's "Every SQLite 3 release since, 273 of them, reads and writes a database file made by this one", followed in frame 6 by the second dashed line labelled "`your.db`, still opening in 2050". That turns the chart from history into a promise about my own file. The `fopen` line in frame 2 sets it up well. It is more than cool.

## Three changes, in order of effect
1. **Put the tall barcode in the first screen.** Replace the short hero chart in frame 1 with the frames 4–5 version: full height, the 3.0.0 bracket, the dashed line out to a large "2050". Keep the frame-6 small chart, with its added `your.db` line, as the ending. Then first and last differ by more than one hairline: frame 1 shows the project's promise and frame 6 shows yours. Then cut the blue band down to its caption and the Long-term-support quote, so the chart is not drawn at full size twice.
2. **Cut the two zoomed strips in frame 2, or make them say something.** Delete the 2022–2024 "3.42.0" strip outright. Either delete the 2024–2027 "today" strip too, or label its ticks with the real count of releases in that window, taken from the same chronology the page already plots. Write out the axis ends as "Jan 2024 … Dec 2027" so "today" lands where it reads.
3. **Recompose frames 3–4 into one proof.** Lead the test section with the one fact that matters, "100% branch coverage, every branch both ways", at headline weight, and fold the other three bullets into one line under the bar. Draw the library as a visible short bar, not a 1 px rule. Set the public-domain quote and sponsor logos side by side in the empty right half, and remove the ~150 px dead white before the blue band. While there, set the headlines in a chosen face instead of the system default, and drop one of the two search controls in the header.

## One thing to protect
The release barcode with its dashed future, and above all the frame-5 caption that hangs from the 3.0.0 tick ("Every SQLite 3 release since, 273 of them, reads and writes a database file made by this one"). It is true, it belongs only to SQLite, and it is the whole argument in one drawing.

## One word
**composed**. There is an idea, the space mostly holds, and the sequence turns and peaks, though frames 3–4 sag back toward a stack.

## Scores (1–10)
| | |
|---|---|
| idea | 8 |
| reach | 7 |
| space | 6 |
| grouping | 6 |
| tempo | 7 |
| ending | 7 |
| pictures | 7 |
| finish | 6 |
| **overall** | **7** |
| novelty | 6 |
| wow | 7 |
| cohesion | 8 |
| compelling | 7 |

Against the old page: **better**.
