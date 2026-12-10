# Review: LINGsCARS home concept (unofficial)

All roles run in sequence by the lead in one context (no Agent or Task tool). Every "reader", "judge", "walker" and "reviewer" below is **self-review** and is labelled so. The blind read-back is the step most damaged by this: the reader had written the brief.

## Builder: Hallmark 2.0.0, custom route
- Scaffold `theme.mjs scaffold --custom`; tokens filled; stamp, critique line, one waiver (49b) and one dismissal (42) in `after/styles.css`.
- Process miss: the hero and the rest of the page were written in one pass, not hero first; the hero-stage lint (`--stage hero`) was not run on its own.
- Final `sloplint --render`: **1 FAIL, 1 WARN, 6 WAIVED (49b, the nine FAQ questions wrapping to two lines at 320), 1 DISMISSED (42)**.
  - **FAIL 58** at y≈7400 (1440): 258 words in one 900 px window. Cause: the regulatory paragraph (FCA, commission, ICO), carried verbatim. Not fixed: the only fixes are rewording legal text (forbidden by Design Soul's `composition.md`) or collapsing it (would hide a disclosure). Probe with that paragraph hidden (scratch copy): 0 FAIL, densest screen 94 words (WARN). Reported, not waived (Floor gates cannot be waived).
  - WARN 58: 993 visible words on the page against a 450 budget. The twelve offers, 51 makes, nine questions and legal text are inventory. Confirmed, not fixed.
- Fixed along the way: placeholder tokens (48), nav overflow at 375 (34), hero running past 1920 (44d, by splitting four offers into the hero and eight into the next section), 258 → 94-word screens (58: shorter term labels, the people copy trimmed, questions set three across), photo share (83), thin FAQ (77), bare `1fr` track (50), phone wrapping at 320 (49b).
- Hero review (in-thread, prompt read by the lead because no subagent): **fix**. 1) The signature (the slide with the face in the car) sits under the search and is cut by the fold at 1280 × 800 and 1440 × 900: *partial*, it is visible from y≈650 at 1440; moving it above the search would push Get deals below 800. 2) Not a screen a model would make by default: the price column in yellow and the term blocks are not the baseline; the split head-left / list-right is. *Unresolved, accepted.*
- Finish review (in-thread): **fix**. Findings: 1) FAIL 58 legal text (above), unresolved. 2) The close was a yellow field, breaking "yellow means money": *resolved*, the close now sits on the light sheet with the number in the site's blue, as in the header. 3) Ling's slides colour their own term blocks magenta / blue / magenta, while the device uses blue / magenta / yellow: a visitor sees two codes on one screen at 1440. *Unresolved*; the device took the slides' form, not their order. 4) Long derivative names wrap under the name at 1440 (Renault 5): *accepted*, the names are facts. Seen before: the dark band of car rows reads near a comparison site until the slide and tiles appear. Clean: nothing without a job. Carried: the term blocks run through all twelve offers; the idea is absent from the questions and the makes by design (goes quiet).

## Blind reader (in-thread, NOT blind)
Masked renders: `design-soul/masked/masked-desktop-fold.png`, `masked-mobile-fold.png`, `masked-desktop-full.png` (wordmark replaced by a grey block, "LINGsCARS" and "Ling's" replaced by tokens; the three category tiles removed because the name is drawn into them; the slides keep the face). Name list given: Vanarama, Select Car Leasing, Carwow, Leasing.com, Nationwide Vehicle Contracts, LINGsCARS.

First pass, answers as written:
1. "A UK car-leasing broker's home page listing a dozen personal lease offers with monthly price, initial payment, term and mileage, for someone shopping by monthly budget; I'd pick a budget and press Get deals, or ring the number."
2. LINGsCARS. Told by: "from Newcastle" in the lede, the cut-out face in the driver's window, the paisley band, the blue / magenta / yellow. **The reader knew the answer before looking**; this pick is not evidence.
3. Believes the price and its terms should be shown, not hidden behind a quote form. Left out: a review badge, lifestyle photography, a "how it works" strip.
4. Eye: yellow prices, then the headline, then the Get deals bar, then the slide. Right order for a shopper.
5. Remember: the face in the car, the yellow prices, the three coloured chips.
6. Habit: the split hero with a search column. Doubted fact: £280 on the slide beside £267 for the same Mazda 6E in the list (two different deals, both as found on the live site).

Second pass with `intent.md`:
7. Idea in the first screen: yes (rows of price plus three blocks). Ordinary places named in advance: the empty-search line ("No special offers on Audi at that budget yet. See every Audi deal"): the voice is there, the device is not. Favicon: three bars, present. Own choice, the "In stock" flag: cyan, plain.
8. Never list: no carousel (slides are still), no review badge, no icon cards, no emoji (dropped), both Mazda prices carried. All found.
9. Sanctioned exception: the paisley band. Mistake: the slides' own block colours disagreeing with the device.
10. The old site did better: the search showed every control large and alone at 390 with the slide above it; Ling's face was the first thing seen on the phone. In the concept the face comes after four offers on the phone.

## Task walk (Playwright, headless; in-thread)
Task in the visitor's words: "Find a car I can lease for under £250 a month, and see what I'd pay up front."
- 390 touch: budget "Up to £250 a month" → Get deals → status "4 of 12 special offers match", rows Skoda Kamiq £233, Skoda Kamiq £244, Volkswagen Polo £231, Kia Picanto £232, each with its initial payment visible. Pass.
- Empty result: Audi + under £250 → "No special offers on Audi at that budget yet. See every Audi deal" linking to the live Audi page. Pass.
- Business or van: the form sends the visitor to the live site's business car or van deals pages (observed URLs). Pass (navigation verified for business).
- Keyboard at 1440: skip link first, then logo, six nav links, phone, WhatsApp, the two radio groups (arrow keys move the choice), four selects, Get deals, the slide, the offers. Every stop had a visible outline. Pass.
- Touch targets at 390: initially 35 links under 24 px (footer and header text links): fixed with padding; recheck 0. Pass after fix.
- Images blocked, reduced motion, text at 200 %: no horizontal scroll, prices and terms remain; header phone and labels wrapped after a fix (`design-soul/walk-390-noimg-200pct.png`). The logo's alt text is clipped in its fixed-width box when the image is missing: minor, open.
- 320 wide: scrollWidth 320, nothing past the edge. Pass.
- Console: 0 errors, 0 failed requests from file://. External links not followed (they point at the live site; a sample of URLs was taken from the live page's own links on 10 December).
- Not done: a real screen reader; a real phone; real visitors.

## Checks (the four)
1. **True** (lead, self-review): every price, term, derivative, make, phone, address and legal line traces to `captures/subject/before-text.txt`, the slides or the deal page. New words are listed in `summary.json` `changed_copy`. Inferred completion: "Most arrive in 4 to 12 weeks" (live text is truncated at "4 to 12 week..."). The alt text no longer claims the face is Ling's (not stated on the site). Pass, with that one flagged completion.
2. **Particular**: reader picked LINGsCARS but was not blind. Inconclusive.
3. **Decided**: largest choice named: the yellow prices beside coloured term blocks, offers before anything else. Missing from a typical page: the hero carousel and review badge. Pass (self-review).
4. **Deep**: empty-search line carries the voice and the phone; favicon carries the device. Partial.

## Not run
Field scout, sketchers, blind judge, blind reader and task walker as separate agents; the cohort capture (all hosts refused); real-user testing; Impeccable.
