# AuthZed home page (redesign): review

## 1. The idea
Ignore frame 1 and the page still says one thing: authorization comes down to one question with a yes/no answer. You ask `check`, you get `true`, you revoke, you get `false`. This is an idea, not a style. The hero's orange `true` and the red `false` in frame 3 are the two halves of it.

## 2. Reach
The idea is at work in frames 1 (the check panel and `true`), 2 (seven if-statements against one `checkPermission` call), 3 ("Revoked means revoked." with the delete, then check again, then `false`) and 5 (three API calls, with the third ending `→ true`). It is weaker in frame 4: the quotes are about documents and permissions, but the motif isn't there. Frames 6 and 7 could go on any infrastructure company's site as they are. Frame 6 is a four-column plans table. Frame 7 is a big sentence with two buttons. The four use-case cells in frame 3 (AI agents, RAG, multi-tenant, sharing and search) are also generic copy laid out in a grid.

## 3. Figure
In the squint, the one figure is the word `true` in the right panel. The headline is a close second, so the first screen has two weights: a large block of text on the left and one glowing word on the right. They hold each other in balance, and `true` wins. Later frames:
- **Frame 2:** one dominant thing, the "before" code block. The "after" card is correctly smaller.
- **Frame 3:** one dominant thing, "Revoked means revoked." in red. This is the page's peak.
- **Frame 4:** one dominant thing, the large OpenAI quote on cream.
- **Frame 5:** several things of equal weight. Three identical cards sit under a headline of the same size as the others.
- **Frame 6:** none. The headline and four equal columns.
- **Frame 7:** one dominant thing, the closing headline, but it has nothing next to it.

## 4. Emptiness
On the first screen the empty space is mostly one shape: a dark L that runs above the headline, down the gutter between text and panel, and under the CTAs. It works. The quiet frame is frame 4, the cream band, which slows the page down well. Gaps that frame nothing:
- **Under frame 2's code:** the band of about 130px, and the empty column under the left copy.
- **Right of "Same engine. You choose who runs it." (frames 5–6):** the right half is dead. It reads as an intro paragraph that never loaded.
- **Right of "We run the authorization." (frame 7):** the right side is empty again, and the space under the CTAs before the footer is slack.

## 5. Grouping
- **Rules doing work that distance could do:**
  - The hairline rules between sections (frames 2/3, 5/6, 6/7).
  - The cell borders in the 2×2 use-case grid in frame 3.
  - The vertical rules between the four plan columns in frame 6.
- **Boxes doing work that distance could do:** the three bordered cards in frame 5 could be three columns separated by space.
- **Rows of equal items that aren't equals:**
  - The four plans in frame 6. Cloud is badged "most popular" but has the same size as the others. Open-source SpiceDB is really the other path from the hero, not one of four products.
  - The use-case grid in frame 3. AI agents and RAG are the page's headline story but sit level with multi-tenant and sharing.
- **Left edges:** frame 3 is the worst, with about five. These are the headline, the panel's inner text, the left copy column, the orange-ruled feature items (which are indented), and the grid column at roughly 660px, plus its second column.

## 6. Tempo
The strip moves.
- **Turn:** frame 2, from what AuthZed is to why homegrown authorization fails.
- **Peak:** frame 3, "Revoked means revoked." It has the biggest type on the page, the only red, and the `false`.
- **Rest:** frame 4, the cream band.

After the rest, frames 5, 6 and 7 are interchangeable in rhythm: each is a small label, a large white headline at the left and content below. Sections usually build back up after a rest. These three just step down.

## 7. The ending
Side by side with frame 1, frame 7 says "We run the authorization." with the same two buttons. It answers "AuthZed runs SpiceDB for you" in words. It does so at a lower weight than the opening, because the half of frame 1 that made it memorable, the check panel and `true`, is missing. It is not a small note above the footer, but it is half an answer. The footer then ends on "Unofficial design concept. Not affiliated with AuthZed."

## 8. Pictures
The thing itself is shown, as code and a CLI result: the hero panel, the before/after code, the revoke strip, the three calls. They are all by one hand: the same mono face, the same dark cards, the same orange-for-yes and red-for-no. Each one shows something particular, such as `agent:support-bot` and `team:support#member`. None of them is a sticker. No text sits on a busy picture. There are no generated images, so none of those faults. Customer logos and the frame 4 quotes use real names. There is no diagram of the relationship graph, which the old page had.

