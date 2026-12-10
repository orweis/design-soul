# Round 1: SQLite home page, design-soul-4

The page is 1017px tall at 1440 wide, so the strip has one frame (frame 1). Below, "the first screen" means the whole 900px fold, and I treat the last 117px (the sponsor logos and a disclaimer) as the page's ending. Since the page is one frame, my answers point at regions of that frame.

## 1. The idea
With frame 1 covered, and going only on what is left: *the latest release is the headline, and everything else is a quiet index around it.* "Version 3.55.0" is the one large thing. That is an idea about priority more than an idea about SQLite. Apart from that it is a style: the old page's content set in a cleaner, roomier layout.

## 2. Reach
The idea is at work in the left column of frame 1 (Latest Release, the version number, the date, Download). Almost everything else could be lifted onto any other project's site unchanged: the two-column link index on the right, the sponsor row and the nav band. The one SQLite-specific line, "Small. Fast. Reliable. Choose any three.", is carried over from the old page and stays small in the top right, where it plays no part in the layout.

## 3. Figure
In the squint, the strongest mass is the **dark nav band**, not the version number. The band is the widest and darkest shape on the screen, and its right end is crowded with a dropdown, a search field and a Go button. "Version 3.55.0" comes second and the Download button third. So the figure is split: the page means the release to be the figure, but the chrome wins. With one frame there are no later frames to judge. The bottom row of four logos has no dominant item, and it should not need one.

## 4. Emptiness
The empty space on the first screen is scattered, not one shape:
- a gutter about 120px wide between the lede (which ends near x=750) and the link index (which starts at x=868);
- a band about 70px tall between the public-domain sentence and "Latest Release";
- a band about 145px tall between the Download button (bottom near y=652) and the sponsor line (y=797), which the left column does not use;
- a block of about 450 × 200px at bottom right, beside the sponsor logos and under the link index.

The gap under Download is the closest thing to a section that failed to load. It is too tall to be a pause and too short to be a rest. The bottom-right block is the leftover from a logo row that stops at x=928 on a 1384px measure, not a chosen quiet area.

## 5. Grouping
- Distance is used well in the left column. The old page's grey bordered box around Common Links is gone, which is a gain.
- The link index groups by distance but labels its groups four different ways: bold black ("Common Links"), a bold underlined link ("SQL Syntax", "C/C++ Interface Spec"), bold black with a colon ("Other bindings:"), and no label at all (the CLI/Quirks/FAQ group, and the Commit History/Prior Releases/Bugs/News group). These groups look like equals but are not set as equals.
- "Common Links" heads both columns, yet the second column starts one row lower (Other bindings at y=251, level with Features), so it reads as a heading over column 1 only.
- The group tops in column 2 do not line up with the group tops in column 1. CLI starts at y=409, against SQL Syntax at y=383, and Commit History sits mid-group against Window functions.
- "Prior Releases" appears twice on one screen: next to Download, and in the index.
- In the sponsor row, the four logos are spaced equally but are not optically equal. Bloomberg is a two-part lockup that rides higher than the others, Navigation Data Standard is small, and Expensify is heavy.
- Left edges in frame 1: x=56 (logo, nav, lede, version, sponsors, footer), x=868 (index column 1) and x=1109 (index column 2), plus the right-aligned tagline and search. That is three main edges, which is disciplined. The trouble is in the vertical rows, not the left edges.

## 6. Tempo
This is an index page, so it has no turn. Judging its rows, groups and one exception instead:
- **The exception** (the version block) is well made. It is large, has one accent, and pairs a primary button with a secondary text link.
- **The groups** in the index are uneven, as described under Grouping.
- **The rows**: index rows are evenly pitched and readable. The sponsor row is not finished.

The peak is the version number. The page has nothing that builds toward it or follows from it.

## 7. The ending
- **First:** logo, tagline and nav band.
- **Last:** four sponsor logos and an italic grey line, "Unofficial design concept. Not affiliated with SQLite."

The ending does not answer the opening. It is a small note above the footer, at much lower weight than the top. The old page also ended on sponsors, but under a "Sponsors" heading; here the heading has become a plain sentence.

## 8. Pictures
- The thing itself, a C library and SQL engine, is never shown. There is no SQL statement, no CLI session and no `sqlite3` line.
- The only made pictures are the feather logo and four third-party logos. These are logos, not illustrations, and there are no generated-image faults.
- No text sits on a picture.
- The logos come from four different hands, so the sponsor row is the one place on the page whose colour (Bentley green, NDS red and blue) is not the page's own.

