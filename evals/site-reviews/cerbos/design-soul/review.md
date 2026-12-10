# Review: Cerbos, "The gate" (unofficial concept)

All reviewer roles below were done by the lead in this thread: **no Agent or Task tool was available**. Every read-back is self-review and labelled so. The blind read-back did not happen blind. Real visitors were not tested.

## Soul statement, four lines, with tiers (top of delivery, headless)
- **Who, when** (tier 2, inferred-high): an engineer or security lead whose permission checks are scattered through services, the week AI agents start calling them.
- **Job** (tier 2, inferred-high): decide in one place what each user, service or agent may do, and say afterwards why a request was allowed or denied.
- **Belief** (tier 2, observed, about page): "Authorization is its own layer of the stack." "Policies anyone can read."
- **One detail** (tier 2, observed, audit-logs page): sally, view, expense1, EFFECT_ALLOW, `resource.expense.vdefault`.

Three inferences the direction depends on, and what would overturn them: (1) both engineers and security leads need to see the decision, not the platform (overturned by data that demo requests come from executives who never read code); (2) the cerbos.dev samples may be shown on the home page (overturned by the owner calling them outdated or not YAML-first); (3) Cerbie is equity worth staging larger (overturned by a brand refresh moving away from the mascot).

## Hallmark Picks block (custom route)
- **Idea** · The gate keeps a readable record: every request leaves with an answer and the rule that gave it.
- **Look** · ground near-white warm paper (from cerbos.dev's white); ink near-black (`#1b1c1e`, fetched CSS); field and accent the brand yellow `#ffc11e` (fetched CSS); Archivo condensed 800 display and Archivo text (chosen, replaces Poppins); Fira Code for code (the site's own).
- **Chrome** · nav: edge-aligned mark, GitHub 4.7k, four links, two quiet actions, menu under 60rem · footer: mast with wordmark and the site's paragraph over four link columns, legal row.
- **Hero** · split: words on paper; the yellow gate holds one real decision; Cerbie's tile on the seam (the sanctioned exception).
- **Signature** · the decision line with its answer block and rule.
- **Sections** · Hero · Logos · What happens after login (route of three stops) · Policies anyone can read (live policy) · Every decision, every action recorded (log + lineage) · One platform, four parts · Why teams choose Cerbos (two quotes) · The dog at the gate (close) · Footer.
- **Material** · real: owner headline and lines, sample policy, sample log entry, Cerbie and marks, 8 customer logos, two named quotes, compliance list, GitHub 4.7k, < 1 ms · pictures: none beyond marks · absent: Hub screenshots, playground capture, docs.
- **Sweep** · sloplint `--render`: 0 FAIL · 0 REFLEX · dismissed 58 (JSON keys counted as words in one window) and 25 (two pull quotes) · answered F4 · hero-review in-thread: fix, 4 findings, 2 resolved 2 unresolved · finish-review in-thread: fix, 5 findings, 3 resolved 2 unresolved.

## First-screen gate (on `after/after-desktop-fold.png`, `after-mobile-fold.png`, `.hallmark/shots/index-hero-1280x800.png`)
- Five-second read (self): "an authorization product; it shows one request allowed and why; book a demo." Pass, self-judged.
- Swap test: with the name covered, Cerbie still names it; with Cerbie also covered, the yellow gate and the YAML-named policy string `resource.expense.vdefault` remain Cerbos's own sample. The headline alone fails the swap test (Okta: "protecting every identity"). Partial.
- Headline, sentence, action visible at 1280x800 and 390: pass (CTA bottom 760 at 1280x800 after fix; at 390 actions at y≈1110 of 1688 device px, 555 CSS px).
- Matches generated baseline? No: no dark ground, glow, shield, code-card with traffic lights or icon cards.

## Blind reader (NOT blind: lead, self-review)
Masking was not performed, since the reader already knew the subject; this is recorded as a miss.
1. What and for whom: "An authorization service for software teams: it shows one request, who asked, what for, the answer and the policy that gave it, so engineers and auditors can see why access was allowed." Next: Book a demo or Try Cerbos.
2. Whose: Cerbos (the reader knew). What told it, had it been masked: the yellow and the mascot tile; `api.cerbos.dev/v1` in the policy.
3. Belief: that an access decision should be readable and traceable. Left out: the usual problem section, icon feature grid, stats band, comparison table.
4. Eye: the yellow field, then the Allow block, then the headline. The order is arguably wrong: the headline should be first; the Allow block competes.
5. Remember tomorrow: the white Allow block on yellow, and the dog at the gate.
6. Habit: the split hero (head left, visual right) is the shape a model reaches for. Doubted fact: none, but "Deny" in the playground rests on behaviour not stated in those words on captured pages.

