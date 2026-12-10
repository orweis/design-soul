# Review: Apache Casbin home page (redesign)

Strip frames, new page: 1 hero with annotated model file · 2 "Add roles. Your program does not change." · 3 "Move the rules into your database." plus adapter list · 4 "The same file, in every language." (tinted band) · 5 "Every edit on this page, you can make in your browser." (purple band, editor screenshot) · 6 "Hundreds of projects use Apache Casbin." logo wall · 7 "Five lines later, it is still one call." plus top of footer · 8 legal footer.

## 1. The idea
With frame 1 covered: one small policy file is edited a few lines at a time, and the call your program makes, `e.Enforce(...)`, never changes. That is a real idea, not a style.

## 2. Reach
The idea is visibly at work in 1, 2, 3 and 7: the same alice/data1/data2 example grows through diffs, and each frame ends on the same `Enforce` line. Frame 4 carries it in words and with the per-language loader snippets ("Only the line that loads the model does"), so it half counts. Frame 5 uses the old editor screenshot with a different example (reader/writer/cathy/admin), so the thread breaks there. Frame 6, the logo wall, and frame 8, the legal footer, could go onto any site unchanged. The adapter word list in frame 3 could too.

## 3. Figure
Squint: the single figure is the grey code panel on the right. The headline is a close second, so the screen reads as a balanced pair rather than one figure. That is fine for a two-column hero but not strong.
Later frames: 2, one (the diff panel). 3, two of equal weight (the full-width diff, then a three-column word list beside two paragraphs). 4, none: six equal language columns and a row of links. 5, one (the editor screenshot on purple). 6, one (the logo grid as a mass). 7, one (headline and diff in balance, like frame 1). 8, none.

## 4. Emptiness
On the first screen the empty space is the lower-left quarter, under the OpenSSF line, beside the run of `Enforce` lines and the closing paragraph. It is one shape and it is earned, because the right column keeps talking. Inside the right column, though, the two `Enforce` lines sit about 75px apart with nothing between them. That reads as a missing line, not as a pause.
Frames 2 and 3 are allowed to be quiet. Frame 2's left column ends early and leaves calm space beside the diff. The bands in 4 and 5 have generous top padding. Nowhere does a large gap look like a section that failed to load, except the space between the end of the adapter list in frame 3 and the grey band of frame 4, which is a little long.

## 5. Grouping
- The grey code panels are boxes, but they earn it: code needs a ground. The `Enforce` result lines fall outside the box, though, so in frames 1 and 2 the answer looks detached from the file that produced it.
- In frame 4 the six language columns are split by vertical rules that distance alone could handle. The second-tier languages are a run of underlined links below the columns, which reads as a different list rather than a lesser group of the same thing.
- The six language columns are presented as equals but are not. Go has 20.5k stars against 1.3k for PHP and .NET. The page even prints the counts, but gives every column the same width.
- In frame 6 the logos are presented as equals, but the fifth row mixes named brands with bare marks (a green trefoil, a blue "C", an orange knot, a blue house) that no visitor can identify.
- Worst frame for edges: frame 3. Headline and diff panel at 120, the minus/plus gutter at about 135, the code at about 165, the result line at about 165, the word-list columns at 120, 317 and 515, and the right text at 760. That is six left edges.

## 6. Tempo
It moves. The turn is frame 3, where the rules leave the file for a database: the panel goes full width and the grid breaks. The peak is frame 5, the purple band with the live editor. Frames 4 and 6 are the slack: both are "many logos in a grid" frames, and they are nearly interchangeable in weight. Frames 1, 2 and 7 share the same two-column composition on purpose, which works as a refrain.

## 7. The ending
Frames 1 and 7 side by side: frame 7 answers frame 1 directly, at the same headline size. "Five lines later, it is still one call." It shows the cumulative diff and the same `Enforce` line returning `true` where the hero's returned `false`. This is the best ending this page could have. The weakness is that the diff in frame 7 repeats the diff from frame 2 line for line, so the answer brings nothing new. The footer then repeats the star counts from frame 4.

