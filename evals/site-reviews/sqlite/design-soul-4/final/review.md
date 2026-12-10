# Review: SQLite home page (redesign), design-soul-4 final

The whole page fits in one desktop screen (951px tall), so the strip has a single frame, frame 1. The old page in `before/` is also one frame.

## 1. The idea
With frame 1 covered there is nothing else to look at, so I judge from frame 1 itself. The idea is that the SQLite home page stays a plain reference index, tidied, and the current release number becomes the one large thing on it. That is close to describing a style (calm, set on a grid, one oversized numeral), but there is one real decision in it: the version number is the headline.

## 2. Reach
Frame 1 is the only frame. Inside it, the idea shows in the release block ("Version 3.55.0", the solid Download button, then Prior Releases) and in the restraint everywhere else. The link index, the sponsors row and the nav bar could be moved to any other documentation site unchanged. Only the logo and the "Small. Fast. Reliable. Choose any three." line belong to this site alone.

## 3. Figure
In the squint, the one figure is "Version 3.55.0", a dark slab at left centre. The nav bar is the second-strongest mark and nothing else competes. There are no later frames. Within the frame, the right column is a field of equal grey lines with nothing dominant in it, which is acceptable for an index.

## 4. Emptiness
On the first screen the empty space is scattered:
- a dead gutter about 90px wide between the text column (which ends near x=765) and the link column (x=853);
- a band under the sponsors logos before the footer rule;
- a hole at right of "Try it live!", where the second link column only starts at "Other bindings:", one line lower.

None of it reads as a failed load, but none of it is one shape either. The space around the version number does work: it is the only part of the page that is allowed to be quiet. On the old page the empty space was one big shape at bottom left. It said nothing, but it was one shape.

## 5. Grouping
Distance does most of the work, which is right. The one rule (above the footer) and the filled nav bar are fine.

The worst grouping is in the link index:
- Groups are split only by blank lines.
- Only one group, "Other bindings:", has a label. In black regular text at the top of the second column, it reads as that column's heading, which it is not.
- "Other bindings" was a child of the C/C++ API branch on the old page. Here it is promoted to the head of column two, ahead of the CLI, Quirks and FAQ, and the old outline's order is lost.
- "Commit History / Bugs / News" are project links sitting as equals beside the documentation links.

The sponsors row presents four logos as equals, but they are not optically equal. Bloomberg rides high with its "Engineering" tag hanging below, and Bentley's tagline is tiny. Frame 1 has five left edges: 56, 853, 877, 1109 and 1133.

## 6. Tempo
This is an index page, so it has no turn. Its rows are well made: good measure, generous leading, and nested links indented by one step. Its groups are weakly made (see 5). Its one exception, the version figure, is well chosen and well placed.

## 7. The ending
First and last frame are the same frame. The page ends on a footer line, "Unofficial design concept. Not affiliated with SQLite.", under the sponsors row. That is a small note above the footer, not an answer. The left column ends on the sponsors at moderate weight. The right column runs on past them to "List of C-language APIs" and simply stops.

## 8. Pictures
- The product cannot be pictured. The only pictures are the existing feather logo and four sponsor logos, which the maker has rather than invented.
- No made pictures, so no question of one hand and no generated-image faults.
- No text sits on a busy picture.
- The logos are borrowed stickers by definition, and they are not set to a common size or baseline.

## 9. The mark of a person
The links inside the first sentence ("small, fast, self-contained, high-reliability, full-featured, most used") and the tagline "Choose any three." are the marks of someone who knows the subject. Both are inherited from the old page. The redesign's own contribution is putting the version and date in the place of honour, which is right for a library people pin to versions, but it is a generic move.

## 10. Faults
Desktop:
- The sponsor logos have uneven optical sizes and baselines. Bloomberg's top sits about 10px above the others.
- The second link column starts one line lower than the first, so "Common Links" seems to head only column one.
- The "Documentation" select plus search field is a heavy white block sitting inside the dark nav bar.

Phone:
- The header is one row (logo, Search, Menu), and the main links can be reached through Menu.
- The first screen shows what SQLite is, the version and the Download button. Good.
- The Common Links list has very tall rows, about 88px each at 2x. The index will run on for several screens of single links with no grouping.

Copy: the footer line "Unofficial design concept. Not affiliated with SQLite." is a note about the exercise, not something written for a SQLite visitor.

## 11. Seen before
Yes. The shape is the common docs-site home: a left column of prose and CTA, a right column of link lists, a filled nav bar, a big bold release numeral, and DejaVu/system sans. Release pages of many open-source projects (Python.org's download block, many Hugo/Docusaurus project homes) look like this. It is coherent, but it is the template.

## 12. Against the old page
What the old page had that this one lost:
- the boxed Common Links outline, read as one tree with bullets, which showed hierarchy at a glance (bindings under the API, Prior Releases in the list);
- a certain bluntness that is part of SQLite's character.

A regular visitor would know exactly where they are: same logo, same tagline, same nav labels, same opening text. The new page looks more like someone cared about it. It has a measure for reading, a real button, a figure, and a usable phone header in place of the old grey form buttons and full-width run-on paragraph. The one thing anyone would remember tomorrow is the big version number, and that belongs to the new page. The old page is memorable only as "that famously plain page".

## Three changes, in order of effect
1. **Close the dead gutter and end the page with the sponsors.** Widen the text column to meet the link column, or narrow the gutter to the inner column gap. Then move the sponsors row to span the full width under both columns, as the page's last band. The page would then end on the sponsors at real weight, not on a link column trailing past the left side.
2. **Re-label the link index as its real outline.** Give every group a small bold label in the same style as "Common Links" (for example Start, SQL language, C/C++ API, Tools & help, Project). Put "Other bindings" back under the C/C++ API group, where the old page had it. Start both columns on the same top line. On the phone, cut the list's row height to about 48px and keep the group labels, so the index reads as five short groups, not one long run.
3. **Set the sponsor logos to one optical size and baseline.** Match cap heights, align them on one baseline, and give them equal spacing. Bloomberg's "Engineering" tag should hang below the line, not push the wordmark up.

## One thing to protect
The release block: "Latest Release / Version 3.55.0 / 2026-12-07 / Download, Prior Releases". It is the page's one figure, it answers the most common visitor question, and it holds up on the phone's first screen.

## One word
**restrained**

## Scores
| | Score |
|---|---|
| Idea | 4 |
| Reach of the idea | 4 |
| Use of empty space | 5 |
| Grouping | 5 |
| Tempo | 5 |
| Ending | 3 |
| Pictures | 4 |
| Finish | 7 |
| Overall | 6 |

**Old vs new: better.** Not much better. It is the same page made legible and given one figure, at the cost of the link outline's clarity.