Second pass (with intent card):
7. Idea in first screen: yes (decision in gate). Ordinary place named in advance (`soul.md`): the footer. **Fail**: the footer carries no trace of the idea. Ordinary place of the reader's choosing: the playground's Deny state, where the answer block inverts to yellow on ink. Pass.
8. Never list: no shield/lock/glow (pass, hero); no eyebrow or tracked capitals (pass, sloplint 54/67 clean); no invented decision (pass: only cerbos.dev samples; the Deny explanation line is lead-written and flagged); no card in a card or icon row (pass); no dark security section (pass).
9. Irregularities: Cerbie across the seam is the sanctioned exception. The large empty yellow above and below the decision at 1920 is a mistake of proportion, not an exception.
10. What the old site did better: it spoke to three audiences by tab (Security, Engineering, IAM); it showed integrations and awards; it had more voices (14 quotes); it had an architecture diagram. All are on deeper pages but no longer on the home page.

## Task walk (scripted Playwright in headless Chromium; a real browser, no human; files in `walk/`)
Task, in the visitor's words: "Can this replace the permission checks in our code, and can security see why a request was allowed? If so, book a demo."
- Keyboard at 1440: 40 tabs in order, banner → nav → hero actions → playground radios → playground link → both code blocks (focusable for scrolling) → part links → close actions → footer. Every stop had a 2px solid outline. Pass.
- Playground by keyboard: arrow keys on the radios re-evaluate: admin/read → Allow rule 2; admin/create → Allow rule 1; user/create → Deny "No rule in this policy allows role user to create document." Pass.
- No JavaScript: the static Allow by rule 2 shows; the policy is fully readable. Pass.
- Reduced motion: result changes with no transition (read after 50ms). Pass.
- 320 and 390 wide: no horizontal scroll (scrollWidth 320, 390). Menu opens, 6 links visible. Pass.
- Touch targets under 24px: at first, "Try Cerbos playground" and the three legal links (fixed with padding, rechecked: pass). "Download the ebook" remains under 24px; it is inline in a sentence (WCAG 2.5.8 inline exception).
- Text at 200 percent (root font-size): no horizontal scroll at 1440. Pass. Not tested: browser zoom to 400 percent reflow.
- Images blocked (all SVG): page and text intact; logos fall to their alt text; Cerbie seam has empty alt (decorative). Pass.
- Console: no errors, no failed requests from file. Links: 42 links, 24 unique, all https and copied from the live site. Not followed live (allowlist): docs.cerbos.dev, play.cerbos.dev, hub.cerbos.cloud, community.cerbos.dev, solutions.cerbos.dev are unverified destinations.
- Long text: not tested with a longer principal name; `resource.expense.vdefault` broke mid-word at 375 (fixed with `<wbr>` after each dot, rechecked in the 375 render).

## Hallmark hero review (in-thread; `review-hero.md` read and run on myself)
First word: **fix**.
1. CTA below the 1280x800 fold (sloplint 44b): resolved (headline measure 12ch, smaller clamp, less padding).
2. Two filled ink buttons on one screen (nav Book a call and hero Book a demo): resolved (nav actions quiet).
3. Split hero, head left and visual right, is the shape `direction.md` names as the page made anyway: unresolved; mitigated by the full-bleed yellow field and a real decision instead of a picture.
4. The headline is the owner's category line and could sit on Okta's page: unresolved by choice (equity: on three cerbos.dev pages).

## Hallmark finish review (in-thread)
First word: **fix**. Page is about: one authorization decision and the readable rule behind it. One thing a visitor would remember: the white Allow block on the yellow gate, and the dog.
1. Seen before: the split hero (as above). Unresolved.
2. Clean: the record section's right column is a head, one fact and one line beside the log: thin. Partial (log set larger to carry the section).
3. The playground's Deny line asserts behaviour not stated verbatim on captured pages. Kept and listed as a hypothesis.
4. Logo row at 36px, grey, small marks (Utility Warehouse) are hard to read. Unresolved, minor.
5. Mobile hero gate had 190px of empty yellow above the decision: resolved (padding reduced).
Carried: the idea runs through hero, route (Cerbos's stop is yellow), playground (hit lines turn yellow, answer flips), and the close. It does not reach the footer. Gap: the footer.
Must not be diluted: the real decision in the yellow gate.

## Lead's detail pass
Headings alone, in order: Authorize every identity. Govern every action. / What happens after login / Policies anyone can read / Every decision, every action recorded / One platform, four parts / Why teams choose Cerbos / The dog at the gate. Tells the story. Curly quotes in prose; straight quotes only inside code. The verbatim Rob Crowe quote keeps its spaced hyphen ("mesh - millions"); a no-break space now binds the hyphen to "millions" so no line ends on it. Title and description from the live site; favicon and touch icon from the site. No share card, no 404, no print stylesheet (not built: static concept).

## Sorting
1. Broken or invented fact: none found. Two lead-written explanatory lines (playground result text; hero captions) are labelled and listed as changed copy.
2. Blocked task: none.
3. Failed read-back: the read-back could not fail honestly (not blind). The pre-named ordinary place (footer) failed.
4. Craft: split-hero familiarity; thin record column; small logos.

Send-backs used: hero gate 1 (fold fix). Run total 1 of 2.

## Ledger
Logged to `design-soul/ledger.json` in this folder (the shared ledger lives outside the folder and was not written): world "the gate and its record", source wayfinding + subject documents, hero demonstrate, ground white with one saturated block, display Archivo condensed, device the decision line, broke "symbol in the hero replaced by one real decision". Hallmark log: `after/.hallmark/log.json`.
