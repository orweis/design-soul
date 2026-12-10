# Round 1: Permit.io home page redesign (screenshots only)

## Answers

**1. The idea.** With frame 1 covered, the page is an authorization decision written out: subject, action and resource, a stamp (PENDING, ALLOW, HOLD, ASKING, DENY), and a reason, set in mono on ruled sheets. The hero record about the visitor ("subject: you / action: stop rebuilding") stays PENDING until the end of the page. That is an idea, not just a style.

**2. Reach.** You can see the idea working in frames 1 (PENDING record), 3 (the if-chain ending in `return ???`), 4 (the ALLOW record for dana), 5 (the five-row policy table), 7 (four doors: ALLOW, ALLOW, ALLOW, ASKING), 8 (DENY), 9 (the HOLD table) and 11 (the record answered ALLOW). The content in frame 2 (the logo band), the top of frame 6 (the 5.6 ms stat with a three-item checklist beside it), frame 10 (the gate picture) and frame 12 (the footer) could go onto any SaaS site unchanged. Frame 6's benchmark is the most generic thing on the page, because it never shows itself as a decision.

**3. Figure.** In the squint the dog photo and the three-line headline are two masses of nearly equal weight, and the dog wins slightly because it is the only dark block. Later frames: 2 has none (logos and a lone headline). 3 has one, the code block. 4 is split between its headline and the decision record. 5 has one, the table. 6 has one, the 5.6. 7 has several equal things (four doors in a row, and the prompt-injection line floats). 8 has one, DENY. 9 has one, the HOLD table. 10 has one, the picture. 11 is split between the headline and the record. 12 has none.

**4. Emptiness.** On the first screen the empty space is scattered: a vertical gutter between the text column and the photo, a strip under the CTAs, and a band above the headline. None of it forms one shape. The photo also stops short of the bottom of the fold, so the light gap under it reads as leftover space. Frame 10 is allowed to be quiet, though it achieves that with a picture rather than space. The dark band in frames 6 and 7 has two large holes (under the doors and under the prompt-injection line). They look like gaps rather than rests.

**5. Grouping.** The same heavy 2px top rule opens almost every block: the hero record, the code block, the decision record, the policy table, the 5.6 sidebar, the doors, DENY, the HOLD table and the closing record. It has become a tic rather than a signal. In frame 5 the five ALLOW stamps are equal and carry no information, since every row says yes. In frame 9 the five HOLD rows repeat "until an approver says yes" word for word, so merge, deploy, touch secrets, read production data and publish are drawn as equals when they are not equally dangerous. The worst frame is 9, with five left edges: 42 (heading), 266 (table and link), 514 (stamps), 594 (reasons) and 640 (aside). Frames 3 and 4 also jump between 42 and 266 for no visible reason.

**6. Tempo.** Frames 1 to 5 do not move: each is a headline at the left, a lede, then a ruled mono block, all on the same pale ground. Frames 3, 4 and 5 could be swapped with each other. The turn is frame 6, with the drop to the dark ground and "Now the caller is an agent." The peak is frame 8, the full red DENY. After the peak the page relaxes well (frame 9 light, frame 10 picture, frame 11 answer). All the motion is in the second half.

**7. The ending.** Yes, the last frame answers the first, literally: the same record, PENDING becomes ALLOW, and the reason is the free Community plan. That is the best structural move on the page. But the answer is smaller and quieter than the question. The closing headline is about half the hero's size, the record is pushed to the right column, and the gate picture sits between peak and answer, so the payoff lands as a footer preamble.

**8. Pictures.** They are not made by one hand. The hero is a photoreal Akita on a sunset cliff. Frame 10 is a cinematic fantasy sci-fi portal with a city of towers and glowing runes. The type, meanwhile, is a dry decision log that neither picture belongs to. The hero dog is the brand mascot, so it is particular to the company, but it shows nothing about authorization and works as a sticker. The gate tries to show a door, which ties to the "four doors" in frame 7, but loosely. The gate has generated-image faults: the runes around the ring are pseudo-letters, and the panels carry stray glyphs. No text sits on a busy picture.

**9. The mark of a person.** There are several. The caption "A drawing, not a customer's code." under the if-chain. The highlighted `if (req.agent && /* which user? which intent? */ ) return ???;`. And above all the DENY reason in frame 8: "dana delegated 'approve invoices'. Reading salaries is not that job." Only someone who understands delegated scope would write that line. The benchmark footnote with pod size, date and method is another.

**10. Faults.**
- Phone, first screen: the dog photo takes the screen and pushes the headline below the middle, so the record and the CTAs are not visible. The announcement bar takes about 165px.
- Phone, record: the record stacks each label above its value ("subject" / "you"), which loses the two-column reading the idea depends on.
- Frame 4, the `permit.check(...)` line: it is small grey mono and wraps mid-call ("returns true / or false"). It is hard to read and it is the product's one line of code.
- Frame 5, the standards item: the parenthetical "(read 10 December 2026)" in the sidebar reads like an editor's note left in.
- Frame 7: the prompt-injection line is indented to 266 with dead dark space above and below, so it floats.
- Frame 10, the gate picture: the runes are garbled.

**11. Against the old page.** The old page had the mascot's world, a dark brand that was recognisable at a glance, many scenes, and one real product view (the Banker role checkbox editor, old frame 6). The new page shows no product UI at all: the no-code editor and Elements are named but never seen. A regular visitor would know where they are from the dog and the unchanged headline, but the switch from dark to pale is a jolt. The new page looks far more like one person cared about it: one system, real reasons in every row, and an ending that answers the opening. The old page reads as a stack of centred heads, cards and icon rows with a different illustration in each. Tomorrow I would remember the red DENY.

## Three changes, in order of effect

1. **Merge frames 3 to 5 into one comparison.** Put the if-chain on the left, ending in `return ???`, and on the right the single `permit.check` call at readable size returning the dana ALLOW record with its reason. Then turn the policy table into rows that differ: at least one DENY, or drop the stamp column and let "because" carry it. Run the page on one left edge (42) with one inner column, and stop opening every block with the heavy rule. Keep that rule for the hero record, DENY and the closing record. The first half then moves instead of repeating headline, lede, ruled block.
2. **Make the ending as large as the opening, and fix the pictures to match.** Cut the gate picture from frame 10, or replace it with one by the same hand as the hero and with no fake lettering. Then set "Never build permissions again." at hero size, with the ALLOW record full width beneath it, directly after the HOLD table. On the phone, put the headline and the PENDING record above the dog and crop the dog to a band.
3. **Close the holes in the dark band (frames 6 and 7) so it falls straight into DENY.** Pull "A prompt injection that slips past one check still meets the next." up under the four doors, on the 42 edge. Make the database door's ASKING the last thing before the red, so it reads as asking, then DENY, with no dead dark screen between. Give the 5.6 ms stat a decision form too ("decided in 5.6 ms" as a record line) so frame 6 stops being a generic stat block.

## One thing to protect

The record thread: PENDING in the hero, ASKING at the fourth door, DENY in red with the delegated-scope reason, and ALLOW at the close. Frame 8 especially.

## One word

Composed (only just: the first half is still a stack).

## Scores

| | Score |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 7 |
| Use of empty space | 5 |
| Grouping | 6 |
| Tempo | 6 |
| Ending | 7 |
| Pictures | 4 |
| Finish | 6 |
| **Overall** | **7** |

## Against the old page

Much better.
