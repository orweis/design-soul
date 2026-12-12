# Summary: craigslist SF bay area (round 6)

Status: **draft, critique packet ready**. The packet is at `ultimate-6/critique/`. It is waiting for the outside review (`review.md`).

**Idea.** Every craigslist search is a little wanted ad. So the search is written as one ("wanted: ____"), every category you point at writes itself into the blank, and the page ends with one found.

**Signature object: the wanted line.**
- Opening (first screen): "wanted: [blank] search", set in the wordmark's Times at display size, above the full category board.
- Decisive (peak, about 65% down): a real posting nominated by readers, set full width: "This is a longshot, but any chance I can get my rock back?", with "(FOUND)" stamped in the brand purple. It is the only large purple on the page and the only rotated thing. It gives one small thunk when scrolled into view, and none under reduced motion.
- Answered (ending): the same line at the same size. "(found)" waits in purple at the end of the blank, the search button sits inside the line, and "rule #1: deal locally." and "have one to give? post an ad" sit beside it.
- A return in the middle: "wanted: someone honest, nearby", answered by craigslist's own safety sentence.

**One action:** search. The old first screen had about 230 exits: 184 category and forum links, 35 calendar days, 18 nearby sites, 6 subareas, the help and about links, post, faves, acct and language. "post an ad" stays top left in its green.

**Objections and proof.**
- Fit ("is what I need here?"): the whole board, all 184 links, at the old density. This is the thing itself.
- Trust ("it's a stranger"): the internal line "It's a stranger. That's the part that makes you hesitate." It is answered by "The overwhelming majority of craigslist users are trustworthy and well-meaning." (from the scams help page) and by rule #1, "deal locally" (from the about page), with the scams and safety links beside them.
- Liveness and decency: the rock posting and its real edit (the rock was returned), seven real SF bay best-of postings with their dates, and "more than 5,000 readers' favourites" (5,076 on the best-of pager, 11 Dec 2026).
- Price: left unanswered, because I gathered no published figure.

**Kept, cut, merged, moved.**
- Kept:
  - the peace sign, taken from craigslist's own icon font file (glyph U+ED00, not redrawn), and the Times wordmark in purple, both now larger;
  - "post an ad" in green;
  - SF bay area and its six subareas;
  - the faves, post and acct emoji, and the language menu;
  - the event calendar, with today marked;
  - every category and forum link, with its emoji;
  - the help, safety and about links;
  - the charitable emoji row and craig newmark philanthropies;
  - nearby cl and the us, ca and worldwide links;
  - the footer.
- Changed:
  - the grey header bands on the groups became Times group heads with a heavy rule;
  - the grey ground of the left bar was dropped;
  - the forums were compressed into one dense run of words.
- Amplified: search (the signature object) and best-of-craigslist (the peak).
- Moved: the about, hiring and what's new links also appear again in the footer, after the ending.

**Pictures.** None were generated. The real files are `assets/favicon.ico` and `assets/cl-icons.ttf`, craigslist's icon font, taken from its home-page stylesheet. The emoji are the site's own.

**Derived figures.**
- 184 links = 16 + 21 + 51 + 12 + 12 + 33 + 31 + 8, counted from the captured page.
- "More than 5,000" comes from 5,076.

**Critic.** Pending.

**Skills used.**
- ultimate-design, the whole order of work.
- Design Soul:
  - material.md: "Finding the material", "Keep" and "True";
  - idea.md: "What an idea is", "Finding it", "Tests on paper", "The rules" and "This skill's own habits";
  - space.md, sections 1 to 4 and 8;
  - look.js.
- cro-methodology: the Quick Diagnostic row on the ONE action.
- obviously-awesome: Step 1.
- storybrand-messaging: section 2.
- made-to-stick: sections 3 and 4.
- top-design: Design Process steps 1 and 2.
- Hallmark: the custom scaffold, the floor, and the lint (one run to find faults, one to confirm).

**Overrides.**
- Hallmark checks waived:
  - 30a (emoji as icons): the emoji are brand assets;
  - 58 (word budget): the words are list content;
  - 7a/7b (pure white): white is the brand's ground;
  - 38iii (an accented word in a heading): it is the signature object's peak;
  - 39b (control height): the search line is the signature object, set at display size.
- Left open: 49b, links that wrap at tablet widths, and the 24b spacing-scale warnings.

**Not checked.**
- How craigslist's search handles the query URL.
- The us cities, us states and ca links: they go to anchors on the sites page, whereas the old page opened its lists in place.
- The menu on a real touch device.
- A screen-reader pass.
- A capture with scripting off. The CSS shows every state, but I did not capture it.
