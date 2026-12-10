# Okta home page: round 3 summary

Status: revised once after fresh eyes (one round). Critic's word: composed.

## Idea

Okta names what acts in the dark → the page moves from night into a lit register, one identity line at a time.

Rules:
- Shape: the register line, a hairline with fixed fields; dashed when unnamed, solid with a lit dot when named. No boxes or cards.
- Behaviour: things get named; blanks fill in as the page goes down.
- Limit: Inter Tight and IBM Plex Mono (fields only); two hues; no pictures, icons, sparkles or glows except the dot.
- Signal: Okta blue means "named, with an owner and a decision"; red means "denied" and appears once.
- Voice: plain, present tense, record-like, keeping Okta's own lines. "Every agent gets a name, an owner and an answer."

## Story

1. Once, the things that signed in to your apps were people you could name.
2. Every day now, AI agents sign in as well, holding tokens and calling apps with no owner and no record.
3. Until Okta gives each one an identity: a name, an owner, what it may reach, and a decision every time.
4. Because of that, agents, employees and customers sit in one register, the one Fortune 100s, governments and global brands already run on.
5. Until finally a rogue agent asks for access and is told no.
6. Ever since, the register is lit, and the only line left unnamed is yours.

Turn: beat 5, the hard cut from dusk to daylight (the only ground jump). Peak: beat 5, the refusal: a red line running edge to edge and "Denied" at about 300 px, the one place the rules break. Silent beat: after revision, the half screen of daylight under "Denied". Okta's line "No one can secure the agentic future alone." now heads the Latest register. Ending: beat 8 repeats the opening composition in daylight, with every line lit except a dashed "you" line (decision: Pending) whose actions are the free trial, an expert and webinars.

## Kept, cut, merged

Kept: the real Okta logo file; the headline and sub-headline word for word, in the same place; Contact sales and Dive deeper; the masterclass promo, Login, Free trial and Contact us; the phone numbers; the three product lines and their own sentences; the McLaren 100% line; the customer names; the Gartner and Forrester lines; the Blueprint Alliance, Agent SSO and Okta Secures AI items; the three end offers; the footer link groups. The night navy-to-violet ground is amplified into the page's direction of travel.

Cut or merged (draft): the Midjourney office picture and the glowing stars (replaced by the register and its lit dot); the hero tab strip and the tabbed news row (merged into one "Latest from Okta" register); the logo belt (names set in type); the four boxed bands (now one ground moving night to day); the Midjourney disclosure (no generated pictures remain).

Added: the close-up record (beat 2) and the refusal (beat 5), both drawn from Okta's own sub-headline and both labelled as example illustrations, not product screens.

## Builder and lint

Hallmark 2.0.0, custom route. Final sloplint (after revision): 3 FAIL, 7 WARN, 1 WAIVED. The new WARNs are Okta's own "Read more" label and tabular figures on the product headings (they hold no numbers). The 3 FAILs are overrides: Okta's own word "Empower" (19); the example register counted as words on screen (58); the state dots (63), kept only where they are the record's state. WARNs: the McLaren 100% (on okta.com), 492 words on the page, the 14-word hero sentence (Okta's own), four font weights (700 not traced), and the 18ch silent sentence. Full output: `design-soul-3/lint.txt`.

## Fresh eyes

Round 1 (`critique/round-1.md`). Word: composed. The middle (frames 3, 4 and 6) still behaved like a stack.
Three changes:
1. Redraw frame 3 as the register, and set Latest on the same grid.
2. Make the proof concrete (real logos, McLaren figure in the display face) and cut the noise and the repeated disclaimers.
3. Fix the space and the edges (fold the silent sentence into Latest, merge the near-identical bands, labels at x=64, close the gap atop frame 2, field labels on phone rows).
To protect: the register as spine (ghost rows, the red Denied, the `you` row).

What I changed:
1. Beat 3 is now a register table in the hero's columns, with Agentic identity first and heaviest.
2. A real logo row from okta.com, shown in one colour. 100% is in Inter Tight. "Also", the customer column and the dot column are cut. The example note appears only in the first-screen caption and the footer.
3. The silent screen is merged into the Latest heading. Grounds went from 7 bands to 5. Labels are at 64. The close-up records are top-aligned. Phone rows keep their labels.

Also fixed: the stray red dot, the `you` decision ("Pending"), the "Except you." headline, and Search and locale are back.

Declined:
- Dates on the news entries: I have no verified dates.
- Dropping the date on the 8,000+ count: a changing count keeps its date, rephrased.
- Saying the example note only in the footer: it stays once in the first screen too, so a reader sees it before the first example.

Draft captures are in `design-soul-3/draft/`.

## Pictures

None generated. Real files from okta.com: `after3/assets/okta.svg`, plus the six customer logos `logo-mclaren/pga/hitachi/booking/mars/fedex.png`. The customer logos are shown in one colour (white) by CSS filter; the files are not altered.

## Not checked, unsure

- The kinds table values ("A named team", "Only its task", "Checked each request") are examples, like the records.
- The example records ("support-assistant", "invoice-agent", "unregistered agent" asking for "payroll records") are invented illustrations, labelled once in the first-screen caption and once in the footer. They are not Okta product output.
- "Granted per request" and "signs in with Okta" in the close-up record describe how the concept works, not a specific Okta feature.
- Aeonik (Okta's face) is licensed, so Inter Tight stands in for it. Okta's exact brand blue was not taken from their CSS; it is a matched blue.
- There is no phone menu: Products and the other nav items are hidden below 60rem. On the phone only Login and Contact us stay in the header.
- Using the customer logos in one colour assumes Okta's licence to show them covers a monochrome treatment. Okta's own belt shows them in grey.
- Footer links on the phone are under 44 px tall.
- The 700 weight the lint reports was not traced.
- Contrast was checked by estimate from OKLCH lightness, not with a tool. Screen reader order and keyboard order were not walked.
- Links point to `#`, not to real okta.com addresses.
- Density range is 0.07 and section height variation is 0.25, both under the reference ranges. Tempo comes from the ground and the scale.
