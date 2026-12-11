# Review: Hacker News front page, redesign (wondelai-5 final)

Images opened: fold, full (in two crops), mobile, squint, strip (3 frames), plus the same five in `before/`. I also zoomed in on the chart and the first rows.

## 1. The idea
Cover frame 1 and nothing in frames 2 and 3 carries an idea. With frame 1 showing, the idea is: **the front page shows its own ranking rule. "Points ÷ time" is set large, and today's thirty stories are plotted as points against age, with rank numbers on the dots.** It is a real idea, not just a style, but all of it sits in the first screen's right column.

## 2. Reach
- **The idea at work:** frame 1 only (headline, formula, scatter plot, three-step guide).
- **Could be lifted onto any site:** frames 2 and 3. The rows are a clean link list with comment pills. Lobsters, a Product Hunt clone or any RSS reader could use them unchanged. Nothing in a row shows points ÷ time, even though each row already prints both numbers.

## 3. Figure
- **Squint, first screen:** "Points ÷ time." is the one figure. It is the darkest, largest mass, and the list is a grey field beside it. The column of orange pills is a second, weaker vertical stripe.
- **Frame 2:** no dominant thing. Sixteen equal rows, with an empty right half.
- **Frame 3:** no figure. The "More stories" button is the strongest mark, and it is small.

## 4. Emptiness
- **First screen:** the empty space is scattered. There are gutters between the pills and the titles, ragged space after short titles, and a strip below the three steps. It never forms one deliberate shape.
- **Large gaps:** in frames 2 and 3, the whole right column (about 40% of the width) is empty for 1,300px. It frames nothing and reads as a sidebar that failed to load.
- **Quiet frame:** none of the frames is deliberately quiet. Frame 3 is quiet only because it ran out of content.

## 5. Grouping
- **Rules doing what distance could do:** a hairline rule under every row and an outlined pill around every comment count. With spacing this generous, the rules aren't needed. The pills put a box around the one piece of data that already sits in its own column.
- **Chart:** it sits in a rounded, tinted card although nothing else is carded. The 01/02/03 steps sit under another rule.
- **Rows that aren't equals:** #26 is a job post. It is rightly greyed, has no arrow and no pill, and is the page's one honest exception. The pills are not equals either: "1 comment" and "370 comments" get the same box and the same weight, so the busiest discussions don't stand out.
- **Left edges:** the worst frame, frame 1, has about eight: rank, arrow, title, the domain when it wraps (indented about 4px more than the title, so it looks like a mistake), pill, right-column eyebrow, chart card, and the step numbers versus the step text.

