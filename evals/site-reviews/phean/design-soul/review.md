# Review: Phean home page concept

Unofficial concept. Built with Hallmark 2.0.0, custom route. Every role below was played by the lead in one context, in sequence: **none of the read-backs is blind.** This is self-review and is labelled so throughout.

## Soul statement in four lines (for the owner to correct)
- Who, when: someone already running several agents in separate chat windows, who just found a question that waited all morning (tier 2, inferred-high).
- The one detail: a Decision, one question with numbered options, the agent's recommendation and a way back to its session; number keys pick (tier 2, observed).
- The belief: "The agent proposes; the human disposes." (tier 2, observed, founder post). Not used as copy.
- Only-ness: the only task ledger whose tasks the agents write, where a person's whole part is the question waiting on one page (tier 2/3; untested against Linear, Asana, HumanLayer, which were unreachable).
Inferences the direction depends on: visitors already run agents; the Decision is the product's centre (not pipelines or handoffs); the clay scenes are not the recognised asset.

## Kept, broken
- Kept: mark (as captured), headline words, sentence, "Create a workspace", the MCP command, bone paper, periwinkle actions, apricot for waiting, Bricolage Grotesque and Inter, numbered option chips, the name story and the Camus line, nav and footer link targets, MIT and trademark lines.
- Broken: the category's symbol-as-hero (mascot, staged photo, geometry; here the clay boulder). Replaced by the call itself: an agent's question set larger than the page headline, its options pressable with 1, 2, 3.

## Blind reader (NOT blind: the lead, after writing the brief)
Inputs: `readback/masked-desktop-fold.png`, `readback/masked-mobile-fold.png`, `readback/masked-desktop-full.png` (name and mark replaced with "Xxxxx"; the boulder picture still shows). Name list given to myself: Permit.io, Okta, Cerbos, OpenFGA, Linear, Asana, HumanLayer, Phean.

First pass, answered as plainly as I could from the renders alone:
1. "A product where AI agents send you their questions as multiple-choice requests and you answer them on one page; it is for people running several agents. Next I would press an option, then Create a workspace."
2. Whose: Phean. What told me: the decision page with numbered options and the boulder/Sisyphus band. Contamination: I wrote the brief and know the answer; with the cohort list alone, HumanLayer (human-in-the-loop approvals for agents) is the name a cold reader could plausibly pick, and I could not test that.
3. Belief: the agents should do the work and a person should only decide. Left out: logos, customer quotes, numbers, pricing, a feature-card grid.
4. Eye: the question, then the three options, then the headline. Right order for the idea; a cold reader may need the headline sooner to know whose page it is.
5. Tomorrow: "the site that opened by asking me which subject line goes out on Monday."
6. Habit or machine: the two-column ruled "Capture, claim, ask, complete, remember" list is the most template-like screen. The section heads follow the familiar big-grotesque-head plus grey-lede rhythm. No fact doubted; every sample is labelled.

Second pass, with `intent.md`:
7. Idea in the first screen: yes. In the ordinary place named in advance (the cleared request): yes, "0 waiting on you / Nothing waits on you. Your agents will ask here when they need a call." (`walk/phone-clear.png`, `walk/desktop-clear.png`). In a place of my choosing (the assistants log): yes, the 07:05 row is the only tinted row and carries keys 1 and 2.
8. Never list: no invented proof (true: footer and connect section carry none); no glow or floating panel stack (true); no mascot in the first screen (true; boulder only in the name band); no 01/02/03 decoration (true after removing keys from the loop list, where they were decoration); no eyebrows or tracked caps (true; the "2 waiting on you" chip is a live status).
9. Sanctioned exception: the hero question larger than the h1. No other irregularity found.
10. What the old one did better: it explained handoffs and the five use cases, and its clay scene is warmer and more memorable at a glance. This concept only links to those.

Lead's comparison with soul.md: the reconstruction matches the job and the one detail. It does not reconstruct the "tab number seven" situation; the queue section states it only implicitly. Result: **pass, self-read, not blind**; the particular check is unproven.

