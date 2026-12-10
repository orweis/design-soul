# Fresh eyes, round 1: AuthZed home page

Frame numbers refer to `strip.png` (12 frames). Old page frames refer to `before/strip.png` (10 frames).

## 1. The idea
With frame 1 covered, the idea is that a permission is a path through a graph: emilia belongs to team:eng, team:eng can read the readme, so emilia can view it. The page draws that path and then reuses the same three ids all the way down. It is an idea, not just a style.

## 2. Reach
The idea is visibly at work in frames 1, 2 (the scattered if-statements and dashed pills, shown as the mess the graph replaces), 3 (the tuple `document:readme#editor@user:emilia` split into resource / relation / subject), 4 (the SpiceDB hub), 5 and 6 (each use case drawn as one edge between two pills), 7 (the revocation demo), 8 (the authzed fan) and 11 (the closing graph, grown).
Content that could be lifted onto any other site unchanged:
- the logo wall in frame 2;
- the three-column feature row in frame 4 ("Define permissions once / Never the bottleneck / Open source");
- the testimonials in frames 9 and 10;
- the "Four ways to run it" table in frames 11 and 12;
- the footer.

## 3. Figure
In the squint, the figure is the two-line headline at left. The graph at right is clearly second, which is the right order. Later frames:
- 2: one dominant thing, the scatter.
- 3: one, the big monospace tuple.
- 4: one, the hub. The triplet below it is a weak tail.
- 5 and 6: several of equal weight (eight use-case cards).
- 7: one, the horizontal emilia → team → readme line.
- 8: one, the fan.
- 9: two of equal weight, the Turo quote and the OpenAI quote.
- 10: none. The left half is empty and the right is a stack of quotes.
- 11: one, the closing headline and graph.
- 12: none (footer).

## 4. Emptiness
On the first screen, empty space sits in two places: below the CTAs at lower left (about y 600 to 900) and around the graph at top right. Together they form a loose diagonal, not one shape, but it is calm. Frame 3's upper half, around "SpiceDB writes down who relates to what", is allowed to be quiet, and it works.

Two gaps frame nothing:
- In frames 6 and 7, "Take someone's access away, and the very next check knows." stands alone in the left half, with the whole right half empty and about 200px of nothing before "Try it". It reads as a headline whose picture failed to load.
- At the top of frame 10, the left column is empty for about 250px because the OpenAI quote ended and the right column (Matillion, Redpanda) kept going. It reads as a hole.

## 5. Grouping
Boxes are mostly gone, and distance does the work, which is good. The pricing table rule and the footer's fading gradient rule are the only rules left, and both are justified.

Unequal rows:
- The use cases in frames 5 and 6 are two orders of the same unit. On the left, the pill comes above the heading. On the right, the pill comes between the heading and the text. They read as two designers.
- The footer's "Use cases" and "Learn" columns wrap long items ("Team-Based Access / Control", "Building an / Authorization / Platform") at the same line spacing as the gap between items. One link reads as two or three.

The worst frame for left edges is frame 4, with about six: the right-aligned service labels (around x 189 to 260), x 120 for the triplet, about x 510 for the API names, x 533 and x 947 for the triplet columns, and x 1192 for the identity providers. Frame 8 has four (120, 444, 668, 866).

## 6. Tempo
The strip moves:
- The turn is frames 2 to 3: the scatter of hand-rolled checks, then "SpiceDB writes down who relates to what".
- The peak is frame 7, the revocation demo on its lighter band.
- The return is frame 11.

Two runs sag:
- Frames 5 and 6 are a long list of eight near-equal cards.
- Frames 9 and 10 are four testimonials in a row.

Frames 4 and 8 also use the same device twice: a hub node with straight lines fanning out to labels. They read as interchangeable.

## 7. The ending
Frame 1 against frame 11: the closing repeats the hero layout, with the headline left and the graph right. The graph has grown: user:aiko, agent:support-bot, user:* and folder:handbook now join emilia, team:eng and readme. The ending answers the opening at the same weight, and that is the best structural decision on the page. After it come the pricing table and the footer, so the true last frame (12) is housekeeping. That is acceptable for a home page.

## 8. Pictures
The thing itself is shown: the Playground schema editor in frames 3 and 4 is a real screenshot of the product. It is also the only bright white rectangle on the page, so it glares in the dark sequence. That is acceptable because it is real, but it is the loudest object and not the most important one.

Every drawn picture is by one hand: rounded mono pills, hairline edges and an orange-to-violet gradient. None of them is a sticker, since each one draws a particular relation with real ids. No text sits on a busy picture, and there are no generated-image faults.

