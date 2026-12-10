# Review: Okta home page concept (unofficial)

**Unofficial concept.** Built from the live okta.com home page captured 9 and 10 December 2026. Not made with or for Okta. Hypotheses below need the owner.

## The statement, shown once (headless: placed at the top)

| Line | Statement | Tier · confidence |
| --- | --- | --- |
| Who, when | An IT or security lead asked which AI agents can reach their systems; also the admin on the way to Login | 2+5 · inferred-low |
| The job | Know every person and agent that can get in, and decide what each may do | 2 · inferred-high |
| The one detail | Okta's own "AI agents" list: name, status, owner, "Register AI agent" | 2 · observed |
| The refusal | No generated people, sparkles or wash; only real identities as pictures | lead · hypothesis |

Three inferences it rests on, and what overturns each: (1) this quarter's visitor asks about agents (analytics showing most visits are SSO buyers or admins); (2) a product render beats a cinematic scene as proof for this buyer (recall testing); (3) Okta would retire Midjourney imagery on its home page (the owner says the art direction is deliberate).

## Hallmark Picks block (custom route)

**Hallmark · v2.0.0**
- **Idea** · Okta's home page as a register: every identity kind, customer and proof written down as an entry, with no made-up faces
- **Look** · paper `oklch(98.8% 0.004 264)` from Okta's `#fbfbfa`; ink tinted from `#1e1e1e`; Okta blue `#0131ff` as the hero block, the Blueprint band and the primary control; navy `#00033e` for nav and footer (all from okta.com CSS, brand-truth fetch 10 Dec 2026). Newsreader display (stand-in for licensed SeasonMix), Albert Sans body (stand-in for licensed Aeonik)
- **Chrome** · nav: navy bar, announcement line over wordmark, six links, Free trial and Contact us, `<details>` menu under 75rem · footer: navy, large mark sign-off, contact line, two link columns, picture-sources entry, legal row
- **Hero** · owner headline left; a flat Okta-blue block right holding Okta's AI-agents product render and its ruled entry
- **Signature** · the ruled register entry (name, fact, way in)
- **Sections** · Hero · What are you securing? (three entries) · Blueprint band · Customers (logo line, McLaren photograph + 100%) · Analysts (Leader, 211%) · Reading (three entries) · Three ways to start · Footer
- **Material** · real: all copy and figures from okta.com, six logos, the McLaren photograph, Okta's product render · pictures: no library photos, nothing generated · absent: a screenshot of the product we took, any customer quote
- **Sweep** · Floor 0 FAIL · Reflex 0 · 4 dismissed (23 ×2 committed posture; 46a McLaren 100% from okta.com; 19 "All rights reserved" kept as legal text) · hero-review: in-thread, fix, 3 findings, 1 resolved 2 unresolved · finish-review: in-thread, fix, 5 findings, 2 resolved 3 unresolved

Sloplint history: first run 1 FAIL (58: 140 words in the footer window) + 7 WARN; fixes over four runs (cut duplicate footer button and social links, tightened two lines in "Ready to secure", made post tags the links, spacing, a large mark sign-off in the footer); final run `0 FAIL, 0 WARN, 4 DISMISSED`.

## First-screen gate (on the render, self-review)

- Five-second read: "Okta, about AI agents, with a way to dive deeper or contact sales". Pass (not by a stranger).
- Swap test with the name covered: the headline alone could be Permit's or Cerbos's; the product render ("Register AI agent", Okta's UI) and the blue are Okta's. Weak pass.
- Idea visible and leading on: the ruled entry under the picture leads to the ruled "What are you securing?" register. Pass.
- Headline, sentence, main action visible at 1280×800 and at 390: pass (`after-desktop-fold.png`, `after-mobile-fold.png`, `.hallmark/shots/index-1280x800.png`).
- Not the generated baseline: no gradient hero, no shield, no three cards. But the silhouette (head left, picture right) is Hallmark's named "page you would make anyway". Partial.

## Hero review (Hallmark `review-hero.md`, in-thread: no subagent tool)

First word: **fix**.
1. The silhouette is the default split hero (head left, picture right). Unresolved: kept because the picture is the demonstration; the blue block and its entry are the departure. Logged as a miss.
2. The product render is small at 1440 and carries Okta's own violet-to-orange wash back into the page. Partial: re-cropped tighter to the two cards (`okta-ai-agents-product.jpg`, 1200×600 crop from Okta's asset). The wash remains because the image is the owner's.
3. The headline is the owner's campaign line and passes the swap test only with the picture beside it. Unresolved: copy is the owner's; owner material that would fix it is a real console screenshot.

## Finish review (Hallmark `review-finish.md`, in-thread)

