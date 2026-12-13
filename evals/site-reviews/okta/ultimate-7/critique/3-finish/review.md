# Finish pass: Okta home page (unofficial concept)

Verdict: fix. No empty half-row at desktop width. The faults are detail and consistency faults, with one real type collision in the first screen.

## Faults, frame by frame

**Frame 01 (hero)**
1. Headline, between the lines: the descender of the "g" in "agents" runs into the ascender of the "h" in "shadows". At 1:1 the two strokes join into one white shape (around x 640, y 300). Fix: raise the display line height slightly (about 0.95 to 1.0), or reset so the descender clears.
2. Bottom-left, y 860 to 900: the section rail ("1", "2", and in frame 02 "3", "4") starts right on the blue/cream edge, 22 px from the screen edge while everything else keeps 72 px. Its first numbers sit half on the hero's edge beside the overhanging table. Fix: start the rail below the hero, or hide it until section 1, and align it to a margin.
3. "AI AGENTS  EXAMPLE" label above the table: "EXAMPLE" is pale lilac on the blue ground, about 3.6:1. Fix: raise it to at least 4.5:1, or use white at full opacity for both words.
4. Black "No name yet" card: its text starts at x 86/88, but the headline, body and buttons sit on x 72. The card breaks out of the margin on purpose (x 36), but its text belongs on the page's line. Fix: inset the card text so it starts at x 72.

**Frame 02 (1 of 4)**
5. Top-left: the rail shows "4" as the active step while section 1 is on screen. In the capture it reads as wrong state. Fix: check the scroll-spy. If this is only a capture artefact, make sure the rail's resting state is "1".
6. The rail numerals are about 12 px grey: under the 13 px floor. Fix: 13 px minimum and darker.

