# Review: SQLite home page redesign (p75)

Strip frames: 1 = hero (headline, release barcode to 2050, Download); 2 = the "35 releases since January 2024" tick strip, "A file format of your own is a promise you have to keep forever", start of the testing section; 3 = test-coverage grid beside the public-domain licence and sponsor logos, top of the pale-blue band; 4 = "Since 2004, one file format." band with the annotated barcode and the "plan as if we will be supporting SQLite until 2050" quote, start of the closing quote; 5 = "grandchildren" quote, closing barcode with `your.db, still opening in 2050`, Download, footer.

## 1. The idea
Every SQLite release is drawn as one bar on a timeline that stops at today and runs on as a dashed line to 2050: the page is about a file format you can still open decades from now. This is an idea, not just a style.

## 2. Reach
The idea is at work in frames 1, 2 (the release tick strip and the `fopen` vs `sqlite3_open` contrast, "a promise you have to keep forever"), 4 (the annotated barcode with the 3.0.0 bracket and the Library of Congress marker) and 5 (`your.db, still opening in 2050`). The test grid in frame 3 belongs to the subject but not to the timeline idea. The licence text and sponsor logos in frame 3, and the "Already there today" list in frame 2, could be lifted onto any site unchanged.

## 3. Figure
In the squint the figure of the first screen is the barcode block with the big "2050" beside it. The headline is a close second, which is fine; the Common Links column reads as grey texture. Later frames: frame 2 has one figure (the "file format" headline), but the tick strip at its top is a second, weaker barcode competing with the hero's. Frame 3 has several things of equal weight: the coverage grid, the licence quote and four logos. Frame 4 has one dominant thing, the band's barcode with a second giant "2050". Frame 5 has one, the grandchildren quote.

## 4. Emptiness
On the first screen the empty space is one clean shape: the area to the right of the bars, under the dashed future line, where "2050" sits. That is the idea made out of space, and it is good. Frame 4's band is allowed to be quiet. But there are gaps that frame nothing: about 120 px of white between the Download button and the release tick strip (end of frame 1), about 130 px between the file-format section and "Every branch instruction" (frame 2), and the biggest, about 250 px of white below the test paragraph and the logos before the band starts (frame 3). That one reads as a section that failed to load.

## 5. Grouping
Rules do work that distance could do: the thick blue vertical rule beside "Already there today" (frame 2) and the dark vertical rules beside Common Links (frame 1) and "When you need a hand" (frame 5). The pale band in frames 3 and 4 is earned, because it marks the one section that is the argument. Rows that are not really equals: "Already there today" puts "Every Android device" at the same weight as "PHP and Python" and "Most automotive multimedia systems". The four sponsor logos are equals, but they sit in the licence column as if they were part of the public-domain story. The worst frame for left edges is frame 4, with five: 48 (heading, "1.0"), 168 (3.0.0 note, quote), the right-aligned Library of Congress note, 745 ("3.55.0 today") and about 1030 (the giant "2050").

## 6. Tempo
The strip does move. The turn is frame 2's "A file format of your own is a promise you have to keep forever", where the page stops selling and starts arguing. The peak is frame 4, the band with the annotated barcode and the 2050 quote. Frame 3 sags: test grid, licence, logos and a big blank, in no clear order. The real problem is that the same barcode-to-2050 drawing appears four times (frames 1, 2, 4, 5). Frames 1 and 4 are close to interchangeable, and the peak is weaker because the visitor met its big number in the first screen.

## 7. The ending
Frame 5 answers frame 1 at full weight: a very large quote, the same barcode with the future line now thickened and labelled `your.db, still opening in 2050`, and the same Download button. It is the first frame's promise made personal, not a small note above the footer. But because the drawing is the hero's drawing made shorter, it reads as a repeat as much as an answer.

