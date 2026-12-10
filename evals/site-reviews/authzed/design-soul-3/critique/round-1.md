# AuthZed home page: review, round 1

## The questions

**1. The idea.** If you cover frame 1, the idea still comes through: the whole page is one permission check, `can agent:support-bot invoke tool:search_docs ?`. A vertical spine with circle nodes follows the walk from the question to the answer. The answer (HAS_PERMISSION, frame 7) comes back as "yes" in frame 11. This is a real idea, not just a style: the visual language is the product's own syntax.

**2. Reach.** The idea is visibly at work in frames 1, 3 (the path walk from document:readme#editor through team:engineering#member to user:emilia, with the gradient node where the subject is reached), 4 (the struck-through relationship that gives NO_PERMISSION), 5 (the relation paths in the middle column), 7 (resource, permission and subject laid out as a colour bar over a huge HAS_PERMISSION), 8 (the code checks the same agent and tool) and 11. Frames 9 and 10 could be lifted onto any SaaS site unchanged: "You own the product. We run the authorization", a 2x2 feature grid, "You're in great company" with three quotes. The spine runs through them, but it does nothing there. The "#runs" and "#trusts" labels are the only trace of the idea. Frame 2's top half (the Web app / API / Search list) is half in: the questions are in the motif, but the right-hand column is generic copy.

**3. Figure.** In the squint, the figure is clearly the two-line monospace question. Nothing competes with it except a faint headline peeking in at the bottom edge. Later frames:
- 2: two things of equal weight (the list, and the SpiceDB headline arriving).
- 3: one figure (the three-node path), with the schema on the right as a good second.
- 4: two things of equal weight (the NO_PERMISSION line, and the "Every authorization use case" headline).
- 5: none (an even table).
- 6: none. It is a lone sentence in a black void, then a blank cream band.
- 7: one figure, HAS_PERMISSION, and the strongest on the page.
- 8: two things of equal weight (the headline, and the code).
- 9: one (the large headline).
- 10: several, at equal weight.
- 11: one (the returned question).

**4. Emptiness.** On the first screen the empty space is one shape: a tall band to the right of the headline and beneath the buttons, open to the right edge. It is good. Frame 6 is the quiet frame, but the quiet is not made on purpose. About 400px of dead black sits above "Before support-bot runs a tool, check that it may", and about 380px more sits below it. Then the cream starts with almost nothing on it. The result looks like a gap, not a pause, because the sentence is set at ordinary section-heading size and nothing in the space is aimed. Frame 7's empty space under the case study (about 250px) and frame 5's empty space under the table also read as leftover.

**5. Grouping.** Rules are doing work that distance could do in frame 5: every table row has a hairline, and every group label has another hairline under it. In frame 8, the three AI items sit between rules that only echo the old page's boxes. The band change in frame 2/3 (a slightly lighter panel behind the SpiceDB section) is a box too faint to read as one, and too visible to ignore. Rows of equals that are not equals:
- In frame 5, "Replacing legacy authorization" (a CheckPermission call) is not the same kind of thing as "Sharing & link access" (a relation path).
- In frame 9, "Audit logging" is a feature and "Stop carrying the pager" is a benefit, but they sit as four equal cells.
- In frame 10, the three small quotes and the one large quote have no reason for their sizes.

The worst frame for left edges is 8, with five: the spine at 120, the labels at about 40, the body at 180, the code rule at 770, and the code text at 795. Frame 2 has the label gutter, the 120 spine stubs, 180, 340 and 856.

**6. Tempo.** Yes, the strip moves. The turn is the switch from dark to cream between frames 6 and 7. The peak is frame 7, where HAS_PERMISSION bleeds past the spine. Frames 4 and 5 are interchangeable in feel: monospace, a three-column list, and grey body text, twice in a row. Frames 9 and 10 are interchangeable with each other: a headline, a grid of text, a quote. After the peak at 7, the page drops straight back into an ordinary marketing tempo for three frames. Nothing builds toward the ending.

**7. The ending.** Yes. Frame 11 repeats frame 1's question in the same size and setting, on the inverted ground, and answers it with "yes". This is the best structural move on the page. Two things weaken it:
- The answer "yes" is set smaller than the question. Its baseline also drops about 20px below "docs", so it looks dropped in, not typed.
- HAS_PERMISSION in frame 7 already delivered the answer louder. By frame 11 the "yes" is a second, quieter telling of something you already know.

**8. Pictures.** There are no pictures. The page is all type, code and one colour bar. That is consistent and made by one hand, but it is also a loss (see 11). The old page had an architecture diagram that showed a user and an AI agent, then an MCP server and a RAG retriever, both going through SpiceDB. Nothing on the new page shows where SpiceDB sits in a system. No text sits on a busy picture, and there are no generated-image faults.

**9. The mark of a person.** Yes, two:
- Frame 4: the relationship `team:engineering#member@user:emilia` is struck through and marked "deleted", and the very next check returns NO_PERMISSION. Only someone who knows Zanzibar consistency and ZedTokens would show revocation this way.
- Frame 3: the gradient node at exactly the point where the subject is reached.

**10. Faults.**
- Frame 11: the "yes" baseline sits about 20px below the line it answers, and a gradient dash floats before it.
- Visible sourcing notes read like a draft left in: "(read 10 Dec 2026)" in the top bar, "the questions are illustrative", "paths are illustrative schema shapes", "Shortened from the code sample on authzed.com", "Example from the SpiceDB documentation", "Teams named on authzed.com:". The footer also says "Unofficial design concept".
- Frame 6: the dead band.
- Frame 7: the colour bar runs full-bleed while the spine is drawn over it.
- Frame 2: the "Define permissions once" column floats with no top alignment to anything.
- Phone: the nav links are gone and no menu control is visible, so Platform, Docs and Pricing cannot be reached from the header. The header CTA also loses its dash, so the two Book a demo buttons no longer match. The two-line top bar takes up a fifth of the first screen.

**11. Against the old page.** The old page had things this one lost:
- the customer logo strip in the first screen (proof at a glance)
- the system diagram
- the SOC 2 and CNCF badges near the footer
- the warm gradient that carried the brand: the gradient headline and the gradient CTA frame at the end

A regular visitor would recognise the nav, the top bar, the logo and the dark ground, but not much else; the gradient has shrunk to a node and a bar. Even so, the new page looks far more like one person cared about it. The old page is a stack of bordered cards, as on every infra site. The new page is the one you would remember tomorrow: the monospace question and HAS_PERMISSION stay with you.

## Three changes, in order of effect

1. **Carry the check through frames 9 and 10.** Make "#runs" show what AuthZed operates as the same path: a check passing through managed infrastructure with its latency, a ZedToken and an audit-log line. Set the three uptime and ops claims as annotations on that one path, not as a 2x2 grid. Turn "#trusts" into the same check run by named teams, for example `can openai:chatgpt check 37B documents ? yes`, with the logos returned as subjects. Delete the generic grid and the equal-weight quote column.
2. **Make frame 6 a real pause, or cut it.** Either set "Before support-bot runs a tool, check that it may" at the size of the opening question and have it be the first line of the cream frame, so it leads straight into the colour bar and HAS_PERMISSION, or remove the 780px of black around it. Then merge frames 4 and 5. The NO_PERMISSION line becomes the head of the use-case table. Drop the second set of rules, and set the table with spacing only.
3. **Fix the answer and strip the scaffolding.** Set "yes" at the same size and baseline as the question, typed in place of the "?" from frame 1, with no dash. Remove every visible "illustrative", "read on", "shortened from" and "named on" note. Bring back real customer logos (in place of the comma list) and the compliance badges as a quiet row before the footer. Give the phone a menu control.

## One thing to protect

Frame 7: the resource, permission and subject colour bar over the full-width HAS_PERMISSION. It is the page's peak and its clearest statement of what the product does.

## One word

composed

## Scores

| | Score |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 6 |
| Use of empty space | 5 |
| Grouping | 5 |
| Tempo | 6 |
| Ending | 7 |
| Pictures | 4 |
| Finish | 5 |
| **Overall** | **6** |

## Against the old page

The new page is better.
