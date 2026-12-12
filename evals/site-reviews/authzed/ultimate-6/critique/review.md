# AuthZed home page: fresh-eyes review

Frames are numbered as in `strip.png` (13 frames). I read the whole page in 1600px slices, plus the phone screen, the squint and all of `before/`.

## 1. The idea
With frame 1 covered, the page's idea is this: one deleted relationship, `folder:finance#viewer@user:bob`, has to reach every service at once, and the page shows six services answering "can Bob still see it?" until they all say no. That is an idea and not just a style.

## 2. Reach
The idea is visibly at work in these frames:
- **1:** the struck tuple over six "?" columns.
- **2:** the six-place table, where each service has its own check, cache and answer (yes / yes / yes / maybe / yes / no).
- **3:** the same six labels sitting on one SpiceDB box that holds the struck tuple.
- **6:** Alice, Charlie and Bob's assistant, followed by the red "Six caches, each on its own clock" row (yes x5, no) against the teal row "at least as fresh as Alice's ZedToken" (no x6).
- **9:** each use case written as a tuple being added or struck, though the idea is faint here.
- **11:** the struck tuple again, six "no"s, and a seventh column.

Frame 7 carries the idea only in its copy ("Follow Bob's removal…"). Its six stops are ops features, not steps in Bob's removal.

Content that could be lifted onto any other site unchanged:
- frame 4's agent cards and code box;
- frame 5's "37 billion" plus quote;
- frame 8's Turo quote;
- frame 10's logo wall and quotes;
- frame 12's mission and newsletter band.

## 3. Figure
**Squint:** there are two figures of nearly equal weight. The headline "AuthZ infrastructure for the AI era" and the tuple line glow at the same brightness. The "?" grid barely registers. The tuple is the page's real subject, but the slogan still wins or ties.

Later frames:
- **2:** one dominant thing, the headline. The table is a grey field with no peak, and the one "no" in it is not marked.
- **3:** one, the SpiceDB box. The code block below competes a little.
- **4:** none. Five columns of equal weight plus a code box.
- **5:** one, "37 billion".
- **6:** one, the red band. This is the page's best figure.
- **7:** several of equal weight, the six-stop timeline.
- **8:** none. A small quote and a link line.
- **9:** none. A list.
- **10:** several: the heading, the logo grid and two quotes.
- **11:** one, the struck tuple.

## 4. Emptiness
On the first screen the empty space is one L-shaped field, to the right of the headline and subhead. It is clean and deliberate.

Frames allowed to be quiet: the openings of frame 7 and frame 11, which are open headline frames.

There is no gap that reads as a failed load. Frame 8 comes closest: a Turo quote and one link line sit in a band of dark, then the next section starts. It reads as left over, not as rest. The right 40% of every section header is empty all the way down, consistently. It is a rule, not a failure, but it adds to the sameness.

## 5. Grouping
Boxes doing distance's job:
- the "Example" chip on frame 2's table;
- the bordered SpiceDB box in frame 3, whose column labels sit flush on its top border, almost colliding;
- the code box in frame 4, which is pushed in as a fifth "column".

Rows of equal items that are not equals:
- **Frame 7's six stops.** "written / checked / logged" follow Bob. "migrated / patched / paged" are vendor chores.
- **Frame 4's columns.** "Tenants" and "Code" are not agent surfaces like "AI agents / MCP servers / RAG retriever".
- **Frame 10's logo grid.** It has rules over 6 + 4 cells and repeats the hero's logos.

Worst frame: 9. Each use-case pair alternates its indent. The first item's title is at x≈340 and its code at ≈737. The second item's title is at 144 and its code at ≈541, and the dashed rules stop at ≈1100. That makes four left edges in one list, and it looks like a grid bug, not a choice.

## 6. Tempo
The page does move. The first turn is frame 3 ("Define permissions once"). The peak is frame 6, the red yes-row against the teal no-row, where the problem from frame 2 is replayed and solved in the same six columns.

