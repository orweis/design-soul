# Review: Okta, round 2 (unofficial concept)

## Soul statement in four lines (tiers in `soul.md`)
- Who: an IT or security lead asked which AI agents can reach their systems; admins passing to Login (tier 2 + 5, inferred-low).
- Belief: "To get security right, you have to get identity right." (tier 2, observed; steers, not copy).
- One detail: the owner's line is about light, and the page already lives at night (tier 2, observed).
- Refusal: no invented people; atmosphere stays, the cast leaves (lead hypothesis).

## Self five-second read (self-review, written from `after2/after2-desktop-fold.png` before rereading intent.md)
A dark, empty office at night, a single shaft of blue light, and a very large serif sentence whose first half is lit and second half sits in shadow: "Bring agents out of the shadows". An enterprise security company talking about AI agents; next I would press Dive deeper or Contact sales. What I would remember: the shaft of light and the half-dark sentence. Weaker than a blind read; the lead wrote the brief.

## Checks

| Check | Result |
| --- | --- |
| True | Pass (self-check). Every line, figure, logo, phone number and link is from okta.com's home page (`before/before-text.txt` and the live HTML fetched 10 Dec 2026). Carousel stories two and three and their links were taken from the live HTML. Two generated pictures are illustrative only and disclosed in the footer line. Not verified by a second reader. |
| Particular (blind reader) | Not run, packet ready (`readback/`). |
| Decided | Self-review only. Largest choice: an empty dark room with one light and the half-lit headline in place of a cast. Typical thing absent: a person, mascot or product panel in the hero. |
| Deep | Self-review only. Ordinary places chosen in advance: the footer disclosure line (rewritten to stay true: the tool changed) and the closing band (night returns, the dawn picture, a coral horizon above the footer). Both carry the idea. |
| Character check | Not run, packet ready (`readback/pair-*`). |
| Task walk | Ran in Playwright (`work/walk.js`), self-run, links not followed. 1440 keyboard: skip link first, 2px focus ring on every stop through the header and hero. 320 and 390: no horizontal scroll; Menu opens with all ten items, Free trial reachable. 720 wide at 200% text: **found** the absolute header overlapping the headline; fixed with a measured header height (`--top-h`, 10rem fallback without script); rechecked, no overlap, no horizontal scroll. Images blocked: **found** the error handler removed the wordmark, leaving no name in the nav; restricted to the two decorative pictures; the hero falls back to plain night and the half-lit headline still reads. Reduced motion: the warm-up animation is off. Console: no errors after a fix (a `const top` collided with `window.top` and threw; sloplint caught it). |
| Builder | Hallmark 2.0.0, custom route. `sloplint --render`: 0 FAIL, 0 REFLEX, 0 WARN, 1 WAIVED (38iii, the unlit half of the headline), 2 DISMISSED (42 owner's footer, 46a owner's figure), 7 NOTE (owner's words under `copy: verbatim`). Full output in `work/sloplint-final.txt`. Hero review and finish review: in-thread (no subagents), see below. |

### Hallmark finish review, in-thread (the lead read the prompt and the screenshots; not a fresh context)
First word: `fix`. About: an identity company's page that starts at night with one light and ends at first light. Remembered: the shaft of light and the half-dark headline.
1. Seen before: the identity-kinds section is rows of label and value between hairlines, which Hallmark lists as the page you would make anyway. Partly answered by setting the kind names at 5 vw; **unresolved** as a form.
2. Clean: the "stories" screen under the hero is three small entries in a large night area; nothing in it is big enough to be its reason. **Unresolved** (kept quiet on purpose as the carousel's remains, but it reads adrift).
3. Clean: the analysts screen is a head and two short paragraphs with small marks. **Unresolved**; the owner's figure 211% could be set large but the intent card allows one exception and it is spent on the headline.
4. Carried: the idea lives in the hero, the night bands and the close; the three day sections carry it only by being day. Partial.
5. What the old page did better: the carousel let a visitor flip between three stories in the first screen; the kinds section had a big colour panel with art. Nothing a visitor could do before is impossible now; the other two stories are one scroll lower.
Do not dilute: the half-lit headline in the dark room.

## Human pass (marks added after the build was clean)
1. Optical: the hero headline, the kind names and the closing head are hung 0.05 em left so the serif capitals' sidebearings meet the text edge, not the grid.
2. Motion with a reason: the unlit half of the headline warms once on load (opacity 0.55 to 1 over 1.2 s), a light coming on; everything else is still; off under reduced motion.
3. Small pleasure in an ordinary place: selecting text in any night section lights it in the coral horizon colour.
4. A line only this subject could write, from its own material: the footer disclosure, kept in the owner's sentence and changed only where the truth changed ("generated using an AI image tool").
5. Deliberate asymmetry: the first of the three story entries carries a coral rule and no description; it is the story the visitor is standing in.

## Overrides (rule 9)

| Builder rule | Kept | Reason |
| --- | --- | --- |
| 58 screen and page word budget (481 words, 120 on one screen) | Every owner line, all sections in the owner's order | Owner's copy outranks the budget; `copy: verbatim` stamped, the gate reports as notes |
| 58 hero sentence of 12 words or fewer | The owner's 14-word lede | Owner's words |
| 19 buzzwords ("Future-proof", "Empower", "seamless", "All rights reserved") | The owner's sentences verbatim | Banned lists apply to new copy; round 1's sixteen rewrites restored |
| 38iii a coloured word inside a heading | The unlit half of the headline | It is the idea: agents out of the shadows; waived once, in the hero |
| 42 default footer shape | The owner's footer columns and legal row | Kept wiring on a redesign |
| 46a verify metric | 100% (McLaren) and 211% (Forrester) | The owner's own figures, carried as found |
| 80 no drawn or generated illustration / imagery policy | Two generated atmosphere pictures | The subject's signature is an atmospheric night world; extending it outranks a builder's refusal (`builders.md`, Pictures); no people, no product, no logos; disclosed |

## Changed copy (before → after)
- Footer: "Some images on this page were generated using the AI tool Midjourney and are used for illustrative purposes." → "Some images on this page were generated using an AI image tool and are used for illustrative purposes." (true of the new pictures; `?art=owner` restores the owner's art and the owner's sentence).
- Tags and tabs in tracked capitals ("OKTA SECURES AI", "PRODUCT INNOVATION", "OKTANE 2026", "BLUEPRINT ALLIANCE", "AGENT SSO") → sentence case, same words (Hallmark Floor 9; the owner sets them in caps through CSS).
- "Read more" (twice): visible text unchanged; a hidden suffix names each report for screen readers.
- "OKTANE ON DEMAND" (a label above the Oktane story) → dropped as an eyebrow; the story keeps its tab name "Oktane 2026", headline, sentence and both links.

## Absent, and the one piece of material that would help most
Absent: Okta's licensed faces (SeasonMix, Aeonik; stand-ins used); the content of four blog topic tabs (they link to the blog); the cookie-consent script (Cookie Preferences is a disabled button); a real photograph of an Okta office at night. The one piece: **a photograph of a real Okta office or the Okta HQ lobby at night**, which would replace the generated room with a true place and keep the idea.

## Misses
- Blind judge, blind reader and character check not run (no subagents); packet ready. The claim that a stranger remembers this over the old page is the lead's, not a reader's.
- Both Hallmark reviews in-thread, not fresh context.
- The middle of the page (kinds, analysts, reading) is competent and quiet; the idea carries there only as "day". Three finish findings unresolved.
- The "stories" screen under the hero reads adrift.
- The hero picture is generated; it needs the owner's approval. Fallback: `?art=owner` (owner's Midjourney scene, with people) or no picture (plain night).
- The light cone crosses the unlit words at some widths between 40rem and 60rem; measured contrast holds at 1280 and 1440 (sloplint 40 clear) but was not measured at every width.
- Two "Read the highlights"/"Watch now" link targets were inferred from the order of hrefs in the live HTML.
- Not tested with real visitors.
