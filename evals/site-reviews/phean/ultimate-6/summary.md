# Summary: Phean home page, round 6 (ultimate-design)

**Status: final** (one revision made after the outside critique). Draft captures: `ultimate-6/draft/`. Packet and review: `ultimate-6/critique/`.

## Idea
Agents push all day and stop only at the top for your call -> the page climbs the logo's slope, and every section halts at one question for you.

## Signature object: the decision request at the summit
- **Opening (first screen):** "The launch is ready. Ship it on Monday?" waiting at the top of the painted hill, above the boulder; ember dot, "Waiting on you". It works: 1/2 or click answers it ("Sent to 3 agents"), with Undo.
- **Decisive (peak, about 60% down):** the same request, twice the size, centred, full width on the dusk painting with the boulder at the top: "You made the call: Ship it". Under it: "Camus said one must imagine Sisyphus happy. We imagine him delegating."
- **Answered (ending):** same card, same place, on the empty dusk hill (the boulder is done): "Shipped on Monday, on your call." Then the next request is the visitor's: "Give your agents one place to ask? 1 Create a workspace / 2 Read the docs".

## One action
Create a workspace. Old first screen: 14 exits; all still reachable (header, menus, command + Copy, "See how decisions work" as a text link).

## Objections and proof
| Objection | Proof used | Rung |
|---|---|---|
| Fit: my agents? | the real agent marks, each linking to its docs page; the real `claude mcp add` command | 5 |
| "They already ask me in chat" | Or Weis's launch-post line about "tab number seven"; six example questions scattered across apps | 2 / 5 |
| Effort: another tracker | task rows climbing Inbox -> Done, written by agents (docs, agent loop) | 5 |
| Where do I answer | the Decisions queue: options, recommendation, Resume in Claude, keys (docs, Decisions) | 5 |
| Trust: what can an agent reach | isolation, level + lifetime, revoke, "Phean has no connectors of its own" | 5 / 7 |
| Lock-in / price | MIT licence, GitHub, self-host on Vercel + Neon. No price is published: none shown | 3 |

## Kept, cut, merged, moved
- **Kept, amplified:** the clay-agent painting world (now opening, peak and ending); the Sisyphus/Camus line (to the peak); the decision card UI (now the signature object); logo (real path from the site header); Bricolage Grotesque + Inter; indigo + ember; headline with its indigo second sentence; all eight agent marks as the site's own SVG (Instinct in type, as the old page had no mark).
- **Carried:** every header control, command + Copy, Pause the animations, full footer directory, blog posts, Theme (Dusk/Ledger/Ink/Console) and Appearance (Light/Dark/System) with the site's own theme tokens.
- **Compressed (after revision):** handoff walkthrough -> six numbered cards climbing a hill, with status chips (two mock windows cut); personal-assistants section -> three calls inside the Decisions section; use-case tabs -> one line of links; timetable mock -> cut; features grid -> cut, keeping goals and digest; the Decisions mock -> the site's own rendering of its Decisions page.
- **Merged:** 01/02/03 Sisyphus steps into the peak and the ten-windows section; three-step start redrawn as rising ledges.
- **Retired:** the old animated Sisyphus scene (robots and an anime figure drawn in code), replaced by the brand's own dusk painting at the peak with the same question answered; the old animated product mock-up on the first screen, replaced by the working request card.

## Critic
Word: **composed**; overall 7; against the old page: better. Protect: the request's three states (kept unchanged).
1. *Merge frames 6 to 8 into one climb and drop the stagger elsewhere.* Done. The handoff is now six numbered cards climbing a drawn hill, each with the old page's status chip (Chat, Handing off to Claude, Picking up, Operator: Claude, Handing off to Grok Bot, Done). The features grid and the cairn picture are cut. "Only a person approves a goal" and the digest line moved into the Decisions section, and so did the three assistant calls. The three steps and the trust notes moved below the ending, on its dusk ground. The marks sit on one baseline and the task rows are a straight column.
2. *Show the real product once, in frame 4.* Done. Phean's Decisions page, as phean.ai itself renders it (the Globex sample workspace, 2 requests waiting, the subject-line decision), was captured from the live site at 2x with the floating panels and cookie banner hidden. It is captioned "The Decisions page, in a sample workspace." It replaces the drawn queue. The phone-inbox and timetable views were not brought back.
3. *Fix the finish.* Done. The full `https://phean.ai/mcp` now fits at 1440. The trademark and Codicons note moved to the footer. The Camus subtitle is off-white on a soft dark field. The phone shows "Phean is the decision center for your AI agents and personal assistants." above the buttons, and the long paragraph is hidden there.
Strip comparison: the page went from 10 frames to 9 (8,460 px from 9,005). After the peak it is now one climb and then the ending, not three beige frames.

## Pictures
All real: hero-light, hero-dark, cta-band from phean.ai/marketing; decisions-page.webp is phean.ai's own rendering of its Decisions page (sample workspace), captured from the live home page. Agent marks: inline SVG from the phean.ai home page. No generated pictures. Card, task rows and queue are HTML drawings labelled "Example" where they are samples.

## Skills used
ultimate-design throughout; Design Soul material.md (Finding, Keep, True), idea.md, score.md s1-4, space.md s1-4 and s8, pictures.md, builders.md conflict table, look.js, fresh-eyes.md; Wondel.ai cro-methodology (ONE action row), obviously-awesome (Step 1), storybrand-messaging (2. Has a Problem), made-to-stick (3 Concrete, 4 Credible), top-design (Design Process 1-2); Hallmark direction.md (custom route, "Spent" list) and sloplint twice. Not opened: refactoring-ui, web-typography, steve-jobs-design-review, ux-heuristics (their step 5/6 checks done by hand from the ultimate-design text).

## Overrides (Hallmark lint)
Accent word in head (brand's own headline); "Acme" (site's own example); pure #fff on buttons (brand button); word and section budgets (owner's copy); theme-token literals (site's own theme tokens); five weights (noted).

## Finish list (after revision)
True: every claim is from the home page, the docs or the blog; samples are labelled Example or "sample workspace". Kept: all old first-screen controls reachable; brand art at opening, peak and ending. Maker's-note search: only the footer line. Phone: one-row header, menu opens with every section, the card on the first screen, 0 px sideways overflow. Reduced motion: animations off. Controls: answer, Undo, keys 1/2, Copy, Pause, menus, Theme and Appearance all tested. No missing files.

## Not checked
Live keyboard pass through every control; screen reader; scripting off (page complete without it apart from the card's answer and Copy); tablet widths 640-1100; Ledger/Ink/Console in light mode by eye; whether theme names map to the exact live accents (taken from its CSS).
