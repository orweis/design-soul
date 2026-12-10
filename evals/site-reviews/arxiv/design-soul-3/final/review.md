# arXiv home page (redesign concept): final review

Strip frames: 1 = header, intro, subject search, the clock, the start of Physics. 2 = nlin, physics, Mathematics, start of Computer Science. 3 = the rest of CS, q-bio, q-fin, stat, eess, start of econ. 4 = Economics, About, 1991, The week at arXiv, footer.

## 1. The idea
arXiv runs on a daily clock: the page is set to the 20:00 ET announcement, and everything under it is the index of subjects that clock releases, filed by its codes. That is more than a style. The clock and the subject codes in the left gutter carry it.

## 2. Reach
You can see the idea working in frame 1 (the red 20:00, the countdown, the weekday chips) and frame 4 (the "week at arXiv" table, with Thursday ruled in red and marked "next"). It reaches frames 2 and 3 only faintly, through the red "new" link on every archive row, the one place where the clock touches the index. In frames 2 and 3 the four-column directory of links could sit on any well-set documentation site. Only the monospace codes (`.GA`, `.dis-nn`, `cs`, `q-fin`) tie it to arXiv.

## 3. Figure
In the squint the one figure of the first screen is the red **20:00** at top right. It is the only dark, heavy mass below the header. The intro paragraph is a grey block of the same value, so it competes a little.
- Frame 2: no single figure. The "Mathematics" heading is the strongest thing, but nlin and physics above it weigh about the same.
- Frame 3: several things of equal weight: q-bio, q-fin, stat and eess headings in an even ladder.
- Frame 4: one figure, the week table with its red Thursday rule.

## 4. Emptiness
On the first screen the space is one shape, mostly. There is a clear column of white between the intro (which stops near x=900) and the clock column, and a band of white under the search buttons before "Physics". There is also scattered white in the empty fourth column beside astro-ph. Frame 4 is allowed to be quiet: About, the 1991 line and the week table sit with plenty of air. Nothing reads as a failed section. The nearest is the empty right half beside q-fin, stat and econ (frame 3), where the three-column groups leave a blank fourth column. It reads as ragged, not as broken.

## 5. Grouping
Distance does almost all the work, which is right. The only rules are the header bar, the footer rule and the bars over the week table, and those bars earn their place because they become the red "next" marker. The problems:
- **Physics is not grouped like its peers.** "Physics" is a smaller heading (frame 1) than the single archives "Mathematics", "Computer Science" and "Statistics", so the hierarchy is upside down. A group of 13 archives looks less important than one archive.
- **The nine small physics archives in the middle of the group are not equals.** gr-qc through quant-ph switch to a compact two-column list with smaller links and a second grid. Its right column starts at about x=878, against the 806 column every other group uses. The big archives either side of it (astro-ph, cond-mat, nlin, physics) use the four-column grid. The same archive rank appears in two different typographic forms.
- The worst frame is frame 1, with about seven left edges: logo 48, the ragged right-aligned gutter codes, 192, 499, 806, 1113 (both a subject column and the clock), and the stray 878 of the compact list.

## 6. Tempo
This is an index, so it has no turn. Its rows are well made: code, name, and the red new / recent / search links read in one line. The four columns of subcategories are calm and scannable, and the codes in mono grey sit quietly ahead of the names. Its groups are less well made: Physics breaks the pattern, as described above. Its one exception is the clock, and it is well placed. It opens the page and comes back as the week table at the end, the closest thing the page has to a peak.

Frames 2 and 3 are interchangeable: an even march of heading, links, roughly 110 px of gap, heading, links. Three-column groups (q-bio, q-fin, stat) leave the same empty fourth column again and again. The page is now more than twice the height of the old one (3401 px against 1624 px) for the same content.

## 7. The ending
Put frames 1 and 4 side by side and the last does answer the first. The first screen's countdown to tonight's 20:00 comes back at the foot as the whole week, with Thursday marked "next" in the same red and Wednesday marked "last". It lands at a lower weight than it opened: the opening is a 64 px red numeral, the close is small mono table text. But it is a full section with its own heading, not a note above the footer. It is a real ending, if a quiet one.

