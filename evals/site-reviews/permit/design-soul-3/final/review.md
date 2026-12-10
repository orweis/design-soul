# Review: Permit.io home page, proposed redesign (design-soul-3, final)

Looked at: fold, full page (cut into seven pieces), phone first screen, squint, strip (9 frames). The same for the current page in `before/` (strip of 13 frames).

## 1. The idea

Covering frame 1: the page is written as an authorization decision. Every section is a subject / action / resource record that ends in a verdict stamp (ALLOW, HOLD, ASKING, DENY), and the opening question (marked PENDING in the hero) is answered ALLOW in the closing frame. This is an idea, not only a style: the page is a permission check with you as the subject.

## 2. Reach

The idea is visibly at work in frames 1 (the PENDING record), 2 lower half (the `permit.check()` call and the decision record with an ALLOW stamp), 4 (the latency figure set out as a record: "decided in 5.6 ms"), 5 (four doors, three ALLOW and one dashed ASKING), 6 (the DENY that answers ASKING), 7 (HOLD / ALLOW rows), and 8 (the hero record repeated, now ALLOW).

Content that could go on any site: the logo row in frame 2 (top), and frame 3's role table, which uses a subject / may / because heading but has no verdict and reads as an ordinary feature table. The Banker editor card beside it is a lifted UI fragment. Frame 9 (footer) is generic, as footers are.

## 3. Figure

Squint, first screen: the dog photograph is the one figure. The headline is a strong second, and the two roughly balance across the split, so the screen reads as two halves, not as one figure with a caption.

Later frames:
- 2: several of equal weight (logo row, headline, two code columns). No single figure.
- 3: the role table dominates; the editor card is a weak second. Fair.
- 4: one thing, the 5.6 ms. Good.
- 5: none. Four equal doors and a headline; the dashed fourth door is too small to lead.
- 6: one thing, DENY. The strongest frame on the page.
- 7: the headline, weakly. The HOLD/ALLOW rows are small.
- 8: the headline "Never build permissions again." One thing.

## 4. Emptiness

First screen: the empty space is one shape, the band between the headline/buttons column (ends ~x=620) and the photograph (starts x=859), plus a margin under the buttons. It is clean, but it is a gutter rather than a chosen shape.

Quiet frames: frame 4 (one number, a short record) and frame 8 are allowed to be quiet, and both earn it.

Gaps that frame nothing: the ~200px band after the logo row in frame 2 before "Authentication says who"; the entire right half of the heading in frames 2, 3 and 7 (headline at left, nothing to the right, for 300-400px of height); the left half of frame 4 under "Decided beside your service" (the record starts at x=512 and leaves a 450px empty column); the right half of the dark band in frame 5 above the doors. Frame 5's right half is the worst: on a dark field it reads as an image that did not load.

## 5. Grouping

Rules are doing distance's work in several places: a full-width rule above the logo row, a rule over each code column in frame 2, a second rule between the call and its record, a rule over the 5.6 ms, a rule over each of the four doors, and a heavy rule above each hero/closing record. The thin rules over the four doors could be removed; the gap already groups them. The DENY frame's heavy rule is right; most others are habit.

Unequal equals: in frame 5 the four doors are set as equals, but door 4 is the one that matters (it becomes the DENY). In frame 3 "AI agent" is the only row that is the page's subject; it sits fifth as one of five equal rows. In frame 2's logo grid, Cisco, Intel and Palo Alto sit at the same weight as much smaller names, which is fine and honest.

