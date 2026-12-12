# Review: link-board front page (redesign)

Strip frames: 1 = header, stories 1-20, "How are stories ranked?" chart and "Not only votes" note; 2 = stories 21-30, then the orange band opens with "Why is A ranked below B…"; 3 = the A/B chart on orange, "You can't derive rank from votes and time alone", then stories 31-40 start beside "And the next thirty."; 4 = stories 32-50 beside the second chart and the More button; 5 = stories 51-60 and the footer.

## 1. The idea
With frame 1 covered: the front page explains its own ranking. Every story is also a point on a points-against-age chart, and the upvote triangle doubles as the plot mark. This is an idea and not just a style. The chart is drawn from the page's own data, and the triangle ties the list to the chart.

## 2. Reach
The idea is at work in frames 1, 2-3 (the orange band, with today's real A and B plotted against the FAQ's question) and 4 (the second chart for stories 31-60, "next to read: #31", the More button). Frame 5 is just a list, and it is meant to be. The story rows themselves could be lifted onto any HN clone unchanged, but that is correct for this page. The weak spot is the right column beside stories 21-30 in frame 2: nothing is there, so the idea drops out for a whole screen.

## 3. Figure
In the squint the figure of the first screen is the right column: the bold "How are stories ranked?" headline and the dark cluster of triangles at the top right of the chart. The story list, which is what the page is for, reads as grey texture. On a front page whose job is the links, that is backwards. Later frames: frame 2 has one dominant thing (the orange band and its quote). Frame 3 also has one (the A/B chart with the line from A to B). Frame 4 has two things of nearly equal weight, the chart and the orange More button. Frame 5 has none, which is right for the tail of a list.

## 4. Emptiness
On the first screen the empty space is scattered: a margin left of the numbers, a wide gutter between the list and the sidebar (roughly x 820-870), and a ragged gap under the sidebar text. It is not one shape. Frame 5 and the lower right of frame 4 are allowed to be quiet, and that works. One gap reads as missing content. In the orange band (frames 2-3), the right half beside the big quote and beside "You can't derive rank…" is a slab of empty orange, about 700px wide, that frames nothing. It looks like a second column that failed to render. The empty right column beside stories 21-30 in frame 2 has the same problem on a smaller scale.

## 5. Grouping
Distance does the grouping, which is good: the extra space after every tenth story (10/11, 20/21, 40/41, 50/51) groups the stories in tens without any rules. The orange band is the one box. It has earned its place, because it marks the one argument the page makes. The rows of 60 stories are not really equal. Some have 3 points and some have 1,682, and the chart knows this while the list does not show it. The worst frame is frame 3, with about four left edges: the band's text at x≈124, the chart's axis labels at about 140 and the plot at 170, the story numbers at about 134, and the sidebar at 876.

## 6. Tempo
The strip moves. It starts as a list with a quiet explainer (frame 1). The turn is the orange band at the bottom of frame 2. The peak is frame 3: the A/B chart, with today's real pair (#38 GPT-6.3 Astra, 477 points, page two, against #27 Ask HN, 327 points, front page) joined by a line. Then it settles into "And the next thirty" (frame 4) and the plain tail (frame 5). Frames 4 and 5 are the same list continuing. Frame 4 earns its place with the second chart, but the second half of frame 4 and all of frame 5 are interchangeable.

## 7. The ending
Frame 1 asks "How are stories ranked?" with a chart where #1 is the orange triangle. Frame 4 answers it at the same weight with the same chart: the stories already shown are now hollow, #31 is orange, and there is a More button. That is a real answer, but it arrives in frame 4. The actual last frame (5) is ten plain rows and a thin footer, and it ends on "Unofficial design concept." The closing answer sits above the last ten stories, not at the end.

