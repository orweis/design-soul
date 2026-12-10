# Okta home page (redesign concept): final review

Strip frames: 1 hero and first register · 2 "Every agent gets a name, an owner and an answer" · 3 "Three kinds of identity. One register." · 4 purple proof band (logos, 100%, Gartner/Forrester/OIN) · 5 "Denied" · 6 "No one can secure the agentic future alone" list, then the start of the ending · 7 "Out of the shadows. Except you." register and footer.

## 1. The idea
Okta as a register: every identity, agents included, is a row with a name, an owner, a reach and a decision. The "shadows" are the rows where those cells are blank. This is an idea, not a style.

## 2. Reach
The idea is at work in frames 1, 2, 3, 5 and 7. In frame 1 the unnamed rows sit above the named one. Frame 2 shows one record going from "?" to filled. Frame 3 sets the three product lines out as rows. Frame 5 shows a refused request. Frame 7 adds "you · Pending" as the last row. Frames 4 and 6 could go onto any enterprise site unchanged: a logo strip, a big stat, analyst links, and a list of three news links.

## 3. Figure
In the squint, the figure is the two-line headline at the top left. The register below it is faint texture, and the right half is black. Later frames:
- Frame 2: one dominant thing, the `support-assistant` record.
- Frame 3: one, the large "Agentic identity" row, though the column headers float far above it.
- Frame 4: several things of equal weight (logos, "100%", the analyst list), with no winner.
- Frame 5: one, "Denied".
- Frame 6: none. A light-grey list of three rows sits under a heading.
- Frame 7: one, "Except you."

## 4. Emptiness
On the first screen the empty space is one shape: the whole right half above the table. It is a clean shape, but nothing uses it. The headline stops at the centre line, and the register runs full width below, so the emptiness reads as unclaimed rather than chosen.

Frame 5 ("Denied") is allowed to be quiet, and it earns that. Three gaps frame nothing:
- about 200 px of navy after the `support-assistant` record (frame 2);
- about 200 px after the Customer identity row, before the purple band (frame 3);
- the pale grey strip under the partner list, before the white ending (frame 6).

Each reads as a section that did not load.

## 5. Grouping
The purple band in frame 4 is a box doing what distance and the register's own columns could do. It is the only place where a coloured field holds content together. The red rule under the denied request in frame 5 is right: it is a ruling on the record.

In frame 3 the three identities are not equals, and the page knows it: "Agentic identity" is set large. That exception is well made. The column headers, though, sit about 100 px above the first row and drift off from it.

The worst frame for left edges is frame 2, which has two grids in one frame: a six-column "?" row at 523/667/811/955/1099/1243, and a three-column record below it at 523/815/1107, with the copy at 64. That makes eight edges where three would do. Frame 4 also has ragged right-aligned links ("Read more" and "Browse" end on different lines).

## 6. Tempo
The strip moves:
- Frames 1 to 3 build in dark navy.
- Frame 4 is the turn, in purple, with proof.
- Frame 5 is the peak: a red "Denied" on light ground.
- Frame 6 slumps.
- Frame 7 resolves.

Frames 4 and 6 are interchangeable: both are lists of outside links with a label column and "Read" on the right. Frames 1 and 3 also repeat the same five-column table at the same weight.

## 7. The ending
The first frame reads "Bring agents out of the shadows", with two unnamed rows. The last reads "Out of the shadows. Except you.", with two named, allowed agents and a row called `you` marked Pending. The last answers the first, at the same headline size. This is the best thing on the page.

The one slip: the three calls to action are put into the Kind, Owner and May reach columns. "Talk to an expert" sits under "Owner", which reads as a filled cell rather than an action.

## 8. Pictures
The product itself is never shown. Every record carries a disclaimer that it is an illustration, not a product screen. There are no made pictures at all, so nothing clashes in style and there are no generated-image faults. That is a gain over the old page's Midjourney office and glossy padlock.

