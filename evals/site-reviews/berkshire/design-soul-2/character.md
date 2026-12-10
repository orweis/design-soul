# Character ledger: Berkshire Hathaway home page (round 2)

Written at stage 3, after rereading round 1's equity audit (`../design-soul/field.md`), the reviewer's note on round 1, and the live page as captured on 9 December 2026 (`../before/`) and fetched on 10 December 2026 (`../design-soul/captures/raw/home.html`).

The reviewer's note: restraint was right; round 1's navy notice block is arguably louder than this site has ever been; the signature is refusal. I tested that against the page before accepting it. It holds. Below is the evidence and a verdict for each part.

## What the signature is

Where the character is, in order of force:

1. **A habit of refusal.** One of the largest companies in the country has an official home page with no picture, no figure, no navigation bar, no search, no tagline, no portrait, no cookie banner and no emphasis. Nothing on the page is bigger, bolder or more coloured than anything else except the name. The page does not even emphasise the announcement of its founder-chairman's passing: it is the first link in the list, in the same purple, at the same size, as "Sustainability". That evenness is the statement. A stranger remembers this page *because* of what is missing (`../before/before-desktop-fold.png`).
2. **A temperature: deadpan, hand-kept, unhurried.** Browser-default serif. HTML colour attributes: navy text `#000080`, purple links `#800080`, visited links pure red `#ff0000`. Bullets. Default grey `<hr>` rules. A wordmark built by typing the initials at `font size=6` and the rest at `size=4`, so it reads as small capitals. "Updated <date>" lines in tiny type under five links. The comment line: "If you have any comments about our WEB page, you can write us at the address shown above. However, due to the limited number of personnel in our corporate office, we are unable to provide a direct response." The page sounds like a small office typing it, and it is.
3. **One oddity: the subsidiary's ad.** Between the list and the comment line, a 75 x 15 GEICO gif and a capitalised rate-quote line with a phone number, "24 HOURS A DAY". The only thing on the page that sells anything sells car insurance for a subsidiary.

Not in the signature (round 1 thought it was): "the dated register" as a device. The dates are real and useful, but they are a feature of the list, not the character. Round 1 promoted them into a device and a navy block. That turned the page into one that editorialises.

## Verdicts

| Part | Verdict | Why | Where it shows in the new page |
| --- | --- | --- | --- |
| Refusal: no picture, figure, nav, search, tagline, emphasis | **Carry**, at full strength | It is the subject. "Amplify" would mean making the refusal louder, which is a costume (a giant empty white field, a manifesto about plainness). Carrying it exactly is the strongest available move. | First screen: name, address, "Official Home Page", a rule, sixteen links in the owner's order and pairing, all the same size and colour. No block, no banner. |
| Evenness of the list (no item emphasised, including the announcement) | **Carry** | Round 1's navy block broke this, for the most sensitive item on the page. Choosing which document matters most is the owner's decision; the owner chose order, not emphasis. | The announcement is the first bullet, in purple, like every other link. |
| Temperature: default serif, navy, purple, red visited, bullets, grey rules | **Carry** | Every one is a choice a returning shareholder has seen for years. Round 1 removed the bullets, set a web font and capped a centred container; each small, together they moved the page toward "tidied". | Times-metric system serif (no web font), the owner's three colours (visited red darkened only to pass AA), bullets kept, `<hr>` kept. |
| The wordmark built from two type sizes | **Carry**, exactly | Equity on every subject page (8/8). It is constructed from text, so it is reproduced as text, at the owner's two sizes. | Masthead. It shrinks proportionally on a phone so it stays on one line at 320. |
| The two-column pairing (Announcement beside Fraudulent Claims, Archived Message beside News Releases, and so on) | **Carry** on screens wide enough; **retire on phones, replaced by** the same sixteen in the owner's reading order in one column | Round 1 re-paired the columns because the block took the first item out. Returning visitors know where "Annual Meeting Information" sits (row 3, right). On a phone, two 230-pixel columns are the page's one real failure. | Desktop: same rows, same sides. 390: one column, row by row, left then right, which is the source order. |
| "Updated <date>" lines | **Carry** | Same role, same position under the link. They grow from 10 px to 13 px so they can be read; still the smallest text on the page. | Under five links. |
| GEICO block | **Carry** | The one oddity. Kept as found, centred between rules. | After the list. |
| The comment line | **Carry**, verbatim | The voice. | After the GEICO block, flush left, as now. |
| Flush-left footer under a centred page | **Carry** | An asymmetry a system would iron out. It is the owner's. | Legal Disclaimer and Copyright, flush left. |

No retirement without a replacement. The only retirement is the two cramped columns on a phone, replaced by one column carrying the same order.

## The spectacle question

`character.md` asks every first screen for one thing at a scale or of a kind the cohort does not have. For this subject it is **of a kind**: a company of this size whose official home page is sixteen purple links on white and nothing else. Every peer (tier 5 prior; Markel, Loews and other peers were unreachable in round 1) and every seen cohort site has a bar, a search or a picture. The refusal is the spectacle. Adding anything to make the frame "worth looking at" would spend the one thing that already makes it worth looking at. This is the case the character file names: "Tidying Ling's Cars is the same error as decorating Berkshire Hathaway."

I still rendered three sketches (stage 4), including one that adds a picture and one that puts the list at a scale the page has never had, to see the alternatives in pixels rather than dismiss them in prose.

## What round 1's restraint got wrong

Round 1 was right to change little and still changed the wrong things:

- the navy block: the loudest thing ever placed on this page, around a death notice, chosen by the designer, not the owner;
- the re-pairing of the columns, which moved eleven of sixteen links away from where a returning visitor last saw them;
- the bullets removed, a web font loaded (Tinos), the wordmark enlarged by about half, a capped centred container: each says "redesigned";
- straight apostrophes curled and "Hathaway.(including" re-punctuated, which is editing the owner's words;
- a date added above the announcement that the home page does not carry.

Round 2 undoes all of that and keeps round 1's genuine fixes (phone reflow, tap targets, focus, landmarks), plus the contrast fix round 1 also made.

## The short list of real fixes

1. **Phone layout.** Add a viewport tag. Below about 700 px the table becomes one column in the owner's order. Today a phone shows two 230-pixel columns of 24-pixel underlined serif; long titles wrap into eight lines (`../before/before-mobile-fold.png`).
2. **Tap targets.** Each link at least 24 px tall (WCAG 2.2, 2.5.8). Today single-line links are about 18 px and the "Updated" lines are 10 px text.
3. **Contrast.** Visited links `#ff0000` are 4.0:1 on white, under AA's 4.5:1. Darkened to `#e00000` (5.0:1), the nearest red that passes. Navy (16:1) and purple (9.4:1) already pass.
4. **Legibility of the smallest text.** The "Updated" lines and the GEICO lines are `font size=1` (10 px). Raised to 13 px, the size the owner already uses for the comment line.
5. **Structure nobody sees.** `lang`, a real `h1` for the name, `main`, a list element for the links, visible focus. The old anchor names and the Analytics tag stay.
