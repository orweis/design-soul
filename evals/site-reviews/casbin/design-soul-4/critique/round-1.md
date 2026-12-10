# Fresh eyes, round 1: Apache Casbin home page

**1. The idea.** With frame 1 covered, the page's idea is one small model file that grows by visible diffs (+ lines in a margin bar), each change checked by a single `e.Enforce(...) → true/false` line under the block. Your program never changes; the file does. That is an idea, not just a style.

**2. Reach.** The idea is at work in frames 1, 2, 3, 4 and 9 (model, the `false` case, roles added as + lines, the `-`/`+` swap to a MySQL adapter, the closing restatement). Frame 5 carries it partly: "the same file, in every language", with the loading line in each card. Frames 6 and 7 (editor screenshot, customer logos) and the footer could be lifted onto any other open-source site unchanged.

**3. Figure.** In the squint, the figure of the first screen is the grey code slab on the right. The headline is the darker mass, though, so the two compete rather than one leading. Later frames: 2 has one figure (the code box). 3 has one (the diff block). 4 has one (the wide diff strip), with the storage list and "And when they grow" as a weaker second row. 5 has several of equal weight: six cards, then a row of fourteen links. 6 has one (the editor). 7 has none: a grid of logos at equal weight. 8 has one (the closing code). 9 is the same as 8.

**4. Emptiness.** On the first screen the empty space is a large rectangle at the top right, above the code box, which starts about 270px below the headline. It is one shape, but it frames nothing. It reads as the code box having slipped down, not as a chosen pause. Frame 6's band above "Every edit on this page, you can make in your browser." is allowed to be quiet, and that is good in principle. In practice the roughly 450px of blank above the sentence plus the off-centre placement make it look like a section that failed to load. The gaps after frame 2's closing sentence and after frame 3's diff are generous and read as intended.

**5. Grouping.** The grey band behind frame 5 and the purple band in frame 6 do what distance could. The page already separates sections by space, so the bands are a second system. In frame 5 the six language cards are ruled off as equals, but Go (20.5k stars, the original) is not the peer of five ports at 1.3k to 2.9k. Below them, fourteen more languages sit in a single inline row of equal links. In frame 7 the logos are equal cells but not equal marks: HPE and Sphereon are tiny, the ghosted wordmark in row 3 is unreadable, and VMware and Tencent are faint beside NVIDIA and Honeywell. Worst frame for left edges is 6/7: the editor and its caption at about 32px, the headline at 120, the logo grid starting near 165 and the side note at 560. That is four left edges.

**6. Tempo.** The strip moves. The turn is frame 3 ("Add roles. Your program does not change."), where the first + lines appear. The peak is frame 4, where the diff goes full width in large type and the file becomes a database. After that the tempo drops: 5, 6 and 7 are three reference panels in a row (languages, editor, logos), interchangeable in order. Frames 1 and 2 are near-duplicates, the same model printed twice, one screen apart.

**7. The ending.** Frame 8 answers frame 1 directly and at the same weight: same split layout, same buttons, the model now carrying its five + lines and `→ true`. That is a real answer. But it is the fourth time the full model is printed, so the answer lands as repetition, not as payoff.

**8. Pictures.** The thing itself is shown twice. The code is the product, and frame 6 is a real screenshot of the Online Editor with its role graph, which is good. Language logos are stickers, but they work as identification. The customer logos are stickers by definition. Nothing is generated, and no text sits on a busy picture. The editor screenshot is in another hand (dark Monokai panes, small UI type) from the page's own pale code boxes. It is acceptable because it is a screenshot, but it is the only dark mass before the footer.

**9. The mark of a person.** `e.Enforce("alice", "data2", "read") → false` with "No line lets alice near data2." under it, then the same call flipping to `true`, "Through data2_admin." Also "Your program, before and after" showing one identical line. Only someone who knows that the pitch of Casbin is "the call does not change" would stage it that way.

**10. Faults.**
- The hero code box is not top-aligned with the headline, which leaves the dead rectangle top right.
- In frame 2 the "Policy lines" gloss floats well below "Matchers" with a gap that matches nothing in the code.
- Frame 6 has the dead band described in question 4.
- The logo wall in frame 7 has illegible and microscopic marks.
- In frame 7 the "See what they built." line sits on a different baseline from the headline it belongs to.
- The `→ true` lines sit outside the grey box at an indent that matches the code text, not the box. This is consistent but looks like a stray line in frame 1.
- Phone: the header is one row (logo, search, Menu), and the first screen says what the page is. The code starts only at the very bottom, and its matcher line wraps with a manual `\`, which is fine.
- The footer line "Unofficial design concept. Not affiliated…" is a maker's note to the reviewer, not to a visitor.

**11. Seen before.** Yes. An Inter headline on the left, a pale code panel on the right and diff-highlighted code down the page is the 2023–2026 developer-tool landing (Prisma, Resend, Turso and Vercel docs pages). The diff-as-narrative is the part that is not template.

**12. Against the old page.** The old page had a strong brand colour field, the rotating "for web apps / clouds" word, and a logo strip on the first screen. A regular visitor would miss all three. The purple survives only in buttons and the frame 6 band, so they would know the nav and the gopher, but the page would feel like a different site. The old page was a stack of clip-art features (scales, icon webs, cloud servers) with centred text. The new one plainly looks like one person cared, and it is the one I would remember tomorrow, for alice and data2.

## Verdict

**Three changes, in order of effect**

1. **Merge frames 1 and 2 into one.** Top-align the hero code box with the headline, so the empty top-right rectangle is gone. Set the Request, Policy, Effect and Matchers glosses in the hero block's margin, beside their own sections. Frame 2 then shrinks to the `→ false` call and "That is the whole of it…". The model is printed once before roles are added, not twice.
2. **Make the ending show only what changed.** In frame 8, drop the full model. Show just the five + lines from frames 3 and 4 stacked together, over the one unchanged `e.Enforce(...)` line, so "Five lines later, it is still one call" is literally those five lines and one call. The page then closes on the shortest version of its idea, not on a reprint.
3. **Fold frame 6's sentence into the editor band.** Delete the white gap above it, put the sentence inside the purple band on the 120px edge above the screenshot, and pull the screenshot and caption in to the same 120px edges. In frame 7, drop marks that cannot be read at cell size (the ghosted wordmark, Sphereon), or scale them to a common optical height.

**One thing to protect:** the running diff, meaning the same model file gaining + lines with a single Enforce line and a short plain sentence under each block (frames 3 and 4 especially).

**One word:** *composed*

## Scores

| | |
|---|---|
| Idea | 8 |
| Reach of the idea | 7 |
| Use of empty space | 5 |
| Grouping | 6 |
| Tempo | 6 |
| Ending | 7 |
| Pictures | 6 |
| Finish | 6 |
| Overall | 7 |

**Old vs new:** the new page is **much better**.
