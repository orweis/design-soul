# SQLite home page, redesign: final review

Strip frames run 1 to 7, about 860 px each: 1 hero; 2 "Already inside" band and "How it works"; 3 the 590x test grid; 4 the four testing notes and the start of "Choosing a database"; 5 the checklist and the start of the "Built to last" band; 6 the 2050 / 1 file / $0 band and "Common links"; 7 sponsors and footer.

## 1. The idea
With frame 1 covered, the rest of the page says: **SQLite is one ordinary file, made with more care than seems reasonable.** You can see that idea in the 590x grid and the "your database is just a file" section, so it is more than a style. The style is still doing a lot of the work, though: cream paper, a high-contrast serif and blue eyebrow labels. The hero's motto, "Small. Fast. Reliable. Choose any three.", only half becomes that idea. Small and Reliable get proof. **Fast is never shown anywhere on the page.**

## 2. Reach
- **The idea is at work in:** frame 2 (the file, the three steps, the `fopen()` quote, the terminal session), frame 3 (the 590x grid) and frames 5 and 6 ("The file you write today should still open decades from now", 2050 / 1 file / $0).
- **Content that could sit on any site:** frame 4's four testing columns, the client/server checklist in frames 4 and 5 (the generic two-column "good for / not for" pattern), the "Common links" index in frame 6, and the sponsor logo row in frame 7. The dark "Already inside" ticker at the top of frame 2 is a stock "trusted by" band with platforms in place of logos.

## 3. Figure
- **Squint:** the first screen has one figure, the two-line headline. The fact table and the button sit well below it.
- **Frame 2:** two things of equal weight, the "Your database is just a file." heading and the dark code block.
- **Frame 3:** one dominant thing, the 590x grid with the numeral. It is the clearest figure on the page.
- **Frame 4:** none. It is text columns, then a heading.
- **Frame 5:** the checklist and the dark band start compete, so no single figure.
- **Frame 6:** the 2050 / 1 file / $0 trio. Three equal numbers, one figure only as a band.
- **Frame 7:** none. Logos and a footer line.

## 4. Emptiness
- **First screen:** the empty space comes in pieces: about 100 px above the eyebrow, a pocket to the right of "Choose any three.", and a wide gutter (about 540 to 845 px) between the lede and the fact table. It is a single page margin, not one deliberate shape.
- **Quiet frames:** none. The closest is the right half beside "SQLite doesn't compete with client/server databases" (frame 4) and beside "The file you write today..." (frame 5). Those half-width headlines leave the right side empty without anything sitting there on purpose.
- **Gaps that frame nothing:** the left column of frame 2 ends at "— About SQLite" while the steps and code run on for about 250 px. Nothing reads as failed to load, but that hole is accidental.

## 5. Grouping
- **Rules doing what distance could do:** nearly every section opens with the same full-width hairline: the fact table, the testing columns, the checklist, Common links and the sponsors. Because every section opens the same way, the rule stops marking anything. The checklist also adds a vertical divider that its two headings already make clear.
- **Rows of equals that are not equal:** the four testing columns. "100% branch coverage" is the headline claim, and "Open about its bugs" is a different kind of claim (openness, not testing). The checklist sets 8 items against 4, so the right column looks half-empty. The 2050 / 1 file / $0 trio mixes a date, a format fact and a price at one weight. That one is defensible.
- **Worst left edges:** frame 2 has four: 128 (text), 719 (step numbers and the code block), 751 (code text inside the block) and 791 (step titles). Frame 1 has two, which is clean.

## 6. Tempo
- **Movement:** the strip does move. Light hero, a dark band, a calm text frame, then the tinted 590x frame, light text, the dark "Built to last" band, then a light index.
- **The turn:** frame 3, where the page stops explaining and starts proving.
- **The peak:** the 590x grid in frame 3, with the single blue square captioned "The entire SQLite library".
- **Interchangeable run:** frames 4 and 5 (testing columns, then the checklist) are text set in columns between rules, and either could swap with the other.
- **Order after the peak:** "Built to last" is a second, smaller peak, and the page then dissolves into an index.

## 7. The ending
Frame 1 against frame 7: frame 1 is a 120 px motto, and frame 7 is a logo row, "Made possible by sponsors" and a grey line, "Unofficial design concept. Not affiliated with SQLite." The last frame does not answer the first. The closest answer is the "Built to last" band, which stops a frame and a half before the end. After it come Common links, the sponsors and the footer, so the page ends on a small note above the footer.

## 8. Pictures
- **The thing itself:** yes, in the form that suits a library: a real terminal session (`sqlite3 app.db` ... `1|hello, file`). That is the product, shown honestly.
- **The one made picture:** the 590x grid. It is particular, not a sticker, and it is drawn in the page's own ink and blue.
- **Text on busy pictures:** none.
- **Generated-image faults:** none.
- **Logo row:** it is not by one hand. Bentley is a pale, washed-out grey while Bloomberg and Expensify are solid black, and the Navigation Data Standard mark sits between them. The old page's full-colour logos were at least consistent.
- **Code block:** "body TEXT);" wraps onto a new line, which breaks the one picture of the product at its weakest point.