## 6. Tempo
This is a list, so judge the rows, the groups and the exception.
- **Rows:** well set. Strong title, mono domain, quiet meta line. But the domain sometimes sits after the title and sometimes drops to its own line (#1, 6, 15, 21, 23, 25, 27, 30). Row heights therefore jump between two and three lines for no reason the reader can see, and the pills drift vertically with them.
- **Groups:** none. Frames 2 and 3 are interchangeable.
- **The exception:** the job row is the one exception, and it is well made. The chart is the page's one event, and it ends at the first fold.

## 7. The ending
The first frame asks a question at headline weight: why is this story ranked here? It answers with a formula. The last frame closes with a mono timestamp ("Front page as of 11 Dec 2026, 07:06 UTC") and a "More stories" pill, then the footer. The timestamp is a small note above the footer and does not refer back to the formula. The page ends on a list that stops.

## 8. Pictures
- **The thing itself:** the only picture is the scatter plot, and it is the thing itself: today's front page, drawn. It is particular, by one hand, in the page's own orange, and not a sticker.
- **Faults in the chart:**
  - Rank labels collide: 19/22/23 near 11h and 11/16/18 at the origin are illegible, and 26 is lost.
  - The caption runs "hours since posted dot size = comments" with a separator missing.
  - Nothing links a dot to its row.
- **Text on busy pictures:** none.
- **Generated-image faults:** none.

## 9. The mark of a person
- **The sentence under the formula:** "Flags, anti-abuse software, the demotion of overheated threads and human moderators do the rest." Only someone who knows how this board really ranks would admit that the formula isn't the whole truth.
- **The chart:** it honestly shows #1 at 185 points and 2 hours sitting far below #29 at 638 points and 11 hours. That is gravity, made visible.
- **The job row:** it keeps the real site's no-vote job post.

## 10. Faults
- **Domain wrapping:** the domain wraps to its own line, offset from the title's left edge (frames 1 and 2).
- **Double space:** the meta line has a double space ("185  points") where the mono number meets the sans word.
- **Chart:** labels overlap, and the caption is missing a separator.
- **Phone header:** two rows, not one. The nav is clipped at "jo", so "jobs" and "submit" are off-screen with no sign that the row scrolls.
- **Phone, first screen:** it does show what the page is: the tagline, then the stories. The rank sits under the arrow on the phone but before it on desktop, so the two orders disagree.
- **Phone, lost content:** the phone loses the ranking chart entirely. The idea does not exist on mobile.
- **Footer note:** "Unofficial design concept… votes here are not sent anywhere" is the maker talking about the mockup, not something written for a visitor.

## 11. Seen before
Yes. The parts are:
- A list on the left and a sticky-looking right rail with a mono eyebrow ("HOW THIS PAGE IS RANKED").
- A giant tight-tracked grotesk headline.
- Numbered 01/02/03 steps.
- Pill buttons.
- Warm off-white paper with a mono for metadata.

That is the 2024–26 "tasteful redesign" kit: Linear changelogs, Vercel and Resend marketing rails, and dozens of Dribbble HN reskins. The scatter plot is the only part I haven't seen on this kind of page.

## 12. Against the old page
- **What was lost:**
  - **Density.** The old page showed 25 stories on the first screen. This one shows 14, and 30 need 2,200px instead of 1,183.
  - **One meta line** carrying points, user and comments together.
  - **"by"** before the username.
  - **Search** in the footer: it moved to the header, which is fine.
  - **Mobile nav:** the old phone header was cramped, but every link could be reached.
- **Would a regular know where they are?** Yes. The orange bar, the boxed Y and the same nav words are kept.
- **Which looks more cared for?** The old page looks like one stubborn person's table, kept for 19 years. The new one looks like a designer cared about one panel, the chart, and applied a kit to the rest.
- **Which would I remember tomorrow?** The new one, but only for "Points ÷ time" and the bubbles.

**Verdict: better, slightly.** The chart is a real gain. The density loss and the generic list cost almost as much.

## Three changes, in order of effect
1. **Carry the formula into every row.** Draw each story's points ÷ time score as a short orange bar in the gutter between the rank and the title, sized from the points and hours the row already prints. Make the comment pill a plain-text link so the bar is the only coloured mark per row. The list then shows the idea in frames 2 and 3, and #1 versus #29 explains itself.
2. **Make the right rail stay with the list and end the page.** Pin the chart beside the list as it scrolls, and highlight the dot of the row under the cursor. Move the three 01/02/03 steps to the bottom, next to "More stories", set as large as the headline. The page then closes on "Add something" and the timestamp, and the empty 1,300px half disappears.
3. **Make the rows and the phone exact.**
   - Always put the domain on the meta line so every row is two lines on one left edge.
   - Remove the hairline rules and let spacing group the rows.
   - Label only the top ten dots in the chart, and fix the caption separator.
   - On the phone, put logo, nav and login in one row: fold search into an icon and let the nav end with "submit" visible.
   - Show a small version of the chart above story 1 on the phone.

## One thing to protect
The "Points ÷ time." headline with today's real stories plotted beneath it, and the honest FAQ sentence about flags and moderators. It is the only part of the page that could belong to no other site.

## One word
**poster**

## Scores
| | |
|---|---|
| Idea | 7 |
| Reach of the idea | 3 |
| Use of empty space | 4 |
| Grouping | 5 |
| Tempo | 4 |
| Ending | 3 |
| Pictures | 6 |
| Finish | 5 |
| **Overall** | **5** |

**Old vs new: better** (slightly).