## 8. Pictures
The thing itself is shown, and it is the code: the model file and policy are the product, and they are on the first screen. The editor screenshot in frame 5 is the real tool, but it is a dense, dark, tiny screenshot inside a purple band, in a different hand (dark editor theme, coloured graph) from the light, quiet code panels around it, and its example does not continue the alice/data2 story. The language and company logos are other people's stickers, used honestly. There are no generated images. No text sits on a busy picture. The Apache Incubator logo in the footer is dark on near-black and almost disappears.

## 9. The mark of a person
"No line lets alice near data2." under the `false` result, and "Through data2_admin." beside the `true` in frame 2. Also the side note "Need attributes instead of roles? One matcher does it: `m = r.sub == r.obj.Owner`". Only someone who uses Casbin would write those.

## 10. Faults
- Frame 1: the two `Enforce` lines are far apart and hang outside the grey panel, so the answer looks orphaned.
- Frame 5: the editor screenshot's text is unreadable at page scale, and the caption under it is split from its button ("Open the Online Editor" sits at the right edge, on its own).
- Frame 6: the unnamed marks in the last row, and a ragged last row of five under rows of seven.
- Frame 8: the incubator logo is nearly invisible.
- "Unofficial design concept. Not affiliated with..." in the footer is the maker's note, not a line for a visitor. It is fine for a concept, but it must go if this ships.
- Phone: the header is one row (logo, search, Menu), every main link is reachable through Menu, and the first screen says what the page is. On the phone, though, the code panel starts below the fold, so the idea does not show on the first phone screen.

## 11. Seen before
A two-column hero with an Inter headline on the left and an annotated code panel on the right, then a logo wall and a dark four-column footer. This is the developer-tool template of the last few years (Stripe docs, Prisma, Resend, many Vercel-era landings). What lifts it above the template is the running example and the diffs, not the shape.

## 12. Against the old page
The old page had a strong brand-coloured hero with the name "Apache Casbin" huge in it, a sense of occasion, and a dark-mode toggle. The new page drops the giant name, the purple-gradient hero and the generic icons (good riddance to the icons and the clip-art database). A regular visitor will still know where they are: the same nav, the same gopher logo, the same purple and the same editor screenshot. The new page clearly looks more like one person cared about it. The old one was a stack of feature cards with stock illustrations. The new one teaches the library in four frames. The new one is also the one I would remember tomorrow, for "Five lines later, it is still one call".

## Three changes, in order of effect
1. **Replace the frame 5 editor screenshot with the editor opened on this page's own example**: the alice/data1/data2 model and the data2_admin role, with the request `alice, data2, read` answering `true`. Crop it to the model, policy and result panes at a legible size, so the peak frame continues the story instead of switching to reader/writer/cathy. (This is a real state of the real editor, not an invented picture.)
2. **Make frame 7 add something new instead of repeating frame 2's diff**: show the database adapter line from frame 3 together with the role lines as the final file, and set the four `Enforce` results from the page (true, false, true via role, true from the database) as one column. The ending then sums up the whole page rather than one step of it.
3. **Pull the `Enforce` result lines into the code panels (frames 1, 2, 3, 7) as their last row**, on a slightly different tint, and close the 75px gap between the hero's two results. Then rebuild frame 4 without vertical rules, with Go given the lead column its star count justifies, and the second-tier languages set as a quieter list of the same kind. Do the same for frame 6: name or remove the unidentifiable marks.

## One thing to protect
The running example: one small policy file grown by visible diffs, with the same `e.Enforce("alice", "data2", "read")` call returning `false` in frame 1 and `true` in frame 7, plus the plain, expert margin notes that explain each line.

## One word
**composed**

## Scores
| | |
|---|---|
| Idea | 8 |
| Reach of the idea | 6 |
| Use of empty space | 7 |
| Grouping | 6 |
| Tempo | 6 |
| Ending | 7 |
| Pictures | 5 |
| Finish | 6 |
| Overall | 7 |

**Old vs new: much better.**