## 8. Pictures
The thing itself is shown in the only form it has: code (`fopen("notes.dat", "w")` vs `sqlite3_open("notes.db", &db)`) and the real release history as data. Every made picture (the barcodes, the tick strip, the coverage grid) is by one hand, in one ink and one blue. Each one shows something particular; the coverage grid (155.8 KSLOC library against 92,053.1 KSLOC of tests, one tiny square against a wall) is the best of them. The sponsor logos are stickers, mixing black, green, red and navy, the only colour outside the system. No text sits on a busy picture. There are no generated images.

## 9. The mark of a person
The 2018-05-31 marker in frame 4: "The US Library of Congress lists SQLite as a recommended storage format", pinned to its exact bar. The light bars before 2004 for SQLite 1 and 2, with the bracket starting at 3.0.0, are also something only someone who knows the history would draw. "SQLite competes with `fopen()`" is quoted from the project and put in the right place.

## 10. Faults
- The hero's short bars for 2000 to 2004 are unexplained until frame 4. On the first screen they look like a rendering step.
- The release tick strip's axis runs to "December 2027", a year past today, with nothing drawn there and no dashed line to say why.
- The giant "2050" in frame 4 sits right on the dashed line and crowds the band's right edge. The band's barcode has no year axis, unlike the hero's.
- The frame 4 quote begins "But we can promise this:", which reads as a fragment cut out of something longer.
- The page is set in what looks like the system fallback sans (DejaVu). At 72 px in the headline it looks like a default, not a choice.
- Phone: the header is one row (logo and Menu), and the first screen shows the headline and the barcode. The sense of the page comes through. Download is below the first screen, and every main link sits behind Menu. That is acceptable, but on the phone the search box and the Common Links are gone from view.
- "Unofficial design concept. Not affiliated with SQLite." in the footer is a note about the mockup, not something written for a SQLite visitor.

## 11. Seen before
The shape (big two-line sans headline, a data chart as the hero, a giant stat number, alternating text and pale band) is a familiar 2024-26 "data-story" landing page, the kind of annual-report page built on a big number. What is its own is that the chart is the real release history and the big number is a real support promise. The type and the layout are the template; the content of the chart is not.

## 12. Against the old page
The old page had density and speed. Everything was on one 900 px screen: the description, the licence line, the version and date, Download, sponsors and the full Common Links tree, with search in the nav. The new page keeps the nav, the search, the Common Links column, the description and the Download, so a regular visitor knows where they are. Two things are lost: the release date beside the version in the first screen (it is only in frame 5), and the plain directness that is part of SQLite's character. The new page is far more cared for and is the one you would remember tomorrow: "2050" with the bars running into it. The old page looks maintained, not designed.

## Three changes, in order of effect
1. **Draw the barcode to 2050 twice, not four times.** Keep the hero's barcode and the annotated band in frame 4. Turn the closing chart in frame 5 into a single line from today's bar to `your.db, still opening in 2050`, and drop the "35 releases since January 2024" tick strip (or fold its count into a label on the hero chart). The peak in frame 4 then shows something new, not a bigger copy.
2. **Rebuild frame 3 as one section and close its gap.** Put the coverage grid on its own at full width with its caption. Move the licence and the affidavit into a quiet two-column row below it. Move the sponsor logos down into the "When you need a hand" area beside "SQLite Consortium", greyed to the page's ink. Then remove the roughly 250 px blank before the band.
3. **Label the hero chart's first four years and give the type a real face.** Add a small "1.x–2.x" note under the short bars and "3.0.0, same file format since" at the step, using the dates already shown in frame 4. Set the headlines in a chosen typeface, not the system fallback.

## One thing to protect
The first screen's chart: every release as a bar, stopping at "3.55.0 today", with the dashed line running through empty space to a large "2050". It is the whole idea in one picture.

## One word
**composed**, though frame 3 sags into a stack.

## Scores (1-10)
| | Score |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 7 |
| Use of empty space | 5 |
| Grouping | 5 |
| Tempo | 6 |
| Ending | 7 |
| Pictures | 7 |
| Finish | 6 |
| **Overall** | **7** |

## Comparison
**This page is much better than the old page.** The old page is a correct, dense link page with no idea. This one turns SQLite's real long-term promise into the page's picture and its structure, while keeping the navigation that a regular visitor relies on.