## 8. Pictures
There are no pictures. The thing itself, a paper or a day's listing, is never shown. The only made figures are the clock and the week table, and they are by one hand: the same red, the same mono and the same strike-through for days that do not count. They show something particular to arXiv, not stickers. No text sits on a picture, and there are no generated-image faults. For an index page this is defensible, but the page never shows what "new" actually opens.

## 9. The mark of a person
The struck-through days: Friday and Saturday crossed out under the clock, with the line "Nothing is announced on Friday or Saturday". In the week table, Sunday has "~~no deadline~~" and yet "20:00 announced". Only someone who has waited for an arXiv mailing knows that rhythm. The subject codes set in mono ahead of each name (`.dis-nn`, `.str-el`) are the second mark, since they are how users actually say the subjects.

## 10. Faults
- At chip size, the struck "S" (Saturday) in the weekday chips (frame 1, and on the phone) reads as a "$" sign, and the struck "F" reads as a currency mark.
- The Physics heading is outranked by the archive headings below it (frame 1 against frame 2).
- The compact physics list's right column (878) does not line up with the 806 column of the grid used everywhere else.
- "detailed description" (frames 2–4) is set in grey, unlike every other link, so it looks disabled, or like a note from the maker, not a link.
- The clock appears twice: the weekday chips in the first screen repeat the bottom week table in miniature.
- Phone: the header is one row, and Search, Submit, Donate and Log in can all be reached. The first screen says what arXiv is and offers subject search. But the clock block takes the lower third, and no subject appears until below the fold. On the old phone page Physics archives were visible from the first scroll.
- The footer line "Unofficial design concept. Not affiliated with arXiv." is a disclaimer for the concept, which is fair here. Nothing else reads as a note from the maker to themselves.

## 11. Seen before
Yes, in part. IBM Plex Sans with Plex Mono codes, a near-black header bar and a left gutter of mono labels is the now-familiar "considered documentation site" look (Plex-era IBM docs, many design-system sites). The big red departure-board numeral is a known move from transit and status pages. The combination, a timetable heading an archive index, is particular to arXiv, and it keeps the page from being only this year's template.

## 12. Against the old page
**What the old page lost:** density. The old page fit the whole taxonomy into about two screens, showed most of Physics on the first screen, and let a regular scan a whole archive's subjects as one sentence after "includes:". Mathematics, Computer Science and the other headings also sat at one even rank. The new page takes twice the height to show the same links.

**Would a regular know where they are?** Yes. It has the same logo and bar, the same intro text word for word, the same subject select with Search / Form Interface / Catchup, the same archive order, and the same new / recent / search triplets.

**Which looks cared for, and which would you remember?** The new one, clearly, on both counts. The old page is browser-default blue links in a run-on list, with no figure and no white space that does any work. The new page has a reason to exist above the index (when the next papers come out), a gutter of codes that suits how its users talk, and an ending that closes the opening.

## Three changes, in order of effect
1. **Give Physics one form.** Set the "Physics" group heading at the same size and with the same gutter treatment as "Mathematics" and "Computer Science". Set gr-qc through quant-ph on the same four-column grid as everything else, with the right column on the 806 edge, so the first screen has one grid and the group outranks its archives.
2. **Shorten the middle.** Cut the gaps between groups in frames 2 and 3 from about 110 px to about 60 px. Pair the short groups (q-fin with stat, eess with econ) side by side in the two halves of the grid, so the empty fourth columns are used and frames 2 and 3 stop being one even ladder.
3. **Say the week once.** Drop the weekday letter chips under the clock, which repeat the closing table and render the struck S as "$". Put a single line under "in 14 h 3 min" instead, linking to the week at the foot ("This week's schedule ↓"), so the clock stands alone at the top and the table is the only full answer at the end. Also set "detailed description" in link blue.

## One thing to protect
The clock and its return: the red 20:00 with the countdown at the top, answered by the week table with Thursday ruled "next" at the foot. It gives the page its idea and its ending.

## One word
**composed**

## Scores
| | |
|---|---|
| Idea | 7 |
| Reach of the idea | 5 |
| Use of empty space | 7 |
| Grouping | 6 |
| Tempo | 5 |
| Ending | 7 |
| Pictures | 4 |
| Finish | 7 |
| Overall | 7 |

**Old against new:** the new page is **much better**. It keeps every link and the order a regular relies on, and adds an idea, a hierarchy and an ending. The price is the old page's density and the Physics grouping.