## Task walk (headless Playwright; visual and scripted, not a person)
Script: `design-soul/walk/walk.js`; images in `walk/`.
| Where | What happened | What should have happened | Disposition | Recheck |
| --- | --- | --- | --- | --- |
| Hero, 390 touch | tap 2: outcome line says what was picked, that the answer would go to Copywriter agent, nothing sent; next request arrives; tap 1 clears | same | ok | pass |
| Hero cleared state, 390 | "0 waiting on you" chip stayed apricot and the outcome line and chip inherited display size (selector too broad) | neutral chip, body-size outcome | fixed (`.clear-state .empty`, `.status--clear`) | pass, `walk/phone-clear.png` |
| Keyboard, 1440 | Tab order: skip link, mark, nav, GitHub, Sign in, Get started, options 1 to 3, Create a workspace; every stop shows a ring; key 2 picks, works twice through to the cleared state | same | ok | pass |
| Reduced motion | next request swaps instantly | same | ok | pass |
| 320 wide | no horizontal scroll (scrollWidth 320) | same | ok | pass |
| 320 wide, 200% text | first the hero options, then the h1, "Create a workspace" and the close statement ran past the edge, hidden by the clip | wrap | partly fixed (options and question now wrap); h1 and nowrap button still clip at this extreme | open, minor (beyond WCAG 1.4.10, which is met at 320/100%) |
| Images blocked | mark disappears, alt is empty beside the visible name; captions remain | same | ok | pass |
| Long option label | no overflow at 320 | same | ok | pass |
| Footer links, 390 | 17 px tall, 4 px apart (under 24 px target) | 24 px | fixed (padding) to 30 px | pass |
| Inline docs links, 390 | 20 px tall | inline text links are exempt under 2.5.8 | kept | n/a |
| Console | no errors, no failed requests (file://) | | ok | pass |
| Links | 22 phean.ai targets return 200; github.com/orweis/phean returns 403 through this sandbox's proxy (not a dead link; linked from the live site) | | ok | |

## Hallmark's record
- Floor/Reflex sweep: `sloplint --render` final: **0 FAIL, 0 WARN, 1 ANSWERED, 5 DISMISSED.** Path to it: 2 FAIL at first hero render (34 phone overflow of h1; 58 word budget), then 58 window budget FAILs at five different windows fixed by cutting copy (every cut listed in summary.json), 34 at 375 from the code block fixed, REFLEX 1 (Inter on two small headings) fixed, 49b footer wrap fixed. Dismissed on the record: 58 (h1 is the owner's 9-word headline; page total about 596 words with the kept footer and agent links), 49 (option labels wrap on phones by design). Answered F6.
- Hero review: **in-thread** (no subagent available), first word `fix`, 3 findings: lower band disconnected from the headline (resolved: actions and command on one row, sentence aligned to the h1), phone first screen without h1 and action (resolved: compact request on phones, h1 and primary action now in the 390 first screen), headline over seven words (unresolved, kept as the owner's words).
- Finish review: **in-thread**, first word `fix`. Page is about: a ledger where agents ask and you decide. One thing remembered: the opening question with its 1 2 3. Seen before: the loop list reads close to a two-column feature grid (unresolved). Clean: the numbered keys on the loop list were decoration (resolved, removed). Carried: the idea reaches the queue, the morning log, the connect steps and the empty state (no finding). Plus the 200% text case (unresolved, minor).
- Picks block (custom):
  - Idea: the page opens on a call that is waiting for you, and you can make it.
  - Look: bone paper `#f3efea` and ink `#151820` (Phean's CSS), periwinkle `#414c9c` for actions (Phean's), apricot `#f7a55f`/tint for waiting only (Phean's signal), Bricolage Grotesque 700 (Phean's display; collides with Hallmark's Editorial theme, kept as brand equity), Inter 400/600 (Phean's body).
  - Chrome: nav edge-aligned with the site's own links and one action; footer the mark over three link groups.
  - Hero: full-width apricot field with one sample request; h1, sentence, actions and command beneath on paper.
  - Signature: the numbered key you press to make the call.
  - Sections: Call, Lead, Queue, Flipped (with Timeline capture), Sample morning, Loop, Name, Connect and close, Footer.
  - Material: real: the site's copy and sample data, links, mark, brand colours and faces. Pictures: hero built from the site's sample (labelled), one capture of the site's Timeline render, the site's boulder picture. Absent: logos, quotes, metrics, a signed-in screenshot.
  - Sweep: Floor 0 FAIL, Reflex 0, 5 dismissed, 1 answered; hero-review in-thread fix 2/3; finish-review in-thread fix 1/3.
- Material ask: one screenshot of the real Decisions page (signed in, non-private requests) to replace the built hero sample and stand as evidence.

## The lead's detail pass
Headings read in order tell the story (question, split of labour, one place to ask, flipped, assistants, loop, name, connect, close). Curly quotes and apostrophes throughout; one ellipsis character in the typed form; no dashes. Tabular figures on times. Focus visible instantly (base.css). Captions on both pictures; alt text names the essential detail. Selection, caret, scrollbar themed by base.css. Title and description are the site's own. No 404, share card or print sheet (single concept page: not built, listed as absent).

## Checks
- True: pass, with notes. Every fact, name and figure traces to phean.ai pages captured 9 and 10 December 2026. Samples are the site's own samples and are labelled. Derived, not found verbatim: the "Recommended" tag (from the agent's recommendation), the Builder agent's options "Cursor" and "Offset" and its topic "Paginate the events API" (from the site's own activity line), and the empty-state sentence (a hypothesis, flagged). No generated images.
- Particular: not tested blind. Self-read picked Phean; contaminated.
- Decided: self-read found the largest choice (the agent's question as the largest type) and an absence (no proof row, no feature cards in the first screens).
- Deep: the cleared request state and the assistants log carry the idea; checked by script and screenshot.
- Task walk: scripted headless walk, results above; no real touch device, no screen reader.
- Builder: Hallmark 2.0.0 custom; sloplint 0 FAIL 0 WARN; both reviews in-thread, verdict `fix`, partially resolved.

## Limits
The readers are the lead in one context. The blind judge at stage 4, the blind reader, the task walker and both Hallmark reviews were not independent. The cohort that matters most (task trackers and human-in-the-loop tools) could not be reached. Nothing here says real visitors will recognise or prefer the piece.
