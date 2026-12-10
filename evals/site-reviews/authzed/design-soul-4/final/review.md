# AuthZed home page: final review (design-soul-4)

Strip frames, in order: 1 hero · 2 logos and "Every app ends up writing its own permission checks" · 3 "SpiceDB writes down who relates to what", the tuple, the Playground · 4 SpiceDB hub diagram · 5 "One schema. Every kind of access." · 6 use cases end, revoke band begins · 7 "Take someone's access away" and "You own the product" · 8 managed list, "Teams who stopped building it themselves", OpenAI quote · 9 three quotes, then "Your engineers have better things to build" · 10 closing graph and "Four ways to run it" · 11 end of the table and footer.

## 1. The idea
Ignoring frame 1, the page's idea is that permissions are a graph of `type:id` nodes joined by named edges, and every claim the page makes is shown as a path through that graph. That is an idea, not just a style.

## 2. Reach
The idea is visibly at work in frames 1, 2 (the scattered dashed pills and stray if-statements: the graph before it exists), 3 (`document:readme#editor@user:emilia` broken into resource / relation / subject), 4 (SpiceDB as the hub), 5–6 (every use case drawn as one labelled edge), 7 (the same hero graph with one edge cut) and 9–10 (the hero graph grown into a full one, with the agent, aiko, `user:*` and the folder).
Frames you could lift onto any other site unchanged: 8 (a two-column list of six managed-service benefits, then a testimonial wall) and most of 10–11 (the pricing table and the footer). The logo grid in frame 2 is also generic, but it is a grid of logos and that is all it needs to be.

## 3. Figure
In the squint, the first screen has two figures of near-equal weight: the two-line headline on the left and the three-node diagonal on the right. The headline wins slightly, and the graph is thin enough not to fight it. That is acceptable, and the two read as a question and its answer.
Later frames:
- 2: one thing (the headline), with the fragments as its texture.
- 3: two things. The huge mono tuple is the figure, but the white Playground screenshot below it is the brightest object on the whole page and pulls the eye away from it.
- 4: one thing (the hub diagram).
- 5: none dominant. Seven equal edge-plus-caption units.
- 6–7: one thing (the revoke headline with its graph). Then "You own the product" is a smaller, separate figure.
- 8: one thing (the OpenAI quote).
- 9: one thing (the closing headline and graph).
- 10–11: none. A table, then the footer.

## 4. Emptiness
On the first screen the empty space is one L-shaped field: under the buttons, across the lower left, and up between the text column and the graph. It reads as one shape. The small "Example: emilia is on the eng team…" caption at the bottom right floats loose in it and slightly breaks it.
Frame 2 is allowed to be quiet: the fragments sit in a lot of air, and that suits a picture of disconnected code.
Two gaps of about 200px frame nothing: one between the frame-2 fragments and "SpiceDB writes down…", and one between the hub paragraph and "One schema." Neither quite reads as a section that failed to load, but the first comes close because the fragments end raggedly at the right edge.

## 5. Grouping
- Mostly done by distance, which is good. There are no card boxes, unlike the old page.
- The tinted band behind the revoke section (frames 6–7) is a band doing real work, because it marks the turn.
- In the pricing table (frame 10), the Turo quote is wedged between the Cloud and Dedicated rows. The table's rule and rows are being asked to also hold a testimonial, so the rows stop reading as a table.
- Rows of equal items that are not really equals:
  - The managed list in frame 8 (six equal cells). "Security patches" is one short sentence, while "The pager" is the strongest promise on the list.
  - The three testimonials in frames 8–9. Reddit, Matillion and Redpanda are made equal, which is fine, but the Redpanda column ends its attribution on a different baseline from the others.
