# Okta home page: how it looks

## 1. Figure

- **Frame 1:** the headline "Bring agents out of the shadows" wins. The black "No name yet" bar fights it from below. The bar is wider than the table it came out of and runs across the edge where the blue ends. In the squint the headline comes first and the black bar a close second. The white table reads only as a grey slab between them. The two strongest things work against each other, but the bar is the better idea.
- **Frame 2:** the dot field (1,500 dots running the full width) is the one largest thing. The headline "You can't secure what you can't see" is clearly second. That is fine.
- **Frame 3:** two things fight. The "Only what its owner allows." headline and the opened Aurora Auditor card sit side by side at the same weight and the same height, and neither leads.
- **Frame 4:** the system-log card leads, with the headline above it. The quote on the right is a weaker third.
- **Frame 5:** "Aurora Auditor" set huge, white on black, clearly wins.
- **Frame 6:** the McLaren photo wins.
- **Frame 7:** "Out of the shadows. Into the directory." wins.
- **Frame 8:** this frame has no figure. The "AI agents" card is the only large type. The lower half is two columns of small text.
- **Frame 9:** the footer, which needs no figure.

## 2. Whose look is it?

Among the peers, the first screen is the only one on full-bleed saturated cobalt. Duo and Ping are white, OneLogin, Descope and 1Password are dark, and Entra uses a pastel photo. Three things are Okta's own: the blue, the huge sunburst cut from the logo and used as a dim background, and the tiny sunburst used as the owner avatar ("IT-Admins"). The type is a clean grotesk set very large and tight. It is confident but not distinctive: it could be any 2025 AI-infra launch page. It is not a template as a whole.

Below the fold the look slides into a known kit: the "warm-paper editorial SaaS" look. That means a cream background, near-black grotesk, white rounded cards with soft drop shadows, tracked uppercase micro-labels ("AI AGENTS  EXAMPLE") and mint/orange status pills. It is Tailwind-UI tables on Linear/Vercel paper.

**The most default element** is the white rounded card with a soft shadow and grey uppercase column headers (NAME / STATUS / OWNER). It is the stock admin-table component, and it carries almost every section.

## 3. The wow screen

**Frame 1.** I would show this one: the one unmanaged row lifts out of the directory as a black bar, wider than the table and breaking the hero's bottom edge. The idea is drawn rather than said, and it is this subject's own picture. A peer could not reuse it without copying it.

The runner-up is frame 5, where the agent we have followed becomes the headline and gets switched off. It is the payoff of the story, but it is exactly the familiar device of one giant word on dark, ending in a verdict ("AI agent is deactivated"). The red toggle and the admin panel save it from being pure cliché.

## 4. Space

- **Frame 2, top:** "You can't answer for an agent you can't name." is an orphan two-line heading at the left. To its right is the end of the hero table, then nothing. Most of that row is empty.
- **Frame 3:** the card ends at about y650 and the text column at about y690. Then about 130px of empty band before the next set of tabs.
- **Frame 4:** the right column runs out first. The quote ends at about y390 while the log runs to about y520. Then everything stops, and about 150px of empty band follows before the tabs.
- **Frame 5:** the band from about y600 to y770 under the log is empty. "Powering access for…" then sits alone at the left, with its "Explore customer stories" link pushed onto the next screen.
- **Frame 6:** the McLaren column beside the photo has about 150px of nothing above the logo. The text block floats low against the photo's top edge.
- **Frame 7:** the right-hand CTA list floats mid-height. About 170px of blue sits empty under the table.
- **Frame 8:** in the "three kinds" card, rows 2 and 3 have an empty middle column. Only "AI agents" has a pill, so two thirds of that card is half-empty rows.
- **Worst frame for left edges:** frame 3 has about ten (72, 108, 349, 408, 445, 496, 619, 749, 842, 1088). Frames 2 and 5 are close behind.

## 5. Grouping

- The four-question tab strip, with its rule, progress bar and "ANSWERED" labels, is repeated four times (frames 2, 3, 3/4 and 4). It acts as a section divider. A step in space or a single sticky index would do that job. Repeated, it is a heavy rule shown four times.
- In frame 4, a rule separates the body copy from the quote. Distance alone would do it.
- In frame 6, logos and analyst rows (Gartner, Forrester, Okta Trust) are boxed into one white card. These are two different kinds of thing, held together only by the box.
- In frame 8, the insights list is ruled row by row when it is three lines of text.
- Rows of three or more with no lead item:
  - the five customer logos in frame 6;
  - the three analyst rows in frame 6;
  - the three CTA links in frame 7;
  - the three insight rows in frame 8.

  The hero table (with its rogue row) and the "three kinds" card (with "AI agents" set large) do have a lead.

## 6. Graphics, section by section

| # | Section | Graphic | Does a job the words don't? | Fits a rival's page? |
|---|---|---|---|---|
| 1 | Hero (frame 1) | Agent directory with the unmanaged row breaking out | Yes | No, it is Okta's own |
| 2 | "You can't answer for an agent you can't name" (frame 2 top) | None | – | – |
| 3 | Q1, where are my agents (frame 2) | Dot field (2025 vs 2028), then the "Found, then named" card | Yes, it shows scale | The dot field would fit any vendor's page. The card would not. |
| 4 | Q2, what can they do (frame 3) | Opened Aurora card with scopes and resources | Yes | Mostly own |
| 5 | Q3, what are they doing (frame 4) | System log with real Okta event names | Yes | No (Okta event names) |
| 6 | Q4, how do I respond (frame 5) | Dark name band, toggle, log, admin panel | Yes | Mostly own |
| 7 | Customers (frames 5–6) | McLaren photo, plus a logo and analyst card | The photo is real. The logo card is not a picture. | The logo and analyst card is generic |
| 8 | Closing CTA (frame 7) | "Your next agent / You" row on the sunburst | Yes, it closes the loop | No |
| 9 | One directory, three kinds (frame 8) | None: a list in a card | – | – |
| 10 | Go inside the minds (frame 8) | None: a ruled link list | – | – |

