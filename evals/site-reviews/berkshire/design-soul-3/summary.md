# Summary: Berkshire Hathaway home page, round 3

Kind: list page, restraint job. Copy verbatim (apostrophes set typographically; nothing else touched).

## Idea

Every entry is a document with a date, so the home page is the office's register: each document filed under its kind with its date beside it, under the one notice that matters, beneath the letterhead as the owner set it.

Rules:
- Shape: the ruled line, only between parts (navy over the notice, grey round the advert); entries grouped by distance alone; no boxes.
- Behaviour: every entry files itself under its kind (letters left, company right) and carries its date beside its title.
- Limit: one family (Tinos, Times metrics), four sizes (13, 18, 22, 34), no icons, cards, motion or new words; the only picture is GEICO's own GIF.
- Signal: purple means "a document you can open"; red means "you have opened it" (the site's own visited colour).
- Voice: the owner's, unchanged.

## Story, turn and peak

No story: a list page (references/score.md section 6). The row: title link with its date beside it (under it on the phone), 12px to the next entry, no rule. The groups: letters (left) and the company's documents (right), each column running on its own. The one exception and peak: the announcement of Warren Buffett's passing, full width at the wordmark's size in navy under the only navy rule, with its release date (December 1, 2026, from the linked release), and the fraud warning as a small line under it. The ends: the letterhead's address at the top; at the bottom "write us at the address shown above", now a link back to it.

## Kept, cut, merged

Kept: centred letterhead (name with enlarged capitals, address, "Official Home Page"); all sixteen links with their words unchanged; the five "Updated" dates, beside their titles; purple links, navy text, red visited links (red darkened from #ff0000 to #c00000 for contrast); Times-metric serif; grey rules between parts; the GEICO advert with its real GIF and phone number (text one size larger); the "limited number of personnel" paragraph (measure cut from 206 to about 70 characters); Legal Disclaimer; copyright; the whole page on one 1440 x 900 screen; the odd "Hathaway.(including" punctuation.

Retired: the disc bullets, replaced by distance. The old row-by-row pairing, replaced (after fresh eyes) by two columns grouped by kind, each in its old relative order. The grey rule under the letterhead, replaced by the navy rule over the notices (two rules were doing one job).

Cut: nothing. Added: the footer line "Unofficial design concept. Not affiliated with Berkshire Hathaway Inc.", a meta description, and a link on "the address shown above".

Phone: one column, letters then company; each entry link is at least 44px tall (measured; the inline "address shown above" link in the paragraph is the exception); about nine links on the first screen; no sideways scroll.

## Fresh eyes

Round 1 (critique/round-1.md). Word: restrained. Overall 5/10; "better than the old page, the same page set straight".

Three changes, and what I did:
1. Make the announcement the one figure. Taken: 34px navy (the only non-purple link), dated December 1, 2026 from the release itself, clear space round it; the fraud warning a small line under it.
2. Regroup by kind into two columns that run on their own, with small-caps headings. Taken without the headings: they would be new words on fixed copy, and small-caps labels are what the builder forbids; the titles already name themselves.
3. Put each date next to its link and tighten the phone. Taken; the phone shows about nine links on the first screen, not twelve, because 44px tap targets come first.

Protected: the plainness (Times, navy, purple, the centred GEICO ad, no pictures, one margin). Also: concept line separated from copyright, footer in one size. Declined: inserting a space in "Hathaway.(including" (the owner's text).

Draft captures are in design-soul-3/draft/. Against them, the squint's darkest line moved from the wordmark to the announcement and the hairline grid is gone; the page is still one 1440 x 900 screen. One round only; no second critic.

## Pictures

None made. GEICO's GIF copied from the live site (after3/assets/geicoimg.gif), at native size.

## Builder

Hallmark 2.0.0, custom route, copy: verbatim. sloplint --render final (after revision): 0 FAIL, 0 WARN, 12 WAIVED, 1 DISMISSED, 3 NOTE. Overrides recorded in the stamp: 7b pure white paper (the owner's bgcolor, surface: absolute), 49b long link labels wrapping on phones (verbatim titles), 59 section gaps under 120px (one-screen sheet), 77 thin notice section (one sentence meant to stand alone), 79 (draft-era waiver, no longer firing), 77 section count dismissed, 58 words per screen noted, not fixed (verbatim index).

## Not checked

- A second fresh-eyes round on the revision.
- Whether the linked PDFs and pages are current beyond 2026-12-10; links are copied from the home page HTML that day.
- Screen-reader pass; only heading order (one h1), alt text and focus outline were checked.
- Rendering with the web font blocked (fallback Times New Roman, metrically matched by Tinos; not captured).
- Windows and Safari rendering.