Two things break the run:
- Frames 4 and 5 (agents, then 37 billion) interrupt the argument between the problem and its proof.
- Frames 7, 8, 9 and 10 after the peak are an interchangeable run of managed-service, quote, use-case and open-source-plus-logos frames. Any order would do.

## 7. The ending
Side by side, frame 1 and frame 11 make the page's best pair:
- **Frame 1:** the struck tuple, six columns, six "?".
- **Frame 11:** the same tuple at the same size, six teal "no"s, and a seventh column, "Your next relationship", that holds the Book-a-demo button.

The ending answers the opening at the same weight. It is not a note above the footer. The mission/newsletter band (frame 12) that follows is calm and does not steal it.

## 8. Pictures
The product itself is shown only as its notation: tuples, a schema, `zed` commands, a `checkPermission` call. For a database that is honest, and all of it is one hand, mono type in the same colours.

But no screen of AuthZed itself appears: no dashboard, no Playground, no audit log. The old page's diagram of agent → MCP server / RAG retriever → SpiceDB, with CheckPermission and LookupResources edges, is gone, and nothing replaces it as a drawn picture of the system. Frame 12's badges (SOC, Rising Star, CNCF) are stickers.

There are no generated images, so there are no faults of that kind, and no text sits on a busy picture.

## 9. The mark of a person
- Frame 6 cites the Zanzibar paper's "new enemy problem" and stages it as a three-step story (Alice removes Bob, Charlie moves the Q4 plan in, Bob's assistant reads it). It ends with `--consistency-at-least <ZedToken>` and the red tag "saw step 2, missed step 1". Only someone who has debugged stale-cache revocation writes that.
- Frame 2's "a line in the prompt → maybe" for AI agents is the second such mark.