## 8. Pictures
The thing itself is shown, because the stories are the plotted points, labelled by rank. All the pictures are by one hand: three charts in one language (filled triangle = front page, hollow = 31-60, orange = next to read), and the third chart is reversed out to white on orange. Each chart shows something particular, today's data and not a sticker. No text sits on a busy picture. There are no generated-image faults. In the small "Not only votes" chart (frame 1) the triangles bunch up at the right, too small to read, and it has no axes. It reads as a thumbnail of the first chart rather than its own point.

## 9. The mark of a person
Using the upvote triangle as the scatter-plot mark. Also: "#23 is here with 3 points: votes and time are not the whole rule. Some links are picked for a second chance at the front page." Only someone who knows HN's second-chance pool would point at that row. Quoting the FAQ's own "Why is A ranked below B" and then filling in today's A and B is the same kind of knowledge.

## 10. Faults
- Mobile: the header is one row, but the nav is clipped. "ask |" fades out and show, jobs and submit can't be reached from the header. The old page wrapped to two rows and kept every link.
- Mobile: the chart's caption wraps awkwardly ("Orange is next to / read."). The y-axis label "points" sits on the headline.
- Mobile: the first screen does show what the page is: the chart, then stories 1-10.
- Desktop frame 1: the sidebar headline is the largest type on the page and outweighs every story title.
- The "Not only votes" chart has no axes, so its points can't be read.
- The footer line "Unofficial design concept. Not affiliated with Hacker News or Y Combinator." reads as the maker's note, not as something for a visitor.
- "Why is #38, with 477 points, on page two?" in frame 1 links to a story that, on this merged page, is not on another page at all. It is 38 rows further down the same scroll.
- Nothing is visibly broken, clipped or colliding on desktop.

## 11. Seen before
The left column is HN itself, kept on purpose. The explainer sidebar with annotated scatter plots is the Upshot/Pudding data-explainer shape. The full-bleed brand-colour band with a giant bold pull quote is this year's landing-page move. Putting that kit on the HN list is new. The parts are not.

## 12. Against the old page
The old page had more density and pure silence: 25 stories in the first screen at small type, nothing competing with them, and every link reachable on the phone. This page shows about 19 stories in the first screen and gives the right third of the width to an explainer. A regular would know where they are at once: the same header, rows, grey metadata and triangles. But they would read the explainer once and then have to scroll past it every visit. That is the real risk, an explanation pinned to a page people visit twenty times a day. This page looks more like someone cared about it, and it is the one you would remember tomorrow. The old page is the one regulars would defend.

## Three changes, in order of effect
1. **Fill the empty right half of the orange band.** Move the A/B legend text and "You can't derive rank…" into the right column beside the big question, so the band reads as one spread. Or narrow the band's content to one centred measure. Either way the 700px orange slab should stop looking like a column that failed to load.
2. **Give the list back the first screen's weight.** Cut "How are stories ranked?" to the size of a story title or smaller, let the first-screen chart be the sidebar's only figure, and make the explainer collapsible and remembered (closed after the first visit) so returning readers get the old density back.
3. **Drop the axis-less "Not only votes" chart and fold its point into the main chart.** Outline the #23 triangle and the Show HN stories in orange there, with the second-chance note as their caption. Then use the freed sidebar space to keep the chart sticky beside stories 11-30, so the right column beside frame 2 is not empty. On the phone, let the nav scroll sideways or wrap to two rows so show, jobs and submit can be reached.

## One thing to protect
The upvote triangle used as the plot mark, with each story's rank labelled on it. This is what makes the list and the chart one thing. It also drives the orange "next to read" thread from #1 to #31.

## One word
**composed**

## Scores
| | |
|---|---|
| Idea | 8 |
| Reach of the idea | 7 |
| Use of empty space | 5 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 6 |
| Pictures | 7 |
| Finish | 6 |
| **Overall** | **7** |

**Against the old page: better.** This page has an idea, a peak and one hand throughout. It loses first-screen density, the restraint regulars value and phone nav reach, so it is better and not much better.
