# Fresh eyes: Cerbos home page (redesign)

Frames refer to the 11-frame strip of the new page. "Old frame" means the 13-frame strip in `before/`.

## The questions

**1. The idea.** With frame 1 covered, the page still has an idea: one permission grid (maria, dev, priya and agent-7 against view / approve / export / delete on expense report EXP-2291) is shown in each state an authorization system can be in: nobody knows, everyone is allowed, one file decides, one rule revokes, every cell is logged. This is an argument, not a style.

**2. Reach.** The grid is at work in frames 1, 2 (cells filled with `api/expenses.ts:88` and red `?`), 3 ("Without a policy layer": all allow, agent-7 "inherits"), 4 (rule numbers stamped in the allowed cells, beside the YAML that sets them), 6 (agent-7 row turns red under "Rule 5"), 7 (the decision log is the grid's cells as rows) and 9 (the grid again, with a "you" row added). Frame 5 holds on through EXP-2291 and a lone `allow` chip. Content you could lift onto any other site unchanged: the pricing cards in frame 8, the three-up quotes and the four link columns in frame 10, the compliance badge row in frame 7, and the logo strip under frame 1.

**3. Figure.** In the squint the figure is the three-line headline. The grid below reads as a pale, even lattice, and the shield is a small dark spot in its corner, so the grid, which is the idea, is second. Later frames: 2 has one figure (the `?` grid), though the dark code block top right competes. 3 has one figure (the yellow allow block). 4 has two of equal weight (the black YAML panel and the grid), which is right for a cause-and-effect pair. 5 has none: four equal boxes. 6 has one (the yellow band, with the shield and the headline). 7 has two (log and portrait quote), plus the badges as noise. 8 has one, the pricing row. 9 has one, the ending grid. 10 has none: three quotes and four link lists of equal weight.

**4. Emptiness.** On the first screen the empty space is one shape: the gap between the headline and the right-hand paragraph, which floats lower than the headline's top. One shape that does not work: inside the grid card, the band to the right of the shield above the column heads is a wide white strip that frames nothing and looks like a header row that failed to fill. Quiet frames are allowed: the gaps above "Authorization was always the gap" (frame 2 to 3) and below the frame 3 bullets are generous and read as breath, not as missing content. The tail of frame 9 under the ending grid, before the rule into the quotes, is a little long.

**5. Grouping.** Mostly distance does the work, and the page rightly avoids cards. Boxes doing distance's job: the four architecture boxes in frame 5 (PEP SDK, PDP, Synapse, Hub are not equals: one asks, one answers, one feeds context, one is a control plane above all the others, yet they get equal cells); the four pricing cells in frame 8 (Cerbos PDP is open source and a different kind of thing from the three Hub plans). The badge row in frame 7 repeats in stickers the list of standards the paragraph above it already names. Left edges: the right column jumps from x=888 (frame 1, frame 9) to 837 (frames 2 and 5) to 783 (frame 4). The worst frame, 5, has four: 140, 163 inside the boxes, 837 for the integrations note and the quote's 140 again with a different measure.

**6. Tempo.** The strip moves. The turn is frame 4, "One file answers the grid", where the cells first carry rule numbers. The peak is frame 6, the yellow band where agent-7's row goes red. But three "before" states come first (all deny in frame 1, `?` in frame 2, all allow in frame 3), and frames 2 and 3 make the same point (no single answer) in two grids, so the turn takes a long time to arrive. Frames 8 and 10 are the interchangeable run: they could sit in any order on any SaaS page.

**7. The ending.** Frame 9 answers frame 1 at the same weight: the same headline turned round ("Every identity authorized. Every action governed."), the same grid, now with "Policies loaded: 2 files" and yellow cells, and a fifth row, "you / Your stack, your identities", that asks the visitor to bring one rule of their own. That is a real ending. Then it is undone by frame 10: a second quotes section, a link sitemap and an awards line, before the footer. The last thing you see before the footer is a list of links, not the grid.

**8. Pictures.** The thing itself is shown, as far as an engine can be: a real-looking SDK call, a policy file, a `docker run` command and a decision log. Cerbos Hub, the paid product, is never shown, only named. The made pictures are by one hand: the grid in its states, the flat yellow shield with the mascot. Particular, not stickers, except the nine compliance badges in frame 7, which are stickers. No text sits on a busy picture. One photo (Rob Crowe in frame 7), black and white, fine. No generated-image faults.

**9. The mark of a person.** Frame 2's cells: `api/expenses.ts:88`, `approvals/rules.py:17`, `admin/delete.go:30` shared by two roles, `?` where nobody wrote a check. Only someone who has grepped a real codebase for permission checks writes that. Also frame 4's rule 4, `expr: P.attr.acting_for == R.attr.owner`, and the caption "agent-7 may view only because it acts for maria, the owner."

**10. Faults.**
- Hero grid card: dead white band to the right of the shield; the shield makes the header row twice the height of the data rows.
- Frame 4: the `docker run` command wraps mid-word ("cerbos-quickstart/po / licies", "ghcr.io/cerbos/cerbo / s:0.58.0"), which a developer will read as a broken copy target.
- Rob Crowe of Utility Warehouse is quoted twice (frame 7 and frame 10), with Utility Warehouse also in the logo strip.
- Frame 6: the revoke grid in the yellow band has a heavy black bottom rule that no other grid has; it looks like a shadow left on.
- Phone: header is one row (logo, star count, menu). Main links sit behind the menu, but both CTAs are on the first screen. The first screen shows what the page is about: headline, paragraph and the deny grid, which drops the word "deny" for a bare × and still reads. Good.
- No maker's notes to self visible, apart from the small "Unofficial design concept. Not affiliated with Cerbos." line in the footer, which is a disclaimer, not copy.

**11. Seen before.** The layout of frame 1 (small eyebrow, big left headline, short paragraph and two buttons right, a wide product object below) is this year's developer-tool hero. The typeface is the geometric sans every SaaS site uses. Frames 8 and 10 are template. The big move, a single table whose cells change state down the page, I have not seen on a vendor home page; it belongs to this subject.

**12. Against the old page.** The old page had warmth and range: the 3D mascot in a box, animated allow/deny chips, a large logo wall, tabs per team, and in old frame 5 a clear identities → Cerbos → actions diagram, which was the old page's one idea and is now absorbed into the grid. It also had the "See how Cerbos works for your team" cards, which the new page reduces to text links. A regular visitor would know where they are: same headline, logo, yellow, nav and CTAs. The new page looks far more like one person cared about it and is the one I would remember tomorrow. The old page is a stack of sections, with a cookie banner over its hero.

## The four extra questions

**1. Novelty.** The shape of the page (split hero, logo strip, tinted bands, pricing row, quotes, link columns, dark footer) is this year's. The frames that are this year's template: 1's layout, 5, 7's badge row, 8 and 10. The frames that could only belong to this subject: 2 (file paths and `?`), 4 (rule numbers in cells beside the YAML), 6 (a row revoked by one rule) and 9 (the `you` row). The grid is the novelty, and it carries most of the page.

**2. Wow.** Frame 4: the YAML on the left, and on the right the grid with `rule 1`, `rule 2`, `rule 3`, `rule 4` stamped in exactly the yellow cells the file allows, with delete left denied. It explains the product in one look. Frame 6 is the runner-up. The first screen is not one of them: it is the quietest state of the grid, sixteen grey "deny"s, so the hook is something you understand, not something you see.

**3. Cohesion.** Yes: the EXP-2291 grid, with the same four principals, returns in a changed state in frames 1 (all deny, no policies), 2 (file paths and `?`), 3 (all allow, agent-7 inherits), 4 (rules 1 to 4), 5 (the `allow` chip coming out of the PDP), 6 (agent-7 revoked), 7 (cells as log lines) and 9 (two files loaded, plus `you`). The shield returns in 1, 6 and 9. Frames that could be removed without loss: 8's position could move (pricing interrupts the run from revoke to ending), and all of frame 10 except the footer could go or be folded in. Frame 3's grid could merge with frame 2's.

**4. Compelling.** The page wants a demo booked, or a free trial. I feel a reason in two places: the `you` row in frame 9 ("Bring one of your own authorization rules. An engineer will write it as a policy with you and run it."), which makes the demo concrete and small; and frame 4's "Run it yourself: start the PDP, drop the files in, ask." with the command, for the developer. Frame 6's line "No credentials rotated, no restarts." is the one that would move a security lead. Not merely cool.

## Verdict

**Three changes, in order of effect.**

1. **Tell the problem once, so the turn comes sooner.** Merge the grids of frames 2 and 3 into one "today" grid: file paths and `?` for maria, dev and priya, and "inherits" in agent-7's row, with frame 3's three bold lines (agents blur identity, standing access, no kill switch) set beside it. "One file answers the grid" then lands one screen earlier, and the page goes deny → nobody knows → one file → revoke → record → you.
2. **Let the `you` row be the last thing before the footer.** Move the three-up quotes and the awards line above the pricing row or cut them (and drop the second Rob Crowe quote), fold the four link columns into the footer, and move pricing up next to frame 5 so it does not sit between the revoke peak and the ending.
3. **Finish the grid and the code at the edges where they break.** Put the shield and "Policies loaded: none" into a normal-height header row (or set the shield outside the card beside the caption) so the hero grid has no empty band; break the `docker run` command at its flags, one per line, never mid-word; drop the black underline from the frame 6 grid; and redraw frame 5 as a request path (PEP SDK asks → PDP answers `allow` ← Synapse feeds context, Hub above distributing policies) instead of four equal boxes. Pick one right-column edge and use it in every frame.

**One thing to protect.** The EXP-2291 grid and its states, especially frame 4's rule numbers in the allowed cells, and the `you` row that ends it. Revision must not turn it into a generic diagram or split it into cards.

**One word:** composed.

## Scores

| | |
|---|---|
| idea | 9 |
| reach | 8 |
| space | 7 |
| grouping | 6 |
| tempo | 7 |
| ending | 7 |
| pictures | 7 |
| finish | 6 |
| overall | 8 |
| novelty | 8 |
| wow | 7 |
| cohesion | 9 |
| compelling | 7 |

**Against the old page:** much better.