## 10. Faults
- **Frame 9:** the alternating indents described above (four left edges, rules stopping short of the measure).
- **Frame 3:** the six column labels touch the SpiceDB box's top border.
- **Frame 4:** the mono subhead "plan + call tools" wraps to two tight lines, while the neighbouring columns use one.
- **Frame 5:** the line under "37 billion" reads as a fragment: "documents. How ChatGPT enforces permissions with AuthZed."
- **Frame 1:** the hero strike line starts a few pixels left of the tuple's first letter.
- **Gradient overuse:** gradient type is used on five headlines (frames 1, 3, 6, 7's ZedToken statement, and 11), so it stops marking anything.
- **Repeated logos:** the hero logos come back in frame 10.
- **Maker's note in the footer:** "Unofficial design concept. Not affiliated with AuthZed." is a note for this review, not for a visitor, and must not ship.
- **Phone:** the header is one row (logo, Book a demo, Menu) and every main link is reachable through Menu. The first screen says what the page is about and shows the struck tuple and the "?" grid. The tuple runs edge to edge with no margin to spare.

## 11. Seen before
The shell is this year's dev-infra template, the same family as Vercel, Linear, Neon and Resend, and the same as the old page:
- near-black ground;
- a grotesque sans with mono labels;
- a two-tone headline with a gradient second line;
- a ruled six-column grid;
- a logo strip under the hero;
- a pill CTA with a gradient border.

What I have not seen on an auth vendor's home page is the yes/no board: six services as columns, answered again in each act.

## 12. Against the old page
**What was lost:**
- the drawn architecture diagram of agents, MCP and RAG feeding SpiceDB;
- the "Fully managed" video;
- the per-use-case "Learn how" links;
- the inline newsletter email field.

A regular visitor would know where they are: same nav, same hero words, same colours, same CTA pill.

The old page is the template run straight through: logo bar in a box, three-column cards, case-study cards in gradient borders, a gradient-framed CTA, and a cookie banner over the second screen. The new page looks like one person cared, and it is the one I would remember tomorrow because of Bob and the red yes-row.

**Verdict: much better.**

---

## Novelty
I have seen the shape before: the dark template described above. The template frames are:
- frame 4 (agent cards plus a code box);
- frame 5 (big number plus quote);
- frame 7 (six-stop managed-service timeline);
- frame 8 (quote);
- frame 10 (logo wall plus quotes);
- frame 12 (mission and newsletter).

Frames that could only belong to this subject:
- frame 1 (the struck tuple over six "?");
- frame 2 (six places, six caches, six answers);
- frame 6 (the new-enemy sequence and the two answer rows);
- frame 11 (the tuple again, six "no"s, and "Your next relationship").

## Wow
I would show a colleague frame 6, the full-width red band "Six caches, each on its own clock" with yes yes yes yes yes no, hard against the teal "consistency: at_least_as_fresh" row of six "no"s. The first screen is nearly one of them: the struck tuple and the six "?" set the question beautifully. But the headline ties with it in the squint, so it is the second-best screen, not the first.

## Cohesion
Yes. The tuple `folder:finance#viewer@user:bob` and its six service columns return in a changed state each time:
- **Frame 1:** struck; the six columns read "?".
- **Frame 2:** the six columns answered by today's ad-hoc checks: yes / yes / yes / maybe / yes / no.
- **Frame 3:** the tuple struck inside the one SpiceDB box, with the six labels feeding into it.
- **Frame 6:** the delete as a `zed` command; six caches say yes in red; SpiceDB says no x6 in teal.
- **Frame 7:** Bob named in the copy only.
- **Frame 9:** a smaller relative, `team:finance#member@user:bob`, struck.
- **Frame 11:** the tuple struck at full size, six "no"s, and a seventh column that is the CTA.

Frames that could be moved or removed without loss:
- Frame 4 could move after frame 6.
- Frame 8 could be removed (fold the Turo line into frame 7).
- Frame 10's logo wall could be removed, since it repeats frame 1's logos.

## Compelling
The page wants "Book a demo", with "Run SpiceDB locally" second. I do feel a reason. It comes in frame 2, at the column "AI agents: 'Only use documents the user can see.' / a line in the prompt / maybe". In frame 6, "saw step 2, missed step 1" turns that unease into a named bug.

The pull is toward trying SpiceDB rather than booking a call, and the page knows it: the seventh column in frame 11 is a clever close. This is more than cool.

---

## Three changes, in order of effect
1. **Run the argument unbroken from problem to proof.** Order it frame 2 → 3 → 6 (new enemy and the two answer rows), then 5 (37 billion as the same guarantee at scale), then 4 (agents, now read as "the sixth column, solved"). After the peak:
   - delete frame 10's logo wall, since frame 1 already carries it;
   - keep the SpiceDB facts (Apache-2.0, GitHub stars, Discord) and the two quotes as one frame;
   - fold frame 8's Turo quote into frame 7.
2. **Make frame 7's timeline actually follow Bob's one relationship.** Give it three stops, each drawn in the page's own notation:
   - *written*: the struck tuple;
   - *checked*: the `CheckPermission` call, with the page's existing "sub-25ms at millions of queries per second" line;
   - *logged*: the delete recorded for audit, shown as the same tuple with no invented log format or fields.

   Move "migrated / patched / paged" to one plain sentence under it ("We also run the migrations, the patches and the pager"). Six false equals become three true steps and a sentence.
3. **Put frame 9 on one grid.** Every row gets the group label at 144, the title at 340 and the tuple at 737, with full-width dashed rules, and each row gets back the old page's "Learn how" link. In the same pass:
   - give frame 3's six column labels clear space above the SpiceDB box;
   - keep the gradient type for the hero and the closing line only (frames 1 and 11).

## One thing to protect
The struck tuple and its six service columns, which go from ? (1) to yes/maybe (2) to red yes against teal no (6) to six no's plus "Your next relationship" (11). This is the page.

## One word
**composed**

---

## Scores (1–10)

| | |
|---|---|
| idea | 9 |
| reach | 8 |
| space | 7 |
| grouping | 5 |
| tempo | 6 |
| ending | 9 |
| pictures | 5 |
| finish | 6 |
| overall | 8 |
| novelty | 7 |
| wow | 8 |
| cohesion | 9 |
| compelling | 7 |

Against the old page: **much better.**
