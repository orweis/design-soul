# AuthZed home page: review

The strip has 13 frames for the new page and 10 for the live page (`before/`).

## 1. The idea
Bob loses access to the finance folder, and the page asks whether every service, agent included, knows it. The figure is one relationship, `folder:finance#viewer@user:bob`, struck through in the brand gradient, above six services that each answer "?". By the end each of them answers "no". This is an idea, not a style: a story about one revocation, told in SpiceDB's own notation.

## 2. Reach
- **Where the idea is at work:** frames 1, 2 (six services with six code snippets: yes, yes, yes, maybe, yes, no), 3 (the struck-through tuple inside the SpiceDB bar), 4 and 5 (Alice, Charlie, Bob's assistant; then a red band of "yes" against a teal band of "no"), 6 (the lower half, "And Bob's assistant? It asks before it acts"), 8 (written, checked and logged drawn as the same tuple on a timeline), 9 (each use case paired with its own tuple) and 11 (the tuple again, with every "?" now "no").
- **Where the content could sit on any site:** the "37 billion" stat and quote at the top of frame 6, the agent code block in frame 7, the Turo quote in frame 8, all of frame 10 (open-source block and three testimonials) and frame 12 (mission, newsletter, badges, footer).

## 3. Figure
- **Squint:** the headline and the tuple line hold equal weight, and the tuple wins on detail. The "?" row and the logos read as two even grey dashes. One figure, close to two.
- **Later frames:**
  - Frame 2: one thing, the six-column grid.
  - Frame 3: one thing, the SpiceDB bar, though the code box competes with it.
  - Frame 4: one thing, the headline.
  - Frame 5: one thing, the red "yes" band. This is the strongest frame.
  - Frame 6: two of equal weight, "37 billion" and "Bob's assistant".
  - Frame 7: two, the code block and "You own the product".
  - Frame 8: several (timeline, Turo, the next headline).
  - Frame 9: one, the list.
  - Frame 10: several of equal weight, four quotes and a headline.
  - Frame 11: one, the tuple.
  - Frame 12: none.

## 4. Emptiness
- **First screen:** the empty space is one clean shape, the right third beside the two-line headline, running down to the tuple. Under each "?" there is a band of near-black that reads as suspense on desktop. On a quick glance it could also pass for data still loading.
- **Quiet frames:** frame 4's opening and frame 11's headline are allowed to breathe.
- **Dead gaps:** none of the large gaps reads as a failed section. The nearest is the empty space under the link row at the bottom of frame 11, before the rule.

## 5. Grouping
- **Boxes doing distance's job:** the rounded outline around the SpiceDB bar in frames 3 and 6 earns its place, because it is the "one copy" the services share. The outlined code panels in frames 3 and 7 are generic boxes that distance could replace.
- **Bands that work:** the red and teal bands in frame 5 do real work and are the best grouping on the page.
- **Rows of equals:** the six services are, rightly, not drawn as equals. "AI agents" and "MCP servers" carry coloured top rules in frames 1, 6 and 11. In frame 6 the chain gives "User" no call beneath it, which is also right. In frame 10, four testimonials of equal weight are not equals (one is OpenAI's second quote). They read as a pile.
- **Left edges:** the worst frame is frame 9, with four left edges (category label, title, tuple, "Learn how"). That is disciplined. Frame 3 has three left edges plus an indented spicedb logo.

## 6. Tempo
The strip moves.
- **The turn:** frame 4, "Alice removes Bob. Then the new file arrives."
- **The peak:** frame 5, five red "yes" against six teal "no".
- **The slack:** frames 6 to 8 then slide back into a conventional run: stat with quote, feature with code, "we run it" with quote. Frames 7, 8 and 10 are interchangeable "proof" frames, and the "sub-25ms" sentence appears twice (frames 5 and 8).
- **The recovery:** frame 9's list recovers, because every row carries its own tuple.

## 7. The ending
Frame 11 answers frame 1 at full weight. It shows the same tuple at the same size, with the six "?" turned to teal "no", a seventh column "Your next relationship" holding Book a Demo, and a gradient second line ("Everywhere, at once.") that echoes "for the AI era". This is a real ending. Frame 12 then adds a second, smaller close ("We're on a mission… Join us.") that dilutes it.

## 8. Pictures
The thing itself, a permissions database, is shown the honest way: as tuples, CLI calls, schema and the yes/no answers it returns. There are no made images, so there are no generated-image faults and no second hand. Apart from customer logos there are no pictures at all. The live page's diagram of the agent flowing into SpiceDB, and its "Fully managed" video, are gone. The agent chain in frame 6 is now a text row, and it is thinner for it. No text sits on a busy picture.

## 9. The mark of a person
The row in frame 2 shows how each service actually answers today:
- `if (user.isAdmin || doc.ownerId === user.id)` gives "session cache".
- An `API_KEY= full read access` "never expires".
- The agent's guard is "a line in the prompt", and it answers "maybe".

Only someone who has debugged authorization would write that "maybe". The "new enemy problem" from the Zanzibar paper in frame 4, and `--consistency-at-least <ZedToken>` in frame 4's third step, are the same kind of detail.

## 10. Faults
- **Note to self:** the footer line "Unofficial design concept. Not affiliated with AuthZed." is the maker talking, not the company. It must not ship.
- **Duplicates:** two OpenAI quotes carry the identical credit "Member of Technical Staff, OpenAI" (frames 2 and 6). The sub-25ms claim is repeated (frames 5 and 8).
- **Frame 8 timeline:** the step labelled "written" shows a struck-through tuple captioned "Deleted once". The label and the picture contradict each other.
- **Frame 3:** the six service labels sit over the SpiceDB bar with no line or arrow joining them, so "every service asks it" is told, not drawn.
- **Fold:** the logo row sits tight to the bottom edge.
- **Phone:** the header is one row (logo, Book a Demo, Menu), and every main link is reachable through Menu. The first screen shows the headline, the Bob sentence, the tuple and the "?" grid, so it says what the page is about. The tuple just fits the width. Logos are cut at the bottom edge, which is acceptable.

## 11. Seen before
The shell has been seen many times: near-black dev-tool page, grotesk display type with a gradient second line, mono uppercase labels, pill buttons with a gradient outline. That is the Vercel/Linear/Supabase genre, and the live page already wore it. The big move is not a template: a struck-through relationship tuple and a six-service yes/no table carried from first screen to last.

## 12. Against the old page
- **What was lost:**
  - the agent-flow diagram, and the services → SpiceDB ← IdPs diagram with arrows
  - the "Fully managed" video
  - the three-column AI-use-case cards (now folded into prose)
  - the case-study cards with "OpenAI × AuthZed" lockups
- **Would a regular visitor know where they are?** Yes, immediately. The header, headline, gradient, buttons and colours are kept.
- **Which one looks cared for, and which would I remember?** The new page, by a distance. The live page is a stack of feature grids and bordered quote boxes, opened by a cookie banner and a chat bubble. The new one makes the problem visible ("yes / yes / yes / maybe / yes / no") and resolves it. I would remember the red "yes" band tomorrow. I would not remember anything from the old page.

## Three changes, in order of effect
1. **Keep Bob's story running through frames 6 to 8 instead of handing them to stock sections.**
   - Draw the agent chain in frame 6 as the same six-column answer row: User → AI agent → MCP server → RAG retriever → App backend, each step answering "no" at Alice's ZedToken in the teal of frame 5.
   - Move "37 billion" up beside the frame 5 peak as its scale proof.
   - Delete the second sub-25ms sentence.
2. **Draw the wiring in frame 3.** Run a thin line from each of the six service labels down into the SpiceDB bar, and put the four identity providers as inputs on the far side, as the old page's diagram did. "Every service asks it the same question" is then something seen.
3. **End on frame 11.**
   - Remove the "Unofficial design concept" footer line.
   - Fold the mission line and the badges into the footer, so no second CTA block follows the tuple.
   - Fix the frame 8 timeline so "written" shows the relationship as written and the deletion comes later.
   - Keep one OpenAI quote and give the frame 10 testimonials a hierarchy: one large, two small.

## One thing to protect
The struck-through `folder:finance#viewer@user:bob` above the six-service row, which goes from "?" (frame 1) through "yes/maybe/no" (frame 2) and red "yes" against teal "no" (frame 5) to all "no" (frame 11).

## One word
**composed**

## Scores
| | Score |
|---|---|
| Idea | 9 |
| Reach of the idea | 7 |
| Empty space | 7 |
| Grouping | 7 |
| Tempo | 7 |
| Ending | 8 |
| Pictures | 5 |
| Finish | 7 |
| **Overall** | **8** |

**Against the live page:** the new page is **much better**.
