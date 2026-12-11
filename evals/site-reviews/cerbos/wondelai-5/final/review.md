# Cerbos home page: fresh-eyes review (wondelai-5, final)

Frames below are the 8 frames of `strip.png`. The old page in `before/` has 13 frames.

## 1. The idea
Login tells you who someone is, and Cerbos decides what they may do. The page proves it with one worked case: an AI support bot acting for Alice tries to approve invoice #4471 and gets **DENY**. This is an idea, not just a style.

## 2. Reach
- **The idea is at work in:** 1 (headline plus the DENY check card), 2 ("Your IdP knows who logged in…"), 3 (the policy YAML, with the matching `ai_agent` deny rule highlighted at lines 12–14), 4 (people / services / AI agents, with the third lit), 5 (the audit log replays the same support-bot / #4471 deny), and 8 ("the permission nobody meant to give").
- **Could be lifted onto any other site:** 6 (three testimonials and a $264k stat card) and 7 ("Start in the open. Leave whenever you like." with a three-cell pricing box). Any SaaS page has these two frames.

## 3. Figure
- **Squint, first screen:** the two-line headline is the one figure. The dark DENY card is a close second, so there are almost two figures. They are just held apart by size and position (the headline is wide on top, the card a block on the lower right).
- **Frame 2:** one figure, the left headline.
- **Frame 3:** one figure, the code card.
- **Frame 4:** one figure, "AI agents" on its yellow bar. The greyed "People" and "Services" give way to it. This is good.
- **Frame 5:** two of equal weight, the headline and the log table. The dark ground binds them, so it holds.
- **Frame 6:** one figure, the big Rob Crowe quote. Below it is a row of three small things of equal weight.
- **Frame 7:** the headline, then a boxed row of three equals.
- **Frame 8:** one figure, the closing headline. The mascot supports it.

## 4. Emptiness
- **First screen:** the empty space is one clear shape. It is the cream field under the CTAs in the left column, running down past the card and opening to the right of "Login decides who." The step-indent of line 2 makes that space on purpose.
- **Quiet frames:** frame 2 is allowed to be quiet: a big headline, three ruled items and a lot of air.
- **Gaps that frame nothing:** none that read as a failed load. The longest are the ~200 px under the log table in frame 5 and the gap before the yellow band. Both read as pauses.

## 5. Grouping
- **Boxes doing distance's work:**
  - The $264k "customer story" in frame 6 sits in a tinted box. The two quotes beside it are not boxed, so the box only says "I am different", which a distinct type size would say better.
  - The three-cell pricing outline in frame 7 boxes three short statements that distance would separate fine.
  - Full-width hairlines between every section (frames 2, 3, 4, 6, 7) repeat what the section padding already does.
- **Rows that are not real equals:**
  - In frame 7, "Free" and "$0" say the same thing twice, so the row is really two items dressed as three.
  - In frame 6, a quote, a quote and a dollar case study are given equal columns.
- **Worst frame for left edges:** frame 6 has 5:
  - the hanging quote mark at ~107
  - the text at 128
  - the second quote at 536
  - the card at 944
  - the card text at 968

  Frame 1 has 4 (128, the line-2 indent at ~245, the card at 659, the card text at 691). The indent there is deliberate.

## 6. Tempo
- **Movement:** the strip moves, but only once.
- **Frames 1–4** are cream: headline left, panel or list right, repeated.
- **The turn** is frame 5, where the page goes dark for the audit log.
- **The peak** is shared between frame 1's DENY and frame 4's "AI agents" bar.
- **Interchangeable frames:**
  - Frames 2 and 3 have the same shape (big headline, ruled or numbered list, panel) and could swap places.
  - Frames 6 and 7 are both cream "proof and terms" frames that sag before the yellow finale.

## 7. The ending
Frame 8 against frame 1: the close is a full-bleed yellow band with a three-line headline at hero weight and the mascot. It answers the opening at the same weight, not as a small note. It answers the *theme* (agents, permissions), but not the *case*. The support bot and invoice #4471, carried through frames 1, 3 and 5, are dropped at the moment they could pay off.

## 8. Pictures
- **Is the thing shown?** No. The hero card is captioned "Illustration of a Cerbos check. Not a product screenshot." The code panel says "Example for illustration." The audit table is a drawn mock. Cerbos Hub, the product people pay for, is never shown.
- **One hand?** Yes. The made pictures (check card, YAML panel, log table) are by one hand: same dark ground, mono type, and allow-green / deny-orange.
- **Particular or sticker?** Each shows something particular. Nothing is a sticker. The mascot is the brand's own mark.
- **Text on busy pictures:** none.
- **Generated-image faults:** none.

## 9. The mark of a person
- Line 12 of `policies/invoice.yaml`, `# agents never approve payments`, is the same rule named in the hero card and in audit row 09:14:07.
- The `for alice` delegation tag on the principal.
- "OpenID AuthZEN. Cerbos' CPO co-chairs the working group."

Only someone who knows authorization would think to show delegated agent identity and a decision log tied to a policy version.

## 10. Faults
- **Phone header:** it is one row, but it holds only the logo and "Book a demo". There is no menu, so Product, Use cases, Docs and Pricing cannot be reached from the phone header.
- **Phone first screen:** the headline and paragraph fill it. The DENY card starts at the very bottom edge, so the page's best picture is below the first screen.
- **Notes for the maker, not the visitor:**
  - "Illustration of a Cerbos check. Not a product screenshot." under the hero.
  - "Example for illustration." under the code.
  - "Unofficial design concept. Not affiliated with Cerbos." in the footer.
- **Audit badge line in frame 5:** it wraps with a leading "·" at the start of line 2 ("· PCI DSS").
- **Pricing labels in frame 7:** "Free / $0 / Exit" are set in a muddy olive-grey that looks disabled.
- **Clipping and collisions:** none seen.

## 11. Seen before
Yes. The page is built from:
- a warm cream ground
- a heavy, tightly tracked grotesque headline
- mono uppercase eyebrows with a short rule
- a dark rounded code card with a soft drop shadow
- a highlighter bar under one key word
- a full-bleed accent CTA band

This is the 2024–26 developer-tool template, close to what WorkOS-, Resend- and Clerk-style sites and many YC devtool launches use. The step-indented two-line hero and the single carried example lift it above the template, but the type and surface are this year's.

## 12. Against the old page
**What the old page had that this one lost:**
- the mascot in the hero (here it only appears at the end)
- a real product UI (the Audit Logs panel)
- the product architecture by name: Hub, Synapse, PDP, PEP SDK
- the integrations wall by category (data, AI infra, SDKs, IdPs)
- compliance badges and awards
- the Cerbos vs generic-policy-engine comparison
- faces on testimonials
- a full footer sitemap and a working phone menu

**Would a regular visitor know where they are?** Yes, from the yellow, the logo and the mascot, though the type and layout are entirely new.

**Which looks like one person cared:** the new one, by a distance. The old page is a 13-frame stack of centred headline-plus-cards, and it opens under a cookie banner.

**Which would you remember tomorrow:** the new one, for "Cerbos decides *what*." and the orange DENY.

## Three changes, in order of effect
1. **Show the real product.** Replace the drawn audit table in frame 5 with a crop of the actual Cerbos Hub decision-log screen (the old page already had one). Choose rows that include the support-bot / #4471 deny, and delete the "Not a product screenshot" and "Example for illustration" captions.
2. **Fix the phone.** Give the phone header a menu that reaches Product, Use cases, Docs and Pricing. On the phone, move the DENY card directly under the headline, before the paragraph.
3. **Merge frames 6 and 7.** Make them one quieter proof frame:
   - Keep the big quote.
   - Set the two short quotes and the 4G Capital number as one unboxed row, held apart by distance and the number's type size.
   - Collapse "Free / $0 / Exit" into two plain statements without the outline: open source under Apache-2.0, and free Hub up to 100 principals with no card, leave any time.
   - Then end on the yellow band with the support-bot line from the log ("support-bot (for alice) approve invoice #4471 → DENY") set above the headline, so the last frame answers the first case and not just its theme.

## One thing to protect
The single worked example: support-bot acting for Alice, invoice #4471, "agents never approve payments". It runs from the hero card to the highlighted YAML lines to the audit row. It is what makes this page Cerbos's and nobody else's.

## One word
**composed**: the idea, the empty space and the sequence are all present, with a soft middle-to-late stretch.

## Scores (1–10)

| Area | Score |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 7 |
| Use of empty space | 7 |
| Grouping | 6 |
| Tempo | 6 |
| Ending | 7 |
| Pictures | 5 |
| Finish | 6 |
| Overall | 7 |

**Old vs new:** the new page is **better** than the old one. Not much better: it lost the real product shot, the product names and the phone menu.
