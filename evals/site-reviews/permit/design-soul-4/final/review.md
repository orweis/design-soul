# Review: Permit.io home page, redesign (design-soul-4 / final)

## 1. The idea
Every request is one question, "can this identity perform this action on this resource, right now?". The page follows one agent acting for one person (Dana's invoice-assistant, invoice 8841 allowed, invoice 8842 denied) from the code, through the five steps and the four gates, to a two-line decision log at the end. That is a real idea, not just a style. But it lives in the text and the monospace records. The first screen itself shows a style: a split hero with a mascot photo.

## 2. Reach
The idea is visibly at work in frames 1 (only the small question line at the bottom left), 3 (the hand-written if/else against `permit.check`), 4 (Identity → Request → PDP → Decision → Audit, plus the ALLOW record), 6–7 (four gates, each asking its own "May this…?" with allow/deny lines), 10 (the DENY record, the orange rule and "Denied at the gateway, with the reason"), 11 (the `may:` lines under each team) and 13 (the question again, ALLOW, and the decision log of the page's two examples).
These frames could be lifted onto any other site unchanged: 2 (logo wall plus a trust checklist), 5 (product screenshot with a caption), 8 and the top of 9 (two 2×2 feature grids), and 12 (benchmark numbers and a testimonial).

## 3. Figure
In the squint, the one figure of the first screen is the dog's face in the right half. The headline is a close second, so there are two figures, not one, and the picture wins.
- 2: none. The logo grid and the checklist weigh the same.
- 3: one, the purple `permit.check` block.
- 4: one, the five-step row with its lit middle segment. The ALLOW record below it is secondary.
- 5: one, the policy editor screenshot.
- 6: one, the headline "One agent action, four enforcement points".
- 7: several of equal weight (the three question rows).
- 8: one, the magnifier dog.
- 9: one, "A prompt injection that slips past one check still meets the next". The feature grid above it is filler.
- 10: one, the orange "Denied" headline on the orange rule. This is the strongest frame.
- 11: none. It is two lists of equal weight.
- 12: one, "5.6ms".
- 13: one, "Never build permissions again", with the golden dog as a twin.

## 4. Emptiness
On the first screen the empty space is the left column's lower third, between "See how" and the question line. It is one shape, but it reads as leftover, because the question line hangs at its bottom like a caption that slid down.
Frame 9 is allowed to be quiet: one sentence in the right column and nothing on the left. It works as a breath before the DENY.
The large gaps that frame nothing are elsewhere:
- The left column of frames 8 (below the picture), 9, 10 (top half) and 11 is empty for about four screens. It stops reading as rhythm and starts reading as a two-column grid with one column that never loaded.
- The navy band between frames 10 and 11 is a slab of colour with nothing in it.

## 5. Grouping
- Frames 6–7, the four gates: each row's explanation ("Identify the agent, bind human delegation…") sits below the rule, so it reads as the top of the next row. The rules are cutting the groups in the wrong place. Distance alone, with the description tight under its question, would group them correctly.
- Frame 2: a band holds a 4×4 logo grid with a lone OEC on its fourth row. Cisco and Intel set beside RiskSmart and WingWork are not equals. Split them, or cut the grid to the strongest eight.
- Frames 3, 8 and 9 use the same 2×2 grid of small bold title plus grey text three times. These are not equal rows: "Checks in code" is the whole argument of the section, and "Missing models" is a footnote.
- Frame 11: the "Watch the decisions" list is stacked under the four teams as if it were a fifth team.
- The worst frame for left edges is 3: x=53, 437 (the caption), about 456 (the code inside the block), 685 (the second column of the grid), and the left edge of the grid itself. That is four or five edges.

## 6. Tempo
The strip moves.
- Frames 2–5 are a light lavender stretch: the argument.
- The turn is frame 6, where the page drops into dark navy and becomes about agents and gates.
- The peak is frame 10, the DENY record and the orange rule. It is the only time the second colour is spent, and it lands.
- After the peak, 11 and 12 go slack. They are lists and numbers, and the left column is empty again.
- 13 recovers.
- The interchangeable run is 8–9 (two feature grids with headlines, either order). Frame 3's lower grid also belongs to that family.

## 7. The ending
Frame 13 against frame 1: it answers the first frame at the same weight. It repeats the hero's question, stamps ALLOW and gives a big closing headline. The dog bookends the page, facing away now. Below sits the decision log listing exactly the page's two cases. That log is the best ending device on the page, but it is set at caption size in the footer band, so the answer arrives as a small note above the footer. Give it the weight of the headline beside it.

## 8. Pictures
The thing itself is shown once: the policy editor screenshot in frame 5, with a caption that reads the checkboxes ("read and update stay unticked"). That is good. The monospace ALLOW and DENY records are also, in effect, pictures of the product's output.
The made pictures are not by one hand:
- The hero is a photoreal Akita on a sunset coast.
- Frame 8 is a neon-lab render with a magnifying glass and a hologram "IDENTITY CARD" with a fingerprint.
- Frame 13 is a golden sci-fi city with flying ships.
That is three moods and three lighting schemes. All three are stickers of the mascot. Only the magnifier tries to show something particular ("inspect identity"), and it does so literally. Look for generated faults in the hologram: stray letters at the "ID" edge, and a fingerprint card that floats without a frame. No text sits on a busy picture anywhere, which is a big gain over the old page. The purple progress bar under the hero picture reads as a loading bar.

## 9. The mark of a person
The ALLOW reason: "dana is finance-approver on example-co; amount 4,200 is under her 10,000 limit". It is paired with the DENY reason: "approve is outside the intent dana delegated". Only someone who knows authorization would make the deny about delegated intent, not about identity. "One 2 CPU pod, measured October 2026" under the benchmarks is the same kind of care.

## 10. Faults
- Frames 6–7: the gate descriptions sit on the wrong side of their rules (see 5).
- Frame 2: the orphaned OEC logo.
- Hero: the question line is stranded at the bottom of the left column, far from the headline it belongs to.
- The hero picture's purple progress bar reads as "still loading".
- "(below)" in `approve invoice:8842: deny, outside delegated intent (below)` is the maker pointing at their own layout.
- "Decision log for this page's two examples" is close to that too, though it mostly earns its place.
- Phone:
  - The header is one row: logo, Book a demo, Menu. The main links sit behind Menu, which is reachable.
  - The first screen is mostly the dog. The headline starts below its middle, and "Start building" is near the bottom edge, so what the page is about is only just on the first screen.
  - "Talk with our engineers" is indented a few pixels from the button's left edge and floats in a large gap.
  - The question line falls off the bottom.

## 11. Seen before
The 50/50 split hero, with a headline on a dark field and a full-bleed photo on the right, is this year's SaaS template. So is a geometric grotesk at heavy weight with a single violet accent. The lavender-to-navy section switch and the giant "5.6ms" stat with smaller stats beside it are both Vercel and Stripe moves. What is not template is the allow/deny thread and the record format, and that is where the page is its own.

## 12. Against the old page
**What the old page lost:**
- The immersive world of the hero: castle, factory, ships, the dog as a giant guardian. It was busy and the text sat on the picture, but it was unmistakable.
- The colourful, slightly mad energy of its illustrations.
- The interactive-looking "Banker / Loan" policy toggle.
- The PAM / IGA / Zero Trust layer picture, which placed the product in a stack.

**Would a regular visitor know where they are:** yes. The nav, the banner, the headline, the mascot with its purple collar and check tag, and the violet are all kept.

**Which looks more cared for:** the new one. Text is off the pictures, the boxes and glows are gone, there is one running example, and the orange is held back for the denial.

**Which you would remember tomorrow:** the old one's hero picture, but the new one's argument. On balance the new page is the better page.

## Three changes, in order of effect
1. **Put the answer on the first screen.** Fill the empty lower half of the hero's left column with the frame-4 ALLOW record (subject dana's invoice-assistant, approve invoice:8841, the reason line), sitting directly under the question it answers. Move the question up to join the subhead. The idea then reads in frame 1, not first in frame 4, and the dog stops being the only figure.
2. **Merge frames 8 and 9 into one delegation chain drawn in the record motif.** Replace the two 2×2 feature grids with one line: Dana → invoice-assistant (delegated "summarize invoices") → MCP gateway → API → app → DB. Let it run straight into the frame-10 DENY. Drop the magnifier picture, and redraw the ending dog in the hero photo's light so that the two remaining pictures are by one hand. The Software Factory section keeps its own heading and CTAs inside that chain as the "fleet" case.
3. **Regroup the four gates (frames 6–7) and fill the empty left column.** Set each description tight under its own question, above its rule. Use the empty left column to draw one vertical path through the four gates, with 8841 passing all four and 8842 stopping, in orange, at the MCP gateway. Frames 6 and 7 then show the "four enforcement points" claim instead of listing it, and the left column stops reading as unloaded from 8 to 11.

## One thing to protect
The running example: Dana's invoice-assistant, invoice 8841 allowed with its reason and 8842 denied for being outside delegated intent, closing in the two-line decision log. Every revision should strengthen that thread, never thin it.

## One word
**composed** (with a slack middle: frames 8, 9 and 11 still stack)

## Scores
| | |
|---|---|
| Idea | 7 |
| Reach of the idea | 6 |
| Use of empty space | 6 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 8 |
| Pictures | 5 |
| Finish | 7 |
| **Overall** | **7** |

**Old vs new:** the new page is **better** than the old one.