Worst frame for left edges: frame 7, with five (64 heading and body, 512 rows, 956 stamps, 1076 notes, plus the link back at 512). Frame 3 has five as well (64, 232, 666, 1046, 1063 for the card's contents). Frame 4 has three (64 headline, 512 labels, 704 values) with the headline not aligned to anything below it.

## 6. Tempo

The strip moves. The turn is frame 5, where the field goes dark and the caller becomes an agent. The peak is frame 6, DENY on red-orange, full width, the largest letters on the page. Frame 7 steps down, frame 8 resolves. Frames 2 and 3 are interchangeable in rhythm: light field, left headline, two-column body, a second thing on the right. Frame 7 repeats that pattern a third time. The shape is light, light, light, quiet, dark, loud, light, light: a real arc with a slow, samey first third.

## 7. The ending

Frame 1 and frame 8 side by side: the same record (subject you / action stop rebuilding / resource permissions), the same width, PENDING replaced by ALLOW with the reason (Community plan free, 1,000 MAU, 20 tenants). It answers the first frame directly and at nearly the same weight; the headline "Never build permissions again." is as large as the hero's. This is the best-made ending I have seen in this set of pages. It loses some weight only because the photograph is gone, so the closing screen is half empty on the right.

## 8. Pictures

The thing itself is shown, in the sense that matters for this product: the check call, a decision record, the policy editor (Banker / Loan with View, Approve, Decline, Archive) and real latency figures with a method link. Those are particular.

The one made picture is the Akita in a purple collar with a check-mark tag, on a mountain at sunset. It is the brand's mascot and it carries over from the old page, but here it is a sticker: it shows nothing about authorization, it sits beside the argument instead of in it, and it appears once and never returns. It has the look of a generated image (over-saturated sky, smooth fur, a landscape with no relation to anything), and it is a second style next to the page's dry, typewritten records. No text sits on it, which is a gain over the old page. No visible stray letters or warping in the dog itself.

The Banker editor card in frame 3 is drawn with a tan/brown border and beige pill that appear nowhere else: a second hand in a small way.

## 9. The mark of a person

Frame 6's reason line: "dana delegated 'approve invoices'. Reading salaries is not that job." That, with the same agent:invoice-assistant and the same dana carried from frame 2 through frame 5 to the DENY, is the work of someone who understands delegated agent permissions. Also frame 4's "three-hop ReBAC 11.3 ms, P99" and "one 2 CPU pod, server-side, October 2026 (method)": only someone who has been asked about benchmark honesty would set the measurement conditions under the number.

## 10. Faults

- Phone: the header is one row (logo and Get started), but there is no menu button. Products, Solutions, Developers, Resources, Trust, Pricing and GitHub cannot be reached from the phone's first screen. The old page had a menu.
- Phone first screen: it does say what the page is about (headline and subline), good. The dog is pushed below the fold and cropped at the chin.
- Frame 2: the code example's last lines (`if (req.agent && ...`, `return ???;`) are highlighted with a grey band that is clipped at the crop of the column; check that it is not cut off at narrower widths.
- Maker's notes to themselves, read as such by a visitor: "Example decision, as shown on permit.io." and "The policy editor, as shown on permit.io." (this is permit.io, so the attribution is a note from the person who copied it); "(from the Permit docs)" in the check-call caption; "A drawing, not a customer's code."; "(an example)" and "(example)" repeated on the door and caller lines. One "example" label is honest; four is the maker hedging.
- "PENDING / Answered at the bottom of this page." explains the device instead of letting it work. It is close to a note to the reader about the design.
- Footer: "Unofficial design concept. Not affiliated with Permit.io" is right for a concept and should be removed if shipped.
- Frame 4: "OPAL: 5.5k GitHub stars, December 2026" dates a star count to the current month; it will go stale on the page.

## 11. Seen before

The shape is familiar: big tight grotesk headline at left, image bleeding to the right edge, a monospace record as texture, ink-on-off-white with one dark band and one loud colour block. That is the current "developer tool as typeset document" look (Linear's and Vercel's documentation-styled marketing pages, Stripe Press-adjacent sites, many 2025-26 infra start-ups). The DENY block on orange is the one move that is not the template. The verdict-stamp system as a through-line is particular to this product.

## 12. Against the old page

What was lost: the old page was a world. The Akita appeared again and again (in a burning server room, at a desk with goggles, in front of a gateway) and those pictures, for all their generated sheen, made the page unmistakably Permit's. The new page keeps the dog once and drops the world. Also lost: the GitHub star badge in the header, the dark theme the brand is known for, the phone menu, and some breadth (the old page covered delegation, IdP integration, monitoring, the control/data/enforcement stack; the new one folds these into fewer sections).

Would a regular visitor know where they are: yes, from the dog, the logo and the headline, which is the old headline nearly word for word. They would think the site had been redone in a lighter, more serious register.

Which looks more like one person cared: the new page. The old page is thirteen frames of the same dark card grid with a generated picture beside each, and three button rows repeated (Start building / Book a demo / Talk with our engineers) after almost every section. The new one has an argument that runs from PENDING to ALLOW. Which would I remember tomorrow: the new page's DENY frame, and the old page's dog in a medieval harbour. The old page is more memorable as a picture; the new page is more memorable as a page.

## Three changes, in order of effect

1. **Make the photograph part of the decision.** Either remove it from the hero and let the PENDING record be the first screen's figure (headline at left, record set large at right), or keep the dog but bring it back at the ending beside the ALLOW record, so the picture closes as well as opens. Do not commission new art; the existing Akita is enough if it is used twice with intent.
2. **Turn frame 3's role table into decisions.** Give each row a verdict stamp in the same style as frames 5-7 (developer, ALLOW, in a pull request; AI agent, ALLOW, only within what dana delegated), move the AI agent row to the top or set it apart, and draw the Banker card in the page's own ink and violet, not tan. Then merge the dead right-half space of frames 2, 3 and 7 by setting each headline across the full measure or pulling the second column up beside it.
3. **Fill the dark band's empty half and fix the phone.** In frame 5, set the four doors as a single horizontal path with door 4 visibly larger and dashed, so the path leads into the DENY; delete the thin rules over each door. Add a menu button to the phone header so the seven main links are reachable. Strip the "as shown on permit.io", "(from the Permit docs)" and repeated "(example)" notes down to one honest "Example" label on the decision record.

## One thing to protect

The PENDING-to-ALLOW frame pair and the DENY frame between them: one record, one subject (dana's invoice assistant) carried through, verdict stamps in one style. Any revision must keep the same names and the same stamp system from first frame to last.

## One word

**composed**

## Scores

| | |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 7 |
| Use of empty space | 5 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 8 |
| Pictures | 4 |
| Finish | 6 |
| Overall | 7 |

## Old page versus new

**Better.** The new page has an argument and an ending, a real turn and peak, and drops the old page's repeated card grids and button rows. It loses the mascot world, the phone menu and some memorability as an image, which keeps it from "much better".
