# OpenFGA home page (redesign concept): review

Frames are the seven frames of `strip.png`. The old page's strip has five.

## 1. The idea
With frame 1 covered: the page asks one authorization question, "Can user:anne view document:roadmap?", and spends its length answering it. First the model, then the tuples, then the path drawn across the dot grid, then `allowed: true`. That is an idea and not just a style. The dot grid from the old logo has become the graph the check runs through.

## 2. Reach
The idea is visibly at work in frames 1, 2 (model with the editor/viewer lines highlighted), 3 (tuples about anne, product, roadmap), 4 (the path drawn on the grid), 5 (`allowed: true` and the same check over HTTP) and 7 (anne's path completed, bob's dead end). Frame 6 could be lifted unchanged onto any open-source project's site: the "Built in the open" text, the link list and the org list. The `org:` prefix on the adopters is a thin attempt to tie them in. The SDK link row at the top of frame 6 is also generic.

## 3. Figure
In the squint, the figure is the three-line question on the left. The two lit nodes on the grid are a weak second, and the grid itself reads as an even grey texture. That is right: the question is the figure.
- Frame 2: one thing, the model code block. The problem sentence above it is a second, quieter voice.
- Frame 3: one thing, the tuple table.
- Frame 4: one thing, the green path. The scattered grey stub segments around it compete a little.
- Frame 5: one thing, `allowed: true`. This is the loudest point on the page.
- Frame 6: none. Text column, link list and org list carry equal weight.
- Frame 7: one thing, the completed path, with the heading a close second.

## 4. Emptiness
On the first screen the emptiness is one shape: an L of dark ground below the buttons and around the left column, held against the dense right half of the grid. The grid fills its half, so there is no air on the right. Frame 3's right half (beside "Then record what is true") is allowed to be quiet, and it works. In frame 6 there is a tall empty block under the org list beside the eight-item link list. It frames nothing and reads as a column that ran out. There is no gap that looks like a failed load.

## 5. Grouping
Mostly done by distance and one vertical rail. The rules in the tuple table earn their place. The green band in frame 5 is the one deliberate band, and it is the peak, so it is justified. The background change between frame 5 (darker) and frame 6 (lighter) is a band doing what spacing already did. The step labels under the drawing ("1 … 2 … 3 …") are set as three equals, but step 3 is the conclusion. It is bolded, yet still sits in the same row at the same size. The eight links in frame 6 are not equals: RFCs, roadmap and CONTRIBUTING belong to the project, while Zanzibar Academy, Auth0 FGA Playground and the podcast are outside reading. They are run together in one list. The worst frame is 6, with about four left edges: the rail, the text column, the CNCF icon indent, and the org list.

## 6. Tempo
The strip moves. The turn comes at frame 4: after three frames of text-plus-code, the path is drawn across the full width. The peak is frame 5: the green field with `allowed: true`. Then it falls away. Frame 6 is the slack: a run of generic material after the peak. Frame 7 returns with the path. Frames 2 and 3 are close to interchangeable in shape (heading left, code or table right/below), but their content differs and they step forward, so they read as a sequence rather than a repetition.

## 7. The ending
First and last side by side: frame 1 puts two unconnected lit nodes on a grid. Frame 7 shows the same grid with anne connected to roadmap through team:product, plus bob's red dead end. The last frame answers the first at the same scale and in the same position. The call to action, "Ask it on your own machine", is set at the size of a section heading, not as a note above the footer. This is the best-made ending I have seen in this set.

## 8. Pictures
The product itself is shown as what it does: a real model, real tuples, a real check call over HTTP, and real true/false responses. There is no screenshot of a UI, but for an authorization engine the request and response are the honest picture. All made pictures (hero grid, path drawing, ending grid) are by one hand and in one dot-grid language, and each shows something particular: a specific path through specific relations. They are not stickers. No text sits on a busy picture. The grid labels sit on the dots, but they stay readable. There are no generated-image faults. One weakness: the grey stub segments in frame 4 are decoration that imply edges which don't exist.