## 9. The mark of a person
The Hwaci quote "Think of SQLite not as a replacement for Oracle but as a replacement for `fopen()`", with `fopen()` set in code type inside the italic. The grid's one blue square labelled "The entire SQLite library" is the second. "Bit-for-bit identical on every platform" and the Library of Congress line are details only someone who knows the project would pick.

## 10. Faults
- **Mobile header:** two rows (logo plus search, then links). The link row shows About, Documentation, Download and License. Support and Purchase are not visible on the first screen, so two main links are cut off or behind a hidden scroll.
- **Mobile eyebrow:** "SQLITE — THE EMBEDDED SQL DATABASE ENGINE" wraps and leaves "ENGINE" alone on a line.
- **Mobile first screen:** it does show what the page is about, through the motto, the lede and the download.
- **Stale source line:** "Figures from How SQLite Is Tested, as of version 3.42.0 (2023-05-16)" sits under a page announcing 3.55.0 from 2026. The honesty is right, but the date makes the proof look out of date.
- **Maker's notes:** "Unofficial design concept. Not affiliated with SQLite." is the maker talking to themselves (or a reviewer), not to a visitor. "Here is the project's own, honest checklist": "honest" is the page praising itself.
- **Code block:** the wrap noted under Pictures.
- **Sponsor logos:** Bentley's low contrast, noted under Pictures.

## 11. Seen before
Yes. The parts are this year's editorial-SaaS template:
- warm cream ground;
- high-contrast display serif with an italic second line in the accent colour;
- small tracked blue eyebrow labels;
- a hero with a spec table on the right;
- 01/02/03 numbered steps beside a dark terminal card;
- a big stat numeral;
- a dark band with three stats;
- a four-column link index;
- a greyscale logo wall.

Stripe Press, Linear-era marketing pages and a dozen developer-tool launches have this shape. The 590x grid is the one move that belongs to SQLite.

## 12. Against the old page
- **What was lost:** the old page put **Common Links in the first screen**, a dense, boxed index on the right that regular visitors (most of sqlite.org's traffic) use as a launch pad. The new page moves it to frame 6. The old page also had the motto in the masthead as a quiet signature, and full-colour sponsor logos.
- **Would a regular know where they are?** Yes: same quill logo, same nav order, same motto, same release line. But they would have to scroll five screens to reach "SQL functions" or "Pragmas".
- **Which looks cared for:** the new page, clearly. The old one is a well-meaning plain HTML page.
- **Which you would remember tomorrow:** the new page, because of the 590x grid.

## Three changes, in order of effect

1. **Give each word of the motto its own section, set in the hero's display type: Small / Fast / Reliable.** "Small" leads into the one-file and three-step section (frame 2). "Reliable" leads into the 590x grid and the four testing notes (frames 3 and 4). Add a **Fast** section, which does not exist today, built only on the project's real published comparison, the "35% Faster Than The Filesystem" measurement on sqlite.org, drawn in the same square-grid motif as the 590x figure. Fold the client/server checklist into "Choose" as the reason the reader gets all three. The motto then runs the whole page instead of only frame 1.
2. **End on the answer to frame 1.** After Common links and before the sponsors, close with a full-width band that sets "Small. Fast. Reliable." again at hero weight. Put each word over its proof (under 1 MB / the filesystem figure / 590x), then repeat the **Download SQLite 3.55.0** button. Move the "Built to last" trio up so it does not use up the ending early. Drop "Unofficial design concept..." from the visible footer, or set it as a plain line under the copyright and not as the page's last word.
3. **Give regular visitors their launch pad back in the first two screens.** Replace the dark "Already inside" ticker band (frame 2) with the four-column Common links index set compactly on the cream ground. Fold the "every Android device · every iPhone..." line into the hero lede as one sentence. While there, cut the repeated full-width rules down to one per section where a heading change already separates them. On mobile, make the header one row (logo, search icon, menu) so Support and Purchase can be reached.

## One thing to protect
The 590x grid in frame 3: one blue square labelled "The entire SQLite library" against the field of tests. It is the page's own picture, it is true, and it carries the whole argument for "Reliable" without a sentence.

## One word
**stack**: a strong hero and one composed moment (frame 3), then sections in a pile that end in an index.

## Scores
| | Score |
|---|---|
| Idea | 7 |
| Reach of the idea down the page | 5 |
| Use of empty space | 6 |
| Grouping | 6 |
| Tempo | 6 |
| Ending | 4 |
| Pictures | 6 |
| Finish | 7 |
| Overall | 6 |

## Old vs new
**Better.** The new page is far more cared for and far more memorable. It loses the first-screen link index that regular visitors rely on, and its closing does not answer its opening. Fixing those two would make it much better.