- The worst frame for left edges is 3: 120 (headline), 760 (paragraph), 611 and 826 (the tuple's relation and subject labels), and 1100 (the Playground caption). That is five.

## 6. Tempo
The strip moves:
- Frames 1–4 build the model: a question, then the problem, then the data model, then the architecture.
- Frame 5 widens it.
- The turn is frames 6–7, where the band changes tone and the page shows the graph changing ("Take someone's access away, and the very next check knows").
- The peak is frame 9: the hero graph returns grown, with the largest type on the page after the hero.

The interchangeable run is frames 5–6: the seven use-case units could be shuffled without loss. The managed list in frame 8 is also flat. After the peak, frame 10 drops back to a table, so the page peaks and then files paperwork.

## 7. The ending
Set frame 1 beside frame 9: the closing graph answers the hero at the same weight. The same pills, the same `user:emilia → team:eng → resource:readme` spine, now with agents and wildcards attached, and "Every app, agent and tool asks one graph." That is a real answer.
But the last frame is not frame 9. Frames 10–11 put a pricing table and a footer after it. So the answer is one step from the end, and the very last thing above the footer is "Prices as of 10 December 2026. Compare plans", a small note.

## 8. Pictures
- The product itself is shown once: the Playground screenshot in frame 3, with real tabs (Schema, Relationships, Assertions, Expected Relations) and a real schema. It is the only light-mode object on a dark page, and it sits there like a pasted receipt.
- Every made picture is by one hand: rounded mono pills, labelled edges in the orange-to-violet gradient, and small mono edge labels. The hub diagram in frame 4 is a little thinner and lighter, but recognisably the same hand.
- Each picture shows something particular (`agent:support-bot —invoke→ tool:search_docs`, `legacy_acl —replaced_by→ schema`). None is a sticker.
- No text sits on a busy picture. There are no generated-image faults.
- One picture contradicts its own text. In frame 7 the edge from emilia to the team is labelled "cut member", but the line is still drawn unbroken in full colour. The result under it still says `view → HAS_PERMISSION`, and so does the CheckPermission line below. The section's whole claim is that the next check says no, and the picture says yes.

## 9. The mark of a person
- The ZedToken paragraph in frame 7: "The delete returns a ZedToken. Pass it with the next check and SpiceDB answers from at least that moment". Only someone who knows SpiceDB's consistency model writes that.
- The `// TODO: agents?` among the frame-2 fragments.
- `user:*` used for link sharing.
- The tuple anatomy in frame 3, with resource, relation and subject named.

## 10. Faults
- The frame-7 graph says HAS_PERMISSION after the cut, and the cut edge is not visibly cut. This is the most serious fault on the page.
- The Turo quote breaks the pricing table's row rhythm.
- The Playground screenshot is light-themed and full-bright against the dark page.
- The hero caption ("Example: emilia…") is detached from the graph it explains, about 80px below the result line.
- Phone: the header is one row (logo, Book a demo, menu), and every main link is reachable through the menu. The first screen shows the headline, the subtitle and both actions, so it says what the page is about. The graph starts below.
- Text that reads as the maker's note to themselves and not to a visitor:
  - "This is its schema tab." (frame 3)
  - "Example names, real shapes." (frame 5), which is borderline but reads as a hedge.
  - The footer line "Unofficial design concept. Not affiliated with AuthZed."

## 11. Seen before
The shape is this year's developer-tool page: near-black background, a neutral grotesk with mono labels, a two-column hero with a diagram on the right, a logo wall, and a dark footer with a gradient rule. Linear, Vercel, Supabase and their many followers all use it.
What lifts it is that the diagram is the subject's own notation (Zanzibar tuples), not a decorative network. The typeface and the layout are familiar. The big move, the same small graph carried from question to answer, is not.

## 12. Against the old page
What the old page lost:
- Its warmth. The orange-to-violet gradient headline and the gradient "Join us" frame gave it a brand colour moment. The new page keeps the gradient only in thin lines.
- The case-study cards, which gave each customer a titled story ("How ChatGPT enforces permissions across 37 billion documents", "Turo's 10x growth"). Those titles survive here only as small links.
- The three-pillar framing (Collaborate / Govern / Query) of the use cases.

A regular visitor would know where they are: same logo, same top ticker, same nav and the same palette family.
The new page looks more like one person cared about it. The old one is a stack of bordered cards, a video thumbnail and a cookie banner over the first screen. The new one is what I would remember tomorrow: "Who can see this? Ask the graph." with emilia's three nodes.

## Three changes, in order of effect
1. **Make the revoke frame (7) actually revoke.**
   - Draw the `user:emilia → team:eng` edge broken: dashed, grey and with a gap at the "cut member" pill.
   - Change both result lines to `view → NO_PERMISSION`, so frames 1 and 7 read as before and after of the same graph.
2. **End the page on the answer.**
   - Move "Four ways to run it" (frames 10–11) above the closing "Your engineers have better things to build" section, so the grown graph and Book a demo sit directly above the footer.
   - Take the Turo quote out of the table rows and set it under the table as a single pull-quote next to the AuthZed Cloud row label.
3. **Bring the Playground screenshot (frame 3) into the page's register.**
   - Use a dark-theme capture of the same Playground if one exists. Otherwise crop to the schema editor alone, dim it and set it smaller.
   - Place it directly under the tuple, so the tuple and the schema that produces it read as one figure.
   - Rewrite "This is its schema tab." as a line for the visitor.

## One thing to protect
The single graph grammar: `type:id` pills joined by labelled gradient edges. It runs from the hero's three nodes through the tuple, the use-case edges and the revoke graph to the grown closing graph. Revision must not swap any of these for icons or cards.

## One word
**composed**

## Scores
| | |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 7 |
| Use of empty space | 6 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 6 |
| Pictures | 7 |
| Finish | 5 |
| Overall | 7 |

**Old vs new:** the new page is **better** than the old one, clearly so. It falls short of much better because of the contradiction in frame 7 and the paperwork after the peak.