## 9. The mark of a person
The `{"allowed": false}` in red for user:bob, next to the true answer, with bob's short red dead end drawn again in the final grid. Someone who knows authorization knows the denial is the half that matters. Also `team:product#member` as the user in a tuple: a userset, which only someone who knows Zanzibar would put on a home page.

## 10. Faults
- Frame 4, under the drawing: the caption "A drawing of how the check resolves through the example model above. Not a screenshot." "Not a screenshot" is the maker talking to themselves.
- Frame 6: "Adopted by teams at, as listed on openfga.dev" is broken grammar, and the source note reads as the maker's hedging.
- Frame 6: "6,267 stars on 10 Dec 2026" is an odd datestamp to show a visitor.
- Frame 2: the code block's highlighted lines start at an indent different from the line above. That is acceptable, but the highlight bars have ragged right ends of different lengths.
- Frame 4: the drawing's step labels mix weights, and the left edge of "user:anne" under the first node overhangs the rail.
- Phone: the header is three rows (logo; Docs/API/Project/Blog; GitHub/Twitter/CNCF Slack), not one. Every main link can be reached because they are all shown. The first screen does show what the page is about: the question and the sentence below it. The grid is pushed below the buttons and is cut off at the bottom of the first screen.
- The old page's "Ask AI" entry is gone from the header. That is acceptable if deliberate.

## 11. Seen before
The dark ground, a single acid-green accent, a grotesque sans paired with a mono, and a big mono word on a full-bleed accent band are this year's developer-tool template: Vercel- and Linear-adjacent, and many infra launch pages. What is not template is the move of letting one concrete Check call run the page from question to answer, drawn on the brand's own dot grid. The shape is familiar. The idea carried inside it is not.

## 12. Against the old page
The old page had:
- the product name large and "Fine-Grained Authorization" as a plain category line, which this page drops from the first screen (the name survives only in the nav logo);
- the brand's green-to-cyan gradient grid, a vivid, ownable picture, here muted to grey with two lit nodes;
- real adopter logos (now monospace `org:` text, which loses recognition);
- the Ask AI entry.

A regular visitor would know where they are: same dark ground, same green, same dot grid, same copy in many places. The new page looks far more like one person cared about it. The old page is a stack of a hero, a quick start, a logo strip, six equal feature cards with icons and a resource box. The new one is the one I would remember tomorrow, for `allowed: true` and the path.

## Three changes, in order of effect
1. **Rebuild frame 6 around the check.** Split the link list into two short groups: "Take part" (RFCs, roadmap, CONTRIBUTING, community) and "Read further" (Zanzibar Academy, Playground, podcast). Restore the real adopter logos from the old page, set small and monochrome in place of the `org:` text. Cut the background change so that the frame sits on the rail like every other step.
2. **Put the name and category back into the first screen.** Set "OpenFGA, fine-grained authorization" as a small line above the question, at eyebrow size. On the phone, move the grid with its two lit nodes above the buttons, or drop it there, and collapse the header to one row with a menu.
3. **Clean the drawing and the captions.** Remove the grey decorative stub segments from frame 4's grid so that only the real path has edges. Delete "Not a screenshot." and fix "Adopted by teams at, as listed on openfga.dev" to "Adopted by teams at". Set step 3 under the drawing as the conclusion, on its own line, not as the third of three equals.

## One thing to protect
The arc from frame 1 to frame 7: the unanswered question with two lit nodes, and the same grid at the end with anne's path drawn and bob's red dead end. Through the middle runs `allowed: true` / `{"allowed": false}`.

## One word
**composed**

## Scores
| | |
|---|---|
| Idea | 9 |
| Reach of the idea | 8 |
| Use of empty space | 7 |
| Grouping | 6 |
| Tempo | 8 |
| Ending | 9 |
| Pictures | 8 |
| Finish | 7 |
| Overall | 8 |

## Old versus new
This page is **much better** than the old one.
