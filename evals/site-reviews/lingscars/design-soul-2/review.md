# Review: LINGsCARS home concept, round 2 (unofficial)

One agent, no subagents. Per the skill's "Without subagents" section, the blind judge, the blind reader and the character check were **not run on myself**; the packet for the last two is in `readback/`. Everything else below is self-review and labelled so.

## Lead's five-second read (self-review, written from `after2/after2-desktop-fold.png` before reopening intent.md)
"A loud paisley page of UK car lease deals from Newcastle: a huge poster of a red Mazda at £280 a month with a face in the window, three more posters under it, a search box pinned on the right, a phone number top right. I'd pick a budget and press Get deals, or ring." Matches the idea. Weak evidence: I wrote the brief.

## Builder: Hallmark 2.0.0, custom route
- `theme.mjs scaffold --custom`; tokens filled; stamp with `copy: verbatim`; critique line; waivers 59, 72, 77, 83, 39b; dismissed 42; answered F1, F15, F20 (all in the first lines of `after2/styles.css`).
- Process: nav and hero were built and captured first (`work/v1-*`), but the rest of the page was generated in the same pass from `work/gen.py` before the hero-stage lint ran. Not strictly hero-first. Miss.
- `sloplint --render --genre playful`, final: **1 FAIL, 0 REFLEX, 0 WARN, 5 WAIVED, 3 ANSWERED, 1 DISMISSED, 5 NOTE.**
  - **FAIL 30a, kept on purpose (override, rule 9):** the owner's tile copy contains "⚡" and "⏩" inside sentences ("instant power! ⚡ Say goodbye…", "WANNA LEASE FAST? ⏩ Our best deals…"). They are the owner's words, not icons. Not removed. Reported, not waived (Floor).
  - NOTE 58: 1,630 visible words; 448 words in one 900 px window around the FAQ and brand list. The legal paragraph is verbatim and full size. Round 1's FAIL 58 on the legal text now reports as a note because of `copy: verbatim`.
  - NOTE 19: "Say goodbye to" and the "No Scripts. No Nonsense." cadence are the owner's sentences; kept.
  - Fixed during the sweep: spacing token (24a), focus rings on posters and radio labels (26a), 1920 container cap (44d x3), dropdown links wrapping (49a, 49b), car renders covering block labels (73), tick-button side stripe (3), door measure (25), tabular phone figures (F6), weights cut to three (F19), a fallback-font warning (preload removed).
- Hero review, **in-thread** (Hallmark allows this only without subagents; prompt read by the lead): **fix.** 1) The composition is the current site's own (banner left, form right) with more on it; a model would not make this screen, but a reviewer who knows the live site would call it an amplification, not a new composition: *accepted*, the brief asks for more Ling, not a new layout, and noted as the main miss. 2) The three small posters sit at the fold and their bottom captions are cut at 1440 x 900: *partial*, they lead down by design. 3) The headline is a category line with a city: *accepted*, it is the owner's line.
- Finish review, **in-thread**: **fix.** About: Ling's lease deals shouted on paisley; remembered: the face in the car and outlined yellow prices. 1) Each door shows the tile's painted words and then a small head saying the same ("LING's ELECTRIC DEALS" / "Electric"): *unresolved*, it is the live site's own structure. 2) On a phone the term blocks are narrow and "5,000 miles per annum" breaks over four lines: *partial*. 3) The ⚡ renders blank in headless Chrome (no emoji font): environment, not page. Seen before: the FAQ and footer read like any site, which is the "goes quiet" rule. Carried: the idea reaches the twelve offers (blocks), the empty search reply, the ticker, the favicon and the closing phone number. Do not dilute: the wall and the outlined money.

## Task walk (Playwright, in-thread; `work/walk.js`)
Task: "Find a car I can lease for under £250 a month, and see what I'd pay up front."
- 390 touch: budget "Up to £250 a month", Get deals: "4 of 12 special offers match.": Skoda Kamiq £233, Skoda Kamiq £244, Volkswagen Polo £231, Kia Picanto £232, each with its initial payment in a blue block. Pass.
- Empty: Audi + under £250: "No special offers match that yet. Ring 0191 460 9444, or see every Audi deal." in a magenta block (`work/walk-390-empty.png`). Pass.
- Van search goes to the live van deals page; business to the live business page. Pass.
- Keyboard at 1440: skip link, logo, four menus, Your Account, Contact Us, phone, WhatsApp, four posters, car/van, personal/business (arrow keys), four selects, Get deals, Pause the shouting, offers. Rings present on every stop after the 26a fix. Escape closes menus. Pass.
- 320 wide, reduced motion, images blocked, 200 % text: scrollWidth 320 throughout; ticker static and wrapped under reduced motion; pause button sets the animation to paused. Pass.
- Get deals visible at 1280 x 800 (bottom 646 px) and at 390 x 844 (about 630 px). Pass.
- Touch targets under 24 px at 390: two, both inline links inside the result sentence (exempt). Pass after padding the header phone and the motorcomplete link.
- Console: 0 errors, 0 failed requests from file://.
- Weight at 390 @2x: about 670 KB for the first screen (paisley 312 KB, four slides at 800 w 252 KB, logo, CSS, HTML), inside the 700 KB target; but the whole first load is 1.16 MB because the hot paisley (397 KB) is a CSS background that loads eagerly. Miss.
- Not done: real screen reader, real phone, real visitors.

## The four checks
1. **True** (self-review): every price, term, derivative, make, link, phone, address and legal line traces to `before/before-text.txt`, `raw/home.html` (FAQ answers from the page's own JSON-LD) and `raw/links.txt`. The slide £280 and the card £267 for two different Mazda 6E deals are both carried. Generated pictures are illustrative and listed. Alt text describes "a face" without naming Ling. Pass.
2. **Particular**: not run, packet ready.
3. **Decided** (self-review): largest choice: all four of the owner's slides at once on the paisley under an outlined shouting headline. Missing from a typical page: the carousel, any review badge, a lifestyle photo. Pass, self-review.
4. **Deep** (self-review): the empty search reply carries the voice, the phone and the magenta block; the favicon carries the three tall blocks. Pass, self-review.
5. **Character check**: not run, packet ready (`readback/pair-*`, key in `readback/pair-key.txt`).

## Human pass (marks added after the build was clean)
1. Optical: the headline's second line "FROM NEWCASTLE" hung 1.4 em in from the first, by hand.
2. Motion with a reason: the shout ticker, the owner's own slide captions running like lyrics, with a "Pause the shouting" button; everything else still.
3. Small pleasure in an ordinary place: the favicon is the three tall term blocks; the empty-search reply sits in a magenta term block with the phone number.
4. A line only this subject could have written: the ticker is entirely the owner's shouts ("INSANE DEAL! METALLIC CRYSTAL WHITE PEARL!", "SOLID ANTIDOTE WHITE! FACTORY ORDER").
5. Deliberate imperfection: posters and offer cards hang at alternating tilts, the in-stock sticker at minus four degrees, the closing phone number at minus 1.5; and "LING's" / "LINGsCARS" keep the owner's small s inside the shouting caps.
