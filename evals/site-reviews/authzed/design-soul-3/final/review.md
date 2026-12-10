# AuthZed home page: final review (design-soul-3)

Strip frames are numbered 1 to 12 as in `strip.png`. Frame 12 is only the footer's tail.

## 1. The idea
With frame 1 covered: the whole page is one permission check, asked, walked and answered. A question in SpiceDB's own notation ("can agent:support-bot invoke tool:search_docs ?") is followed down a rail of nodes until it resolves to HAS_PERMISSION, and the page closes on "yes". This is an idea and not just a style. The monospace and the rail carry it, but the story holds even without them.

## 2. Reach
The idea is visibly at work in these frames:
- **1:** the question as the headline.
- **2:** every row is a check ("can token write project ?").
- **3:** the check walked node by node: document:readme#editor → team:engineering#member → user:emilia → HAS_PERMISSION.
- **4:** a struck-through, deleted tuple that flips the answer to NO_PERMISSION.
- **5:** each use case written as a relation path.
- **6:** the check split into resource, permission and subject over the three-colour bar, and the huge HAS_PERMISSION.
- **7:** the code makes the same call.
- **8:** "check tool:search_docs#invoke@agent:support-bot" as step one of the managed-service steps.
- **11:** the answer "yes".

The idea is not at work here:
- **Frame 10:** "You're in great company", with four logo-quote rows and a logo bar. It could go on any site unchanged.
- **Frames 7 and 9 (lower part):** the AI agents / RAG / Multi-tenant list and the "Every check is logged / patches / pager" list. They are generic feature copy hung on the rail.

## 3. Figure
- **Squint, first screen:** one figure, the two-line monospace question. Nothing competes with it. The nav and the outline button are faint.
- **2:** the headline dominates. The two-column list under it is weak but subordinate.
- **3:** one figure, the vertical walk of node names. The schema column on the right is properly quieter.
- **4:** one figure, the strike-through tuple and NO_PERMISSION. The three-up below is subordinate.
- **5:** split. The use-case table (three columns of equal weight) and then the cream "Before support-bot runs a tool" headline. Two things, but the change of ground makes it read as a turn rather than a tie.
- **6:** one dominant figure, HAS_PERMISSION, the peak of the page.
- **7:** two of equal weight: the headline and list on the left, the code on the right.
- **8:** the headline "You own the product. We run the authorization."
- **9:** none dominant. A list, a quote, a button.
- **10:** the headline, then four equal rows (correctly equal: they are peers).
- **11:** one figure, the closing "can … yes".

## 4. Emptiness
- **First screen:** the empty space is one shape, a tall clear field to the right of the headline and below the nav. It is held by the rail on the left. This is good and deliberate.
- **Quiet frames:** frame 5's cream opening ("Before support-bot runs a tool, check that it may." with nothing beside it) is allowed to be quiet, and so is the space around HAS_PERMISSION in frame 6.
- **Gaps that fail:**
  - **Frame 2:** after "The checks, schemas and code on this page are examples…" there is roughly 300px of dark nothing before #stores.
  - **Frame 6:** after the ChatGPT case-study row there is roughly 300px of cream before #authorizes.

  Neither frames anything. Both read as a block that did not load, and on the dark ground especially, the rail runs through void.

## 5. Grouping
Distance and the rail do most of the work, and there are almost no boxes. That is the page's main improvement over the old one. The remaining problems:
- **Frame 7:** the AI agents / RAG / Multi-tenant list is fenced with hairline rules. Spacing alone would do it, and nothing else on the page is ruled like this.
- **Frame 5:** the use-case table puts "Replacing legacy authorization" as a loose sentence under the table. It is a peer that was left out of the rows.
- **Unequal rows presented as equals:**
  - **Frame 4:** "No stale permissions" carries a real mechanism (ZedTokens). "Authorization as code" is one line. They sit as equals.
  - **Frame 9:** the four managed-service steps have the pager line as the real payoff, and the others are filler.
- **Left edges:** the worst frame is 5/6, with the rail, the tag labels hanging left of the rail, the 125px text column, HAS_PERMISSION hanging out to touch the rail, and the case-study quote column. That makes about five edges. The rest of the page holds to two or three.
- **Rail labels:**
  - "#covers" (frame 4) sits about 80px below its node, detached, so it labels nothing.
  - "#guarantees" is so long it almost runs off the left margin.

## 6. Tempo
The strip moves:
- **Frames 1–4:** dark, technical and rising. Question, then cases, then the walk, then the failure case.
- **Turn:** frame 5, where the ground flips from dark to cream on "Before support-bot runs a tool, check that it may."
- **Peak:** frame 6, HAS_PERMISSION set huge across the column.
- **Falling action:** 7–10, with proof (code, managed service, customers).
- **Resolution:** 11, "yes".

There is a sag in the middle. Frames 7, 8 and 9 are interchangeable in kind: headline, short list, a node or a quote, and a button. Frame 7's RAG and multi-tenant rows repeat what frame 5's table already said.