About: Okta's identity platform for agents, workforce and customers, told as ruled entries. Remembered: the big serif "Leader" and "211%", and the blue block with the agent list.
First word: **fix**.
1. Clean: the footer has a large empty navy band under a 280px wordmark, added to satisfy gate 58 rather than for the page. Unresolved; reported.
2. The figure move is used three times (100%, Leader, 211%); the intent card planned one exception. Unresolved; intent card updated to say so.
3. Section-head links ("Explore customer stories", "The Okta blog") float in the right column away from what they open. Unresolved (craft).
4. Mobile reading entries overlapped (tag over title) at 375. Resolved (single column under 60rem), rechecked.
5. Mobile lost Login (utility bar hidden under 40rem). Resolved: Login, Contact us and Search added to the menu; rechecked at 390 (`menu390` walk shot).
Carried: the register device reaches the hero, the identity rows, the reading list, the three ways and the footer sources entry. Seen before: the analyst pair reads like a common "stat pair" pattern. Idea line describes the page: yes; largest gap is that the hero picture is still an atmosphere-heavy render.
Must not be diluted: the ruled entries and the absence of generated imagery.

## Blind reader (NOT blind: self-review)

No subagent tool, so the lead, who wrote the brief, read the renders. The wordmark was not masked because masking does not blind a reader who already knows. Treat everything here as self-review.
- Pass 1: "A home page for Okta's identity security, pitched at enterprise IT and security teams worried about AI agents; next I would click Dive deeper." Whose: Okta (the product UI, the blue, the customer row; also the unmasked wordmark). Believes: proof over atmosphere. Left out: a hero illustration, a testimonial, a stats strip. Eye: headline, blue block, Dive deeper. Machine-made look: the split hero silhouette; the triple big-figure move.
- Pass 2 (with intent card): the idea is in the first screen (entry under the picture), in the ordinary place chosen in advance (footer "Pictures on this page" entry and the three ways), and in a place of the reader's own choosing (the reading list, tags as entry names). Never list: no generated people (pass), no glow or gradient in CSS (pass; the product image carries one), no eyebrow or tracked caps (pass, sloplint), no equal cards (pass), no invented proof (pass). What the old page did better: motion and spectacle in the first frame; the three carousel stories (two dropped).

## Task walk (lead, real browser via Playwright; findings)

Task: "find out whether Okta covers AI agents, and get to Login or a trial."
- 320 and 390 wide: no horizontal scroll (scrollWidth 320/390). Pass.
- Keyboard at 1440: skip link first, then announcement, utility links, wordmark, six nav links, Free trial; every stop shows a 2px outline (light blue on navy, Okta-blue on paper). Pass.
- Phone: Login was not reachable at 390 (utility bar hidden). **Blocked task; fixed** by adding Login to the menu; rechecked.
- Footer links measured 17px tall at 390, spaced 8px: passes WCAG 2.5.8 only on spacing. Fixed to 25px with padding.
- Hero image blocked: alt text shows on the blue block, the entry and link stay. Pass.
- Text at 200% (720 wide): no horizontal scroll; the nav collapses to Menu. Pass.
- Reduced motion: nothing animates on the page. Pass.
- Longest plausible label (a 70-character identity name): no overflow. Pass.
- Console: no errors; no failed requests on the file render (Google Fonts loaded).
- Links: hrefs copied from the okta.com source; not followed (okta.com is reachable but following 40 external links was not done). Two link targets are uncertain (Agent SSO, Okta secures AI posts).

## Lead's detail pass
Curly apostrophes in copy; no em or en dashes; one heading level skip checked (h1, h2, h3 in order; footer h2s are column heads). Title, description, lang present. Favicon and share card not built (concept). 404 not built.

## Checks: what ran and what did not

| Check | Result |
| --- | --- |
| True | Pass on self-check: every number (100%, 211%, 30-day, 2026, phone numbers) and every logo is on okta.com's home page; no generated images. Not checked by a second reader. |
| Particular | Not validly run: reader was not blind. Self-read picked Okta. |
| Decided | Self-read: largest choice is the ruled register with the product in the hero; the missing typical thing is a hero illustration/scene. |
| Deep | Ordinary place chosen in advance (footer sources entry, three ways): the entry form reaches both. Self-review. |
| Task walk | Ran in a real browser; one blocked task found and fixed (Login on phone). |
| Builder | Hallmark sloplint --render: 0 FAIL, 0 REFLEX, 0 WARN, 4 DISMISSED. Hero and finish reviews in-thread, both "fix", 3 findings left unresolved. |
| Real visitors | Not tested. |

## Changed copy (before → after)
See `../summary.json` `changed_copy` for the full list.

## Absent, and the one piece of material that would most improve it
Absent: a product screenshot taken from a live tenant; any customer quote; the names behind "Fortune 100s, governments"; the Product innovation and Oktane carousel stories. **Most useful material:** a real screenshot of the Okta AI-agents console in a telling state (a list of agents with owners), to replace the marketing render and its gradient.