- **No graphic:** 3 of 10 (sections 2, 9 and 10). That is more than one in five.
- **Generic graphic:** 2 (the dot field and the logo/analyst card).
- **Commonest form:** the white rounded shadow card or table, in 7 of 10 sections (70%). At roughly 750px wide, the same card repeats from frame 1 through frame 8.

The admin screens are drawn at a readable size, and that is good. But they are redrawn mock-ups marked "EXAMPLE", not the real Okta console. Nothing on the page shows the actual product chrome.

The pictures are one hand except two: the McLaren photo, and the Blueprint Alliance sparkle lockup in frame 7, which comes from another brand's kit.

## 7. Decoration

**Devices:**
- the giant dim sunburst (frames 1 and 7);
- the small sunburst owner glyph;
- tracked uppercase captions with a grey "EXAMPLE" tag;
- status pills (ACTIVE, UNMANAGED, INACTIVE);
- SUCCESS/DENY set as coloured text;
- monospace event names;
- the four-tab stepper with its progress bar and green "ANSWERED";
- the "CONTINUED UNDER QUESTION 4 ↓" marginal note;
- the red toggle;
- thin hairline rules;
- → arrows on links;
- the circle-with-clock icon beside "2025";
- the main button, a plain white rounded rectangle with blue text and no mark.

**One family?** Yes, mostly: an admin-console family, and that suits a directory product. The sunburst glyph and the event names come from the subject.

**Garnish:**
- the stepper, through its fourfold repetition;
- the meaningless clock-in-circle icon in frame 2;
- the "EXAMPLE" tags repeated on every card;
- the Blueprint Alliance lockup.

**Boundaries:**
- *Designed:* hero to cream, where the table and the black bar straddle the edge. Cream to dark in frame 5, which goes dark at the kill switch, so it is earned, but it is only a hard band.
- *Only a change of background:* cream to blue for the CTA (frame 7), and cream to the footer.
- *Spacing only:* every other section.

**Logo hidden, frames 3 and 4:** an Okta admin would know them from `workload_principal.ai_agent.*` and the sunburst avatar. Anyone else would see a generic admin table that could belong to Descope or 1Password.

## 8. The object

Yes, and this is the page's best structural idea. The directory row / agent record returns:

1. as a hero table with a rogue row;
2. as the single "Found, then named" row (end of frame 2);
3. as an opened record (frame 3);
4. as a log stream (frame 4);
5. as a giant name being deactivated (frame 5);
6. as "Your next agent / owner: You" (frame 7);
7. as three kinds of identity (frame 8).

Its role changes every time. Its scale barely does: steps 2–4 are all the same ~750px white card at the same type size, until frame 5 blows it up. The middle of the page is the same object at the same size three times.

## 9. Lost

The old page lost the following:

- **Warmth and people:** the old hero's two people in a glowing room, and the coral-to-violet gradient behind the blue.
- **The old page's own decoration family:** the glowing four-point sparkles.
- **Real product imagery:** the 3D FastPass and Slack chips in the "Transform your identity" panel.
- **The three image thumbnails on the insights cards:** the Blueprint Alliance mark, the Agent SSO flow diagram and the lock.
- **The McLaren video cue.**

The new page is far more legible and more ownable, but colder. Apart from the hero blue it is all cream, black and white, and the only person or warm colour is one racing photo.

---

## Three changes, in order of effect

1. **Give the three bare sections a graphic, and make each one the object again at a new scale.**
   - **Frame 8, "One directory, three kinds":** draw one directory list where a person (a real face avatar), a customer and an agent (sunburst glyph) sit as rows together, with the agent row leading. Drop the half-empty middle column.
   - **"Go inside the minds":** restore real thumbnails at small size, for example the Blueprint Alliance mark and the Agent SSO flow diagram.
   - **Orphan line at the top of frame 2:** cut "You can't answer for an agent you can't name". Or set it as the hero table's footer caption so that row stops being half-empty.
2. **Break the card monotony: 7 of 10 sections use the same white shadow card.**
   - Change the size and surface of the object in the middle chapters. Run the Q3 system log full-bleed as a dark, wide console stream with no card and no shadow, so the tool calls pour across the screen.
   - Show Q2 as an actual crop of the real Okta admin console rather than a redrawn card.
   - Show the four-question stepper once, as a slim sticky index at the left edge, instead of four full-width ruled rows. That removes four dividers and closes the dead bands in frames 3, 4 and 5.
3. **Close the dead space where columns run out.**
   - **Frame 4:** move the Yahoo quote down so it ends level with the log.
   - **Frame 5:** pull "Powering access…" and its "Explore customer stories" link up into the empty band under the kill-switch log.
   - **Frame 6:** top-align the McLaren block with the photo and give "100%" the lead.
   - **Frame 7:** bring the right-hand CTAs level with the table and cut the empty blue under it.
   - While there, bring back one warm accent from the old gradient (the coral) for the UNMANAGED/DENY states, so the warmth that was lost has a job.

## One thing to protect

The hero's black "No name yet" row breaking out of the directory and across the blue edge, and the thread from that row to Aurora Auditor being named, opened, logged and switched off. That is the page's own picture and its spine. Keep it exactly.