## 9. The mark of a person
The `via team:support#member` line under `true`, and the two relationship tuples that explain it. Only someone who knows Zanzibar-style authorization would show *why* the answer is true. A close second is "A ZedToken comes back with the write" / "at_least_as_fresh: that ZedToken" in frame 3.

## 10. Faults
- **Phone header:** it is one row, but it holds only the logo and "Book a demo". There is no menu, so Product, Use cases, Customers, Docs, Pricing and Sign in can't be reached from the header. The first screen does show what the page is about.
- **Frame 5, card 02:** the tuple `tool:search_docs#invoker@team:support#member` wraps and leaves a lone "r" on its own line.
- **Hero:** "Illustration — not a live system" in the panel header, and "illustration" again in frame 3's revoke strip. These read as the maker hedging, not as text for a visitor.
- **Hero buttons:** "Revoke support-bot" looks like a working button, but on a static page it promises an interaction the caption then disowns.
- **Footer:** "Unofficial design concept. Not affiliated with AuthZed." is a note from the maker, not part of the page.
- **Plans table:** the "most popular" badge in frame 6 sits loosely on the baseline next to "Cloud".
- **Nothing broken in layout:** I found nothing clipped or colliding apart from the wrap above.

## 11. Seen before
Yes. The shape is the 2024–26 developer-tool home page: dark background, a big grotesk headline with part of it greyed out, an orange pill CTA with a mono secondary link, a terminal card on the right, a logo row, then a cream testimonial band. Resend, Linear-era clones, Vercel's and Clerk's pages, and WorkOS are all close relatives. The `true`/`false` big mono word is the one move that is its own.

## 12. Against the old page
**What the old page had that this one lost:**
- The brand gradient (peach to pink to violet), which made it unmistakably AuthZed.
- The User → Agent → MCP/RAG → SpiceDB diagram, which showed the AI architecture.
- The Turo and Redpanda case-study cards.
- The fuller nav, including the phone menu.
- A real footer.

**Would a regular visitor know where they are?** Mostly, from the logo, the orange accent, the customer names and the copy, but the room has changed colour.

**Which looks more like one person cared about it?** The new page. It is half as long, says one thing, and every picture serves that thing. The old one was a long stack of equal panels with a cookie banner and a chat bubble over the first screen.

**Which would you remember tomorrow?** The new page, and specifically `true` / `false`.

## Three changes, in order of effect
1. **End frame 7 on the motif.** Put the hero's check panel back beside "We run the authorization." as a compact panel at the same weight as frame 1's. Show `check document:… edit user:…` → `true` with "p99 sub-25ms" as its caption. That figure is already on the page in frame 3. This makes the last screen answer the first in kind.
2. **Make frame 6 a choice between two, not a row of four.** Lay out "SpiceDB, open source: run it yourself" against "AuthZed: we run it" as the two large options. Cloud leads, and Dedicated and Self-hosted sit beneath it as smaller variants. Fill the dead right half next to "Same engine" with that pairing. Drop the vertical rules and the floating badge.
3. **Carry the motif through frame 5 and bring back the graph.** Turn the three boxed cards into one unboxed line: `writeSchema` → `writeRelationships` → `checkPermission` → `true`. Draw it as the same tuple graph the hero describes, with agent, team and tool as nodes and the old page's diagram as the source. Fix the wrapped "r" and remove the card borders. While you are there, add a phone menu with the six main links, and delete the "Illustration — not a live system" captions and the footer disclaimer from visitor-facing copy.

## One thing to protect
The hero check panel: subject / can / resource → a huge orange `true` → `via team:support#member`. It pairs with the red `false` in frame 3. It is the page's idea, its figure and its mark of a person in one object.

## One word
**composed**. The idea, space and sequence are all present. The idea falls away after frame 5, but it is there.

## Scores
| | |
|---|---|
| Idea | 8 |
| Reach of the idea | 6 |
| Use of empty space | 6 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 5 |
| Pictures | 7 |
| Finish | 6 |
| **Overall** | **7** |

## Old vs new
The new page is **better** than the old one. It is clearer, more distinctive in its central move and far less cluttered. It loses the brand gradient, the architecture diagram and phone navigation, which keeps it from "much better".
