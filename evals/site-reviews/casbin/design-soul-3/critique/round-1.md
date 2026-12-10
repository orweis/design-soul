# Round 1: Apache Casbin home page (redesign)

Strip frames: 1 hero and first model; 2 "Four sections. Nothing else." and start of "Add a role"; 3 the RBAC diff, then the model table begins; 4 the model table; 5 "Through all of that, your code has not changed."; 6 the dark band with "Change the effect. Deny wins." and the giant coral "false"; 7 the language table; 8 the facts list and the adopter names; 9 "Write yours."; 10 the footer.

## 1. The idea
Your authorization is one file. The page tells it as one running diff of `model.conf` and `policy.csv`. The same `e.Enforce("alice", "data2", "write")` call answers false, then true, then false, and the code never changes. This is a real idea, not just a style.

## 2. Reach
The idea is visibly at work in frames 1, 2, 3, 4, 5, 6 and 9, and in frame 10's `# end of model.conf`. Frame 7 half carries it: the "The call" column does, but the Stars and Repository columns are a generic table. Frame 8 could be lifted onto any library's site unchanged. "Where policy lives / At scale / Where roles come from / What it does not do" is a standard two-column fact list. The wall of adopter names is the usual "trusted by" block set as type.

## 3. Figure
In the squint, the figure of the first screen is the two-line headline. The code below it reads as even grey texture, and the "→ false" that should be the payoff barely registers.
- Frame 2: one thing, the four bracketed section names.
- Frame 3: one thing, the highlighted diff.
- Frame 4: none. It is ten equal table rows.
- Frame 5: one thing, the sentence.
- Frame 6: one thing, "false". It is the strongest figure on the page.
- Frame 7: none. It is equal rows.
- Frame 8: the names wall dominates, but by sheer mass rather than intent.
- Frame 9: one thing, "Write yours."

## 4. Emptiness
On the first screen the empty space is one shape: the whole right half, from x≈860 to 1440, from the headline down. It continues down the page as a single right-hand margin, which is coherent. Frame 5 is allowed to be quiet, and that is right. But the gap above "Through all of that" (about 400px of nothing after "All supported models") and the gap below it before the dark band (about 350px) together read as a page that has stopped loading, not as a breath. The vertical gutter rule also ends about 200px before the band, so the silence has no thread through it.

## 5. Grouping
- Frames 3–4 and 7 use a hairline under every row where row spacing alone would do. The highlighted code already marks each row.
- The model table has a row that is not an equal: ACL is the baseline that every other row edits. It sits as row one with no distinction.
- In the language table, Go (`apache/casbin`, 20.5k) is the reference implementation, yet it is set as one row among eight.
- The adopter names are a run-on paragraph. That flattens Microsoft and Zilliz into the same weight, which is fine here.
- The worst frame is 8, with six left edges: gutter rule 120, content 136, value column 400, the "Filtered loading" and "Role managers" links at 408 (8px off their own text), and the inline "Adapters" link. Frame 9 adds the right column at 984.

## 6. Tempo
Yes, the strip moves.
- Frames 1–4 build steadily, all white and monospace.
- The turn is frame 5: one large sentence, alone.
- The peak is frame 6: the only dark band, and "false" at poster size in coral.
- After the peak the page drops into reference material. Frames 7 and 8 are interchangeable with each other and with frame 4: rows, rules, small type. Three of ten frames are the same frame.

## 7. The ending
Yes. Frame 1 shows a filled `model.conf` and asks you to edit it. Frame 9 shows the same eight lines emptied, with a cursor on line 2 and "Write yours." Frame 10 closes the file with `# end of model.conf`. The last frame answers the first. That is the best structural decision on the page.

## 8. Pictures
There are almost none: the gopher mascot in the nav and again in frame 9. The code is the picture, and that is the right call. It is one hand throughout, with the same mono, the same lilac highlight and the same strike-through. The frame 9 gopher is a sticker, dropped under the `go get` command with no job to do. No text sits on a busy image, and there are no generated-image faults.