## 9. The mark of a person
Frame 7: "The delete returns a ZedToken. Pass it with the next check and SpiceDB answers from at least that moment". Only someone who knows Zanzibar-style consistency would put that line next to a revocation demo.

Frame 2 also has `// TODO: agents?` in the scatter, which is a developer's in-joke. Frame 3 splits the tuple into resource / relation / subject.

## 10. Faults
- "How ChatGPT enforces permissions across 37 billion documents" appears twice: at the end of the use cases (frame 6) and under the OpenAI quote (frame 9).
- The footer wraps described in question 5 make link boundaries unreadable.
- In the pricing table (frames 11 and 12), "$2/hr" wraps alone onto its own line under "Deploy a permissions system for".
- In frame 7, the "Remove emilia from team:eng" button sits at the far right, about 540px from the "Try it." instruction it belongs to, on a different row from the graph it acts on.
- Some lines read as the maker's notes and not as copy for a visitor:
  - "(10 Dec 2026)" after the star count in the top bar;
  - "Pricing as listed on 10 December 2026.";
  - "The ids are examples." (frame 5);
  - "An example, played in your browser." (frame 7).
- In the hero, the vertical line under resource:readme runs down past the HAS_PERMISSION label and stops in nothing.
- Phone: the header is one row (logo, "Book a demo", menu). Every main link is reachable through the menu. The first screen shows the headline, the subhead and both CTAs, so it is clear what the page is about. The graph starts just below the fold, which is fine.

## 11. Seen before
The shape is familiar: a near-black page in an Inter-style grotesk, mono labels and a two-line "Question? Answer." headline beside a node diagram. It is the 2024 to 2026 developer-infrastructure template (Linear, Vercel, Railway and their many followers), and the orange-pink-violet gradient on thin lines is common there too. What lifts it above the template is that the diagram is the actual data model, with real-looking ids, and that it returns at the end.

## 12. Against the old page
The old page had things this one lost:
- the gradient "for the AI Era" headline, which was the brand's colour at full size. Now the gradient lives only in hairlines.
- the "FULLY MANAGED" video panel.
- the centred "Every authorization use case. One system." moment, with a three-way split into Collaborate / Govern / Query, which gave the use cases a structure.
- the gradient-framed "We're on a mission to fix access control. Join Us." closing slab, which was garish but memorable. Here it is reduced to a small line under the closing CTA.

A regular visitor would know where they are: the same top bar, logo, nav, dark palette and accent colours.

The old page is a stack of bordered cards, letterspaced mono eyebrows and gradient-bordered case-study boxes, with a cookie banner and a chat bubble over its first screen. The new one looks like one person cared about it, and it is the one I would remember tomorrow, because of emilia and the readme.

## Verdict

**Three changes, in order of effect**
1. **Make frames 6 and 7 one figure.** Put the revocation graph in the empty right half, beside "Take someone's access away, and the very next check knows." Put the remove control on the member edge itself, between user:emilia and team:eng, so that clicking it cuts that line. Set the CheckPermission line and its answer directly under resource:readme. Delete the separate "Try it" row and the far-right button. This closes the dead gap and turns the page's peak into one object.
2. **Fold frame 4's three-column feature row into the hub drawing.** Add a third leg below the SpiceDB node, labelled with the datastores it already names (Spanner, CockroachDB, PostgreSQL, MySQL) and "Apache-2.0 · Run locally". Set "sub-25ms at millions of queries per second" beside the CheckPermission / LookupResources / WriteRelationships line. Then delete the triplet. Then redraw frame 8's authzed fan so it does not repeat the same hub-and-spokes shape: for example, as the emilia path with AuthZed's duties hung along it, or as a plain two-column list without lines.
3. **Rebuild frames 9 and 10 so the four quotes have one exception and no hole.** Set the OpenAI quote full width as the exception. Put Reddit, Matillion and Redpanda below it in a single row of three at equal size. Move the Turo pager quote out of frame 9 and into the "Four ways to run it" area beside AuthZed Cloud, where it is evidence for the managed option. Remove the duplicate ChatGPT link at the end of frame 6.

**One thing to protect:** the single path user:emilia → team:eng → resource:readme. It appears in the hero, in the tuple of frame 3, in the revocation demo of frame 7 and grown in the closing graph of frame 11, always in the same pills and gradient. Every revision must keep those ids and that drawing consistent.

**One word:** composed

## Scores
| | |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 7 |
| Use of empty space | 6 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 7 |
| Pictures | 7 |
| Finish | 6 |
| Overall | 7 |

**Old vs new:** the new page is much better than the old one.