**Frame 03 (2 of 4)**
7. The headline "Only what its owner allows." is centred vertically against the body copy (its top is about 100 px below the paragraph's top). In 1 of 4 and 3 of 4 the head and copy share a top line. Fix: top-align heads with their copy in all four steps, the same as step 1.

**Frame 04 (3 of 4)**
8. "SYSTEM LOG  EXAMPLE": "EXAMPLE" is grey on near-black, about 3.4:1. Fix: lift it to 4.5:1.
9. The quote's top rule (y 176) lines up with nothing on the left. The headline's cap line is at y 105 and its second line is at y 180. Fix: drop the rule, or align it to the headline's cap line.
10. Quote attribution: an Okta burst mark sits between the Yahoo logo and the speaker's name, which reads like a third logo. Fix: replace it with a plain separator or a gap.
11. The dark ground here is #0B0B10. In frame 05 it is #18181B, in the footer #1E1E1E, and on the hero card about #1B1B1B: four near-blacks. Fix: one dark token.

**Frame 05 (4 of 4)**
12. Too many sizes on one screen: about 120 px (Aurora Auditor), 56 (With one switch), 32 (AI agent is deactivated), 30 (card title, IT-Admins), 20 (body), 18 (mono) and 13 (labels), which is seven. Fix: bring "AI agent is deactivated" and "IT-Admins" onto existing steps and drop to four or five sizes.
13. "SYSTEM LOG, CONTINUED  EXAMPLE": "EXAMPLE" is grey on #18181B, about 3.3:1. Fix: as fault 8.

**Frame 06 (customers)**
14. The right column (100%, body copy, McLaren mark) ends at y 680 beside a photo that runs to y 834. The column runs out with about 150 px of nothing under the logo. Fix: bottom-align the McLaren mark with the photo, or centre the column on the photo.
15. The headline "Powering access for Fortune 100s…" has no full stop, but every other head on the page does ("You can't see.", "With one switch."). The same goes for "Go inside the minds…" in frame 08. Fix: one rule for terminal punctuation on heads.

**Frame 07 (logos, proof, directory)**
16. Logo row: the logos are in full brand colour (Hitachi red, Booking blue, Mars navy, FedEx purple/orange). On a page that keeps saturated colour for meaning (status, links), this reads as noise. Fix: one tone for all logos (ink at about 80%).
17. Proof table, first column: Gartner and Forrester are logos, but "Okta Trust" is set as plain bold text, so the column has two treatments. Fix: set all three as wordmarks or all three as text.
18. Directory table: the Aurora Auditor row has an 80 px avatar and about 72 px type, with its text starting at x 172. The IT-Admins and Your customers rows (frame 08) have 48 px avatars and about 34 px type, with text at x 140. The same rows in the same table are built at two scales, and the text column moves. Fix: one row scale; if Aurora must lead, keep the avatar size and text line the same and change only the type size.
19. Aurora row description: "…in the core SSO / plan." leaves one word alone on its last line. Fix: `text-wrap: pretty`, or widen the cell.

**Frame 08 (resources)**
20. The resource cards mix three picture styles: a flat navy graphic (Blueprint), a UI diagram, and a glossy 3D padlock render. This is a second (and third) drawing hand. Fix: re-render the padlock card in the flat style, or use one treatment for all three thumbnails.
21. The "Agent SSO" thumbnail shows a product diagram whose labels ("identity provider") are about 6 px. It is too small to read. Fix: crop in on the diagram, or replace it with a single readable mark.

**Frame 09 (closing CTA, footer)**
22. Right column: "Start a free trial", "Get the blueprint" and "Expert webinars" are links with no affordance (no arrow, no underline). Elsewhere on the page every link has an arrow or underline. Fix: add the page's "→" or an underline.
23. "No one can secure the agentic future / alone": one word alone on the last line. Fix: `text-wrap: pretty` or a narrower measure.
24. Blueprint Alliance lockup: "Proud partner of the" is light cyan on blue, about 3.7:1, and small (about 11 px). Fix: white, at least 13 px.
25. Buttons: hero and nav "Talk to us" are white, about 58 px tall with an 8 px radius. The closing "Talk to us" is blue, about 70 px tall, and larger. That is two shapes for the same action. Fix: one button size and radius, varying only the fill.
26. Footer: there are only two link columns (x 512 and x 952), and the right quarter of the footer (x 1062 to 1368) is empty. Fix: move the columns to divide the full width, or add the third column (Company/Legal) that the bottom bar already implies.

**Phone (mobile.png)**
27. Headline: "Bring agents / out of the / shadows". One word sits alone on the last line of the first thing a phone visitor reads. Fix: `text-wrap: balance`, or a step down in size so it wraps "Bring agents out / of the shadows".
28. "AI AGENTS  EXAMPLE" label is inset to x 36 (CSS) while the card and all text sit on x 20. Fix: align the label to the 20 px margin.
29. Black card: "Found on an endpoint. In nobody's / directory." leaves one word on its last line. Fix: `text-wrap: pretty`.
30. "EXAMPLE" on blue has the same low contrast as fault 3.

The phone header holds one row, there is no sideways scroll, the main object (the agent table) is in the first phone screen, and the tap targets look 44 px or larger.

## The three faults that matter most

1. **Frame 01:** the "g" of "agents" fuses with the "h" of "shadows" in the hero headline. It is the biggest type on the page, in the first screen, and it looks broken.
2. **Phone:** "shadows" sits alone on the headline's last line in the first phone screen.
3. **Frames 07 and 08:** the directory table's rows are built at two scales (80 px against 48 px avatars, 72 px against 34 px names, text column at x 172 against x 140). The page's thesis table looks unfinished at the moment it says "one directory".

## One thing to protect

The single agent table that threads the whole page. It goes from unmanaged ("No name yet", hero), to named (Aurora Auditor), to scoped, logged, switched off, filed beside people and customers, and ends as "Your next agent / You". Do not dilute it while fixing the details.

## Count

30 faults: 4 collisions and holes (1, 2, 14, 26), 9 text (3, 6, 8, 12, 13, 15, 19, 23, 24), 4 alignment (4, 7, 9, 18), 2 colour (11, 16), 4 pictures and marks (10, 17, 20, 21), 3 controls (5, 22, 25), 4 phone (27 to 30).