## 9. The mark of a person
Several details show someone who knows this subject:
- The `ACL → RBAC` tag beside the filename in frame 3.
- "The program that asks the question was not rebuilt."
- The deny row's `&& !some(where (p.eft == deny))` shown as the single highlighted delta.
- "it is not designed as a password container".
- "Stars as shown on casbin.apache.org, read 10 December 2026."

Only someone who has written Casbin models picks `g = _, _` and the `priority(p.eft) || deny` line as the things to highlight.

## 10. Faults
- **Frame 6, "false":** the giant "false" sits with its baseline almost on the band's bottom edge (about 14px clearance). The gutter rule restarts at about y=655 right at the foot of the "f", so the two touch.
- **Frame 6, line numbers:** the diff elides lines with no ellipsis marker. The numbers jump from 5 to the policy file, and `g, alice, data2_admin` is numbered 7 when the previous frame's policy had five lines plus one added. A Casbin user will notice.
- **Frames 5–6:** the gutter rule breaks for about 200px before the dark band.
- **Frame 8:** the links "Filtered loading" and "Role managers" are indented 8px from their text column.
- **Frame 10:** the footer fills only the left 55%. The right side is a dead block next to the legal text.
- **Phone:** matcher line 8 wraps, and "&& r.act == p.act" continues at the code's left edge with no number and no hanging indent. It reads as a ninth, unnumbered line.
- **Phone, first screen:** the stack of button, link, OpenSSF line and "v3.11.0 released" pushes the file almost entirely below the fold. The page's idea is the file, and on the phone you do not see it.

## 11. Against the old page
**What was lost:**
- Search (with ⌘K), the language switcher (the old site is translated), the dark-mode toggle, and GitHub and Discord as icons. Search is a real regression for a docs-led project.
- Recognisable adopter logos. The names-as-type wall is cleaner, but logos are scanned faster than read.
- The screenshot of the live editor with its role graph. It showed the tool, not just the syntax.

**Would a regular visitor know where they are?** Yes. They would see the same gopher, the same name, nearly the same nav, and purple kept in the button.

**Care and memory:** The new page looks like one person cared about it. The old one is a template of hero, icon grid and illustrations with stock icons (scales, database cylinders, an icon tree). The new one is the page you would remember tomorrow, for the coral "false".

## Three changes, in order of effect

1. **Make frames 7 and 8 continue the file instead of switching to reference tables.**
   - Frame 7: set the same `e.Enforce("alice", "data2", "write")` from frame 6 once per language, as a single column of calls that all return `false`. Mark Go as the reference implementation, and move stars and repository names into a footnote line.
   - Frame 8: replace the fact list with the final `model.conf` and `policy.csv` printed once more, with margin notes pinned to the lines they concern. "Adapters" goes beside the `policy.csv` label, "Role managers" beside the `g` line, "Filtered loading" beside `policy.csv`, and "Not authentication" beside `r = sub, obj, act`.
   - Drop the row hairlines in every table and let spacing group the rows.
2. **Repair the frame 5 to 6 joint.**
   - Cut the empty space above and below "Through all of that" by about half.
   - Run the gutter rule unbroken into and through the dark band.
   - Give "false" at least 80px of band below its baseline, and move it so it clears the rule.
   - Show elided lines as `…` with correct line numbers in the deny diff.
3. **Restore what the regular visitor relies on, and fix the phone.**
   - Put search (⌘K) and the language switcher back in the nav.
   - Delete the frame 9 gopher, or move it to sit beside `# end of model.conf`.
   - On the phone, drop the OpenSSF and version lines from the hero so the code starts on the first screen, and give wrapped code lines a hanging indent with no line number.

## One thing to protect
The running diff from frame 1 to frame 6: the same `e.Enforce` call answering false, true, then a poster-sized coral false, with only the file changing. Together with the emptied file in frame 9, it is the whole argument of the page. No revision should break it into separate sections.

## One word
composed

## Scores
| | |
|---|---|
| Idea | 9 |
| Reach of the idea down the page | 7 |
| Use of empty space | 6 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 8 |
| Pictures | 5 |
| Finish | 6 |
| **Overall** | **7** |

## Against the old page
Much better.