## 7. The ending
Side by side, frame 1 asks "can agent:support-bot invoke tool:search_docs ?" and frame 11 answers "can agent:support-bot invoke tool:search_docs yes" at the same size, in the same face, with the same two buttons, and the answer word is in the brand magenta. It is a true answer at full weight, not a note above the footer. It is the best ending this page could have.

## 8. Pictures
- **The product:** never shown. There is no Playground, no AuthZed Cloud console, and no real UI anywhere. The "pictures" are typeset code, the brand-gradient bar in frame 6 and the gradient-filled node dots. These are all one hand and all particular to the subject, so there are no stickers.
- **The old page's pictures:** it had an architecture diagram (User → AI Agent → MCP Server / RAG Retriever → SpiceDB) and a product video. Both are gone, and nothing real replaces them.
- **Logos:** real and well set, but small.
- **Faults:** no text sits on a busy picture, and there are no generated-image faults.

## 9. The mark of a person
Frame 4 is the one: the relationship "team:engineering#member@user:emilia" struck through and marked "deleted", followed by the same check now returning NO_PERMISSION, and then "ZedTokens guarantee consistent permission reads, so a user who just lost access cannot slip through on a cached result." Only someone who knows Zanzibar's new-enemy problem would put the revocation case on a home page. The verb tags on the rail (#asks, #stores, #guarantees, #covers, #authorizes, #runs, #trusts) are a second, smaller one.

## 10. Faults
- **Phone header:** not one row. Logo and Menu sit on one row, then a full-width BOOK A DEMO on a second row. The announcement bar above it wraps to three lines. Then the hero repeats BOOK A DEMO, so the first phone screen shows the button twice and the question only starts about 750px down.
- **Phone rail:** it starts below the hero node with a visible gap, and the node sits outside the text margin.
- **Phone links and topic:** the main links are reachable through Menu. The first screen does show what the page is about, but only just.
- **Desktop collisions:**
  - "#covers" is detached from its node (frame 4).
  - HAS_PERMISSION's H nearly kisses the rail (frame 6). If that is meant, it should cross the rail decisively, not stop about 4px short.
- **Text that reads as the maker's note:**
  - "The checks, schemas and code on this page are examples, written in SpiceDB's own notation." (frame 2)
  - "7,270 stars, Dec 2026" in the top bar, a datestamp nobody writes for visitors.
  - The footer line "Unofficial design concept. Not affiliated with AuthZed."
- **Weak links:** the "Run SpiceDB locally" link is underlined mono at small size, which is weak next to the outlined button.

## 11. Seen before
Yes, in parts:
- **Hero:** a monospace hero on near-black with Inter body text is the 2024–26 developer-tool default (Warp, Resend, Railway, half of YC).
- **Rail:** the left rail with ringed nodes and hashtag section labels is close to changelog and docs-timeline layouts.
- **Ground flip:** the dark-to-cream flip mid-page is a current move.

What is not template is the content of the big move. The headline is a literal query, and the page's peak is that query's literal return value. The shape is this year's. The idea inside it is its own.

## 12. Against the old page
- **What the old page lost:**
  - the architecture diagram and the product video, the only pictures of the system;
  - the brand's warm orange-to-violet gradient as a presence (now reduced to a bar and dots);
  - the Turo and Redpanda case-study cards, which are now one quote each;
  - "Learn how" links on every use case.
- **Would a regular visitor know where they are?** Yes. The same logo, nav, announcement bar, BOOK A DEMO style, "AuthZ infrastructure for the AI era" line, section headlines and customer quotes are all still here.
- **Which looks cared for, and which would you remember?** The old page is a competent stack of bordered cards, a gradient hero and a cookie banner over the logos. It could be any AI-infra startup. The new one looks like one person cared about it and had a thesis. It is the one you would remember tomorrow: "the page that was a permission check".

## Three changes, in order of effect
1. **Show the real product:** replace frame 3's typeset walk with a screenshot of the actual SpiceDB Playground running the same emilia schema and check, with the path nodes kept as annotations. Put a real AuthZed Cloud console screenshot beside the frame 8 steps.
2. **Fold frame 7's list into frame 5:** merge the AI agents / RAG / Multi-tenant list into frame 5's use-case table under "query", so frame 7 becomes the headline plus the code alone. Close the dead gaps after the frame 2 note (and delete that note) and after the frame 6 case study by pulling the ChatGPT row up directly under HAS_PERMISSION as its proof.
3. **Make the phone header one row:** logo, a small BOOK A DEMO and Menu on a single row. Cut the announcement bar to one truncated line, and drop the duplicate hero BOOK A DEMO so the question lands in the first 400px.

## One thing to protect
The question-to-answer arc: the hero query, the HAS_PERMISSION peak on the cream turn, and the closing "yes" at the same size as the question.

## One word
**composed**

## Scores
| Criterion | Score |
|---|---|
| Idea | 8 |
| Reach | 7 |
| Empty space | 6 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 9 |
| Pictures | 3 |
| Finish | 6 |
| Overall | 7 |

**Old versus new:** the new page is **much better**.
