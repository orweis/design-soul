# Review: Open Policy Agent home, round 2

Unofficial concept, built from the live site as captured 9 and 10 December 2026. No subagents in this session: every check below that needs a fresh reader was not run and is packed in `readback/`.

## Lead's five-second read (self-review, written from `../after2/after2-desktop-fold.png` before rereading intent.md)

A dark dusk scene: flat grey mountains split light and dark, a wooden longhouse with every window lit, shields on its wall. A big horned helmet in the sky top left, "Open Policy Agent" in a sturdy serif, one sentence saying it is a policy engine, an amber "Play with Rego" button. It reads as an open-source project with a home and a mascot-like emblem, not a vendor. I would remember the lit house under the split mountains. What it does not show in five seconds: any code, or that big companies use it.

Beside the old first screen (white, a grey centred sentence, a code block, a KubeCon card and a logo strip) and round 1's (grey field, serif headline, three code panels): a stranger would remember this one. The old one shows more proof per square inch; this one has a place and a temperature.

## Checks

| Check | Result |
| --- | --- |
| True | **Pass (self-review).** Every line of copy is the owner's except: "Read the docs" (button made from the nav word "Docs"), the 404 line, the visually hidden headings "Why OPA" and "Community", and the alt texts. Code, inputs and outputs are decoded from the site's own Playground links and match the printed outputs; nothing trimmed, comments kept. Logos and CNCF marks as served. The three scenes are generated and labelled "Illustration:" in their alt text; they show no product, person, customer or number. |
| Decided (self-review) | Largest choice: the first screen is a scene in the mark's own construction with the mark at about 250 px and no code. Absent from a typical page of the category: a decision panel, a slogan, a demo button, feature cards. |
| Deep (self-review) | Ordinary places named in advance: the footer (the helmet hangs over the seam between the hall and the footer, on the night colour) and the 404 (the helmet on night, "Nothing at this address. The docs and the Playground are where they always were."). Both carry it. Tab underline carries the split. |
| Particular (blind reader) | **Not run, packet ready** (`readback/`). |
| Character check | **Not run, packet ready** (`readback/pair-*`, key in `work/pair-key.txt`). |
| Blind judge for the sketches | Not run. The six sketch images are in `directions/A|B|C/`, unmasked (each shows the name). |
| Task walk | **Pass with notes (scripted Playwright, not a person; `work/walk2.js`, `work/walk2.txt`).** Keyboard order: skip link, survey link, close, wordmark, nav, both hero actions, then code blocks (focusable for scrolling); focus ring amber on night, ink on paper and on the light input panel. Tabs: arrow keys, Home, End move selection and panel. Survey bar closes. No console errors or failed local requests. 320 and 390: no horizontal scroll; headline, sentence and primary action above 844 px (primary bottom at 610 and 568). 1280x800: primary bottom 737. Mobile menu opens. No JS: all four examples stacked with their own headings, tablist hidden, nav links shown. Reduced motion: output visible, no transition. 200% text: no horizontal scroll at 1440; nav wraps to two lines and the hero runs below the fold. Images blocked: night ground holds, text readable; the mark shows its alt text "The OPA helmet". |
| Builder | **Hallmark 2.0.0, custom route.** `sloplint --render`: 0 FAIL, 0 WARN, 5 WAIVED (23 via posture full-palette, 26b, 49b x3, 59), 1 DISMISSED (F4), 5 NOTE (58 x3 and 19 reported as notes because of `copy: verbatim`). Dismissals in the stamp: 58 (code is a picture of the product), 80 (generated raster scenes extending the mark). Hallmark's hero and finish reviews need a fresh context; not run (no subagents). |

## Overrides of the builder (rule 9)

- 58 words per screen and 450 per page: the owner's examples and paragraphs are kept whole (812 visible words). `copy: verbatim` in the stamp, 58 dismissed for code.
- Hero sentence of 19 words against the 12-word limit: the owner's sentence, verbatim.
- 19 "streamlines" flagged as a buzzword: owner's word, kept.
- 80 drawn illustration: the character ledger asks for the helmet's world to be extended; outranks the builder's refusal of illustration.

## Human pass (marks added after the build was clean)

1. Optical, against the grid: the footer helmet hangs half over the bottom edge of the hall scene, so the house's inside and the foundation line join (59 waived for it). The hero headline is hung 0.04em left so the "O" sits optically on the margin.
2. Motion with a reason: in the examples, the Output block arrives 160 ms after the policy when the section enters view and on each tab change: input and policy first, then the decision, the order OPA works in. Still everywhere else; none under reduced motion.
3. A small pleasure in an ordinary place: the 404 is the helmet on the night sky with a plain maintainer's line; the favicon is the mark; text selection is amber.
4. A line only this subject could have written: "Run your first Rego policy!" lifted from the comment in the owner's hero snippet to the head of the section that holds that snippet.
5. A deliberate asymmetry: the standing stones scene bleeds off the right edge of the page while the three paragraphs keep the grid; the first policy's split is 5 to 7, not half and half, unlike the mark.

## Findings sorted

1. Facts: none broken.
2. Tasks: none blocked. At 200% text the hero is taller than the screen (expected).
3. Read-back: pending (packet).
4. Craft, by location:
   - Hero: the mark sits in the sky as a separate object rather than inside the scene; it reads as an emblem over the landscape, which is the intent, but a person may read it as a sticker. Not fixed; would need a scene composed around it.
   - Hero, desktop: nav text over the snow peak needed a top scrim (fixed).
   - Footer CNCF line broke into flex items (fixed). Footer helmet was hidden under the hall (fixed).
   - Images blocked: scene alt text painted over the nav (fixed: alt hidden visually, kept for readers).
   - Hall scene: the hearth is drawn on the table, a generator's oddity; at the crop used it sits behind the middle door card.

## Restraint, considered

Round 1's restraint was not enough: it kept every fact and lost the temperature (grey on grey, the mark at 32 px, no picture, code trimmed). The reviewer called it drab. Restraint is not the answer for OPA; the short list round 1 should have applied is the one this build follows: restore the code, give the helmet scale, keep the warm notices, and add a picture of equal force to replace the clip-art.
