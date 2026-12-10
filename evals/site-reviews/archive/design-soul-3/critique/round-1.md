# Round 1: Internet Archive home page (redesign)

## Answers

1. **The idea.** The page treats itself as an archived object. It is filed by Wayback timestamp ("19970126045828, the oldest saved copy of this page"), and scrolling down it moves along a rule from 1996 to today and then "next". This is an idea, not just a style.

2. **Reach.** The idea is visibly at work in frame 1 (the timestamp rule at the foot of the fold), frame 3 (the "1996" tick, and the quote about no one saving the web), frame 4 (the giant `1997 01 26 04 58 28` timestamp broken into year/month/day/hour/minute/second, with four capture ticks), frame 5 (`20261210······`, "the last six digits are filled in when the archive saves your page") and frame 6 (the `1996 … today … next` rule). Frame 2 could go onto any data site unchanged: a heading, a big number and a ruled table of collections. Only the tiny red "20261210, counted today" connects it to the idea. The help list in frame 5 and the news column in frame 1 are also generic.

3. **Figure.** In the squint, the figure of the first screen is the three-line headline block with the dark Go button beside the Wayback logo. It is clear, but the dark nav bar competes with it, and the news column on the right reads at almost the same grey. Later frames: frame 2 has two things of equal weight (the 4,751,728 numeral and the 12-row table). Frame 3 has one (the quote). Frame 4 has one (the red timestamp), which is the strongest moment on the page. Frame 5 has two of near-equal weight ("Save a page now." and the "New to the Archive?" list). Frame 6 has one ("You scrolled past it.").

4. **Emptiness.** On the first screen, the empty space is a wide channel between the search column (ending about x=886) and the news column (starting at 1006), plus a dead band about 140px tall above the timestamp rule. These are two scattered pieces, not one shape. The empty band reads as "content didn't load", not as a pause. Frame 3 is allowed to be quiet: the dark field, the quote set left and the whole right half empty. It is the best use of space on the page. Frame 6's yellow field is quiet too.

5. **Grouping.** Hairline rules sit between every row of the news list (frame 1), the collections table (frame 2) and the help list (frame 5). Spacing alone would group all three. On the page they look like three copies of one spreadsheet component. The collections rows are not equals: 4,751,728 items and 2,663 items (Internet Arcade) get identical weight. The fold's stat row is not a row of equals either: "1T web" is the headline claim, yet it sits at the same size as "298K concerts". The worst frame is frame 4, with about five left edges: 96 for the label and text, about 100 for the digits, 138 for the first tick, then 512 and 928 for the other ticks. Its timeline rule also runs edge to edge (0–1440), while every other rule on the page stops at 96–1344.

6. **Tempo.** The strip moves: light, light, dark, dark, light, yellow. The turn is frame 3 (the drop into dark with the quote). The peak is frame 4 (the red timestamp). Frames 1, 2 and 5 share one skeleton: a heading or form on the left and a hairline list on the right. They are not interchangeable in content, but they are in layout, so the light frames feel like the same slide three times.

7. **The ending.** Yes. The first frame opens with the yellow bar "Please Don't Scroll Past This". The last frame is the same yellow, saying "You scrolled past it. That's all right." It has $14 preselected and the rule running `1996 … today … next`. It answers the opening joke, and it closes the timeline. This is a real ending, not a footer.

8. **Pictures.** There are essentially none. The only images are the raster Wayback Machine logo (blurry and upscaled on the phone) and a set of small line icons in the stat row. The icons are consistent with each other and come from one hand. No text sits on a busy picture and there are no generated-image faults, because there are no made images. For a library whose wealth is visual (book covers, film stills, old web pages), the page shows nothing it holds. Frame 4 names four captures of the page (1997, 2006, 2016, 2026) and shows none of them.

9. **The mark of a person.** Several details. The 14-digit Wayback timestamp is used as the page's own date. The six trailing dots in `20261210······` stand for the seconds not yet saved. "You scrolled past it" answers the donation banner. $14 is preselected because it is the stated average gift. The quote comes from the About page, with its source credited. Only someone who knows how the Wayback Machine files pages would put these there.

10. **Faults.**
    - The Wayback logo on the phone is a soft, upscaled raster.
    - In frame 4, the timeline rule runs edge to edge and its first tick is at 138, off the 96 margin that everything else uses.
    - In frame 6, the "next" tick hangs at about x=1391, outside the 1344 margin. It reads like a stray, not an overhang.
    - The fold's two URL fields have different button treatments: the Wayback "Go" is near-black, and "Save page" is red. They are the same kind of action.
    - The credit line under the quote in frame 3 is very small grey on near-black and will struggle to reach 4.5:1.
    - The 4,751,728 numeral in frame 2 repeats the first table row word for word.
    - On the phone, the fold is all headline, logo and form. Donate and Upload drop from the bar into "More".

11. **Against the old page.**
    - **What it lost:** the Top Collections tiles with their pictures (LibriVox, Live Music Archive, Folksoundomy, the TV archive). These were the only way a visitor saw what is inside. It also lost "Advanced Search" under the main search, the serif INTERNET ARCHIVE wordmark, and the large temple mark.
    - **Would a regular know where they are?** Yes. The yellow donation bar, the Wayback logo beside a URL field, the stat icons and the news column are all where they expect.
    - **Which looks cared for, and which is memorable?** The new page looks like one person cared about it. The old one is a stack of components, and below frame 3 its strip is blank frames waiting for tiles. The new page is also the one I would remember tomorrow, for the giant red timestamp and "You scrolled past it."

## Three changes, in order of effect

1. **Rebuild frame 2 in the motif and give it pictures.**
   - Lay the collections along the same 1996-to-today rule. Each collection gets a tick at the year it began and a bar whose length is its item count.
   - Give each a small real thumbnail from the collection: restore the old Top Collections images at a modest size, with one consistent crop.
   - Drop the 4,751,728 numeral, which only repeats row 1.
   - Let the Wayback's "1T web" lead the set at a larger scale than the rest.

2. **Show the captures in frame 4.** Under the four ticks (1997, 2006, 2016, 2026), put the actual archived screenshots of archive.org at those dates. Do this as a row of four small frames in one size and crop. Then the timestamp points at something the visitor can see, and the page has a picture that only this site could have.

3. **Put everything on one grid and strip the hairlines.**
   - Bring frame 4's rule in to 96–1344, with its first tick on 96. Pull the "next" tick inside the margin, or extend it clearly as a dashed continuation past the rule.
   - Remove the row rules from the news, help and collections lists and group them by spacing.
   - Make "Go" and "Save page" the same red.
   - Close the dead band at the foot of the fold so the timestamp rule sits right under the stats.
   - Replace the raster Wayback logo with a sharp asset.

## One thing to protect

The timestamp device: the fold's `19970126045828, the oldest saved copy of this page` rule leading to the giant red `1997 01 26 04 58 28` in frame 4. With it, protect the yellow "You scrolled past it." ending, which answers the opening banner.

## One word

composed

## Scores

| | |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 6 |
| Use of empty space | 7 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 8 |
| Pictures | 3 |
| Finish | 6 |
| **Overall** | **7** |

## Redesign verdict

The new page is **better** than the old one. It would be "much better" if it had not lost the collection pictures and the sense of what the library holds.