## 9. The mark of a person
The ISO date "2026-12-07" under the version number, and the lede where each of "small, fast, self-contained, high-reliability, full-featured" links to its own page. Both are SQLite's own habits, and both are inherited from the old page. The redesign adds nothing that only someone who knows SQLite would have added.

## 10. Faults
- **Link break in the lede.** The link "high-reliability" breaks at its hyphen, leaving "high-" alone at the end of line 1 with its underline. It needs a non-breaking hyphen.
- **Heavy underlines.** Running text carries nine underlined links in five lines, at full weight. The lede reads striped.
- **Crowded search controls.** The right end of the nav band has three controls (a "Documentation" scope dropdown, the field and "Go") pressed against each other with about 4px between them.
- **Typeface.** The face looks like a system fallback (DejaVu-like), not a chosen face. Combined with the default-looking dropdown, the finish reads as unstyled in places.
- **Disclaimer note.** "Unofficial design concept. Not affiliated with SQLite." is necessary for a concept, but it is the maker's note to the reviewer, not a footer written for a visitor.
- **Phone, good:** the header is one row (logo plus a joined Search/Menu pill). Every main link is reachable through Menu. The first screen says what SQLite is and shows the version and Download. The tagline moves under the logo, at a readable size.
- **Phone, weaker:** Common Links becomes a single list with about 44px row pitch, so the index runs long. Whether the group labels survive is not visible on the first screen.

## 11. Seen before
Yes. This is the current sqlite.org home page with the boxes taken out and the release enlarged: the same logo, band, two-column split and sponsor row. The big move, an oversized version number with a solid primary button and a text-link secondary, is the standard pattern of a modern open-source project landing page. It is coherent, but it is not memorable in its own right.

## 12. Against the old page
**What the old page had that this one lost:**
- the visible nesting of the index (SQL Syntax with its children indented under it), which told you the structure at a glance;
- a "Sponsors" heading;
- a density that let the whole site fit inside one glance;
- a certain stubborn plainness that people recognise as SQLite.

**Would a regular visitor know where they are?** Immediately: same logo, same band, same words.

**Which looks more like one person cared about it?** The new one, modestly. It has real margins, a readable measure, a clear release and a search field in place of a bare word.

**Which would I remember tomorrow?** The old one, for its plainness. Or the new one's version number, but not the new page as a whole.

**Verdict:** better than the old page, not much better.

## Verdict

### Three changes, in order of effect
1. **Rebuild the right-hand index as one grid.**
   - Give every group a heading in one style. Use bold black text, not links, and make "SQL Syntax" and "C/C++ Interface Spec" the first link inside their groups.
   - Label the two headless groups with plain words, for example "Help" for the CLI/Quirks/FAQ group and "Project" for Commit History/Bugs/News.
   - Put "Common Links" over both columns with column 2 starting on the same row as column 1.
   - Set the group tops in the two columns on shared rows.
   - Remove the second "Prior Releases" from the index, since it already sits next to Download.
2. **Finish the bottom of the page.**
   - Close the empty 145px band under Download, so the sponsors follow the release block directly.
   - Restore a small "Sponsors" heading.
   - Set the four logos to one optical height on one baseline, spread across the full 56–1384 measure so the bottom-right hole disappears.
   - Move the disclaimer into a true footer row with a rule or a tint, so it no longer reads as the page's last word.
3. **Give the first screen one figure and a finished surface.**
   - Quiet the nav band's right end to a single search field: fold the Documentation scope into the field's placeholder or drop it, and drop "Go". The version number can then out-weigh the chrome in the squint.
   - Choose and load a real text face instead of the fallback.
   - Thin and offset the underlines in running text.
   - Bind "high-reliability" with a non-breaking hyphen.
   - If the release block needs more substance, add only what exists: a "Release notes" link next to Prior Releases. Do not add invented highlights.

### One thing to protect
The release block: "Latest Release", the large "Version 3.55.0", the ISO date, and the dark Download button with the text-link Prior Releases beside it. It is the one clear decision on the page, and it survives on the phone.

### One word
**restrained**. The change is small and mostly right, but its middle is unfinished.

## Scores
| Measure | Score |
|---|---|
| Idea | 4 |
| Reach of the idea | 3 |
| Use of empty space | 4 |
| Grouping | 5 |
| Tempo | 4 |
| Ending | 3 |
| Pictures | 4 |
| Finish | 5 |
| **Overall** | **5** |

**Old vs new:** this one is **better** than the old page.