The only images are the customer logos. They are particular and real, but they are a strip, not a picture. The McLaren photograph that made the old "100%" mean something is gone, and the number now floats alone.

## 9. The mark of a person
The record fields "credential" and "expires", the values "Tickets, read only", "Invoices, draft only" and "Granted per request", and the refused "unregistered agent → payroll records" are details only someone who knows agent access governance would choose. Scope, owner, expiry and per-request grants are the real vocabulary of the subject.

## 10. Faults
- **Phone header.** It is one row (logo, Login, Contact us), but there is no menu control. Products, Solutions, Developers and the other main links cannot be reached from the first screen on a phone.
- **Phone first screen.** It does say what the page is about. The register rows become stacked label/value pairs and still read correctly.
- **Maker's notes in the hero.** The line "Example records. Every record on this page is an illustration, not a product screen." sits directly under the hero table. It reads as the maker covering themselves, not as something written for a visitor. The footer repeats it, which is where it belongs.
- **Inconsistent table type.**
  - Labels are Title case in frames 1, 3 and 7 ("Name", "Kind"), but lowercase in frames 2 and 5 ("kind", "owner").
  - Values are monospace in frames 2 and 5, but proportional sans in frames 1, 3 and 7, apart from the name column.
- **Ragged right links** in frame 4.
- **Dead gaps** (see 4).
- Nothing is clipped or colliding.

## 11. Seen before
Yes. A dark navy ground, a light grotesk at display size, and a data table as the hero image is the developer-tool look of the last two years. Linear, Vercel and the identity start-ups (Clerk, Teleport) all do it. The giant single red word ("Denied") is a well-known Swiss-poster move.

What lifts it above the template is that the table carries the argument, not decoration, and that the ending pays it off.

## 12. Against the old page
**What was lost:**
- Okta's own colour: the blue-violet-coral gradient.
- Its display typeface, with its slightly bookish cut.
- The Gartner and Forrester marks as logos.
- The McLaren photograph behind the stat.
- The news tabs.
- The phone menu.
- Social links and copyright.

**Would a regular visitor know where they are?** Mostly yes. The logo, the nav, the masterclass bar and the headline are the same, but the mood is a different company's.

**Which looks more cared for?** The new page. The old page is a stack of rounded cards on gradients with a stock-feeling generated photograph, and every section has the same shape. The new page is the one I would remember tomorrow, for "Denied" and "Except you."

## Three changes, in order of effect
1. **Turn frames 4 and 6 into register entries.** Drop the purple box and set the existing items as rows in the same columns and type as frames 1 to 3: McLaren 100%, Gartner, Forrester, Okta Integration Network, Blueprint Alliance, Agent SSO, Okta secures AI. Use only the text already there, with "source" or "record" as the label column and the link in the last column. Then the evidence is on the record too, and the middle stops being a stack.
2. **Put the space where the idea is.** Raise the hero register so its unnamed rows start beside the headline and fill the empty right half. Then cut the three dead gaps: after the `support-assistant` record, after Customer identity, and the grey strip under the partner list. That leaves "Denied" as the only quiet frame.
3. **Give the phone header a menu button and unify the table.** The menu button should open the six main links. Set every register with one label case and one value face, monospace for values, as frames 2 and 5 already do. Move the "illustration" disclaimer out of the hero and leave it in the footer only.

## One thing to protect
The bookend: "Bring agents out of the shadows" over unnamed rows, answered at full size by "Out of the shadows. Except you." with the `you · Pending` row. Keep "Denied" as its peak.

## One word
**Composed**, with a stacked middle (frames 4 and 6).

## Scores
| | |
|---|---|
| Idea | 8 |
| Reach of the idea | 6 |
| Use of empty space | 6 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 9 |
| Pictures | 4 |
| Finish | 6 |
| **Overall** | **7** |

## Old page vs. this one
This one is **better**. It has a real idea and a real ending where the old page had none. It falls short of "much better" because it drops Okta's colour and its only real photograph, loses the phone menu, and still lets its middle frames slip back into a pile.
