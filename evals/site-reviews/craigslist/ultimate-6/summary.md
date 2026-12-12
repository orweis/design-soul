# Summary: craigslist SF bay area (round 6)

Status: **final** (one revision made after the outside critique; the draft's captures are in `ultimate-6/draft/`).

**Idea.** Every craigslist search is a little wanted ad. So the search is written as one ("wanted: ____"), every category you point at writes itself into the blank, and the page ends with one found.

**Signature object: the wanted line.**
- Opening (first screen): "wanted: [blank] search", set in the wordmark's Times at display size, above the full category board.
- A hint on the first screen: a purple "(found)" with the line “any chance I can get my rock back?”, linking down to the peak.
- Decisive (peak, about half way down): a real posting nominated by readers, set full width: "This is a longshot, but any chance I can get my rock back?", with "(FOUND)" stamped in the brand purple. It is the only large purple on the page and the only rotated thing. It gives one small thunk when scrolled into view, and none under reduced motion.
- Answered (ending): the same line at the same size. "(found)" waits in purple at the end of the blank, the search button sits inside the line, and "rule #1: deal locally." and "have one to give? post an ad" sit beside it.
- A return in the middle: "wanted: someone honest, nearby", answered by craigslist's own safety sentence.

**One action:** search. The old first screen had about 230 exits: 184 category and forum links, 35 calendar days, 18 nearby sites, 6 subareas, the help and about links, post, faves, acct and language. "post an ad" stays top left in its green.

**Objections and proof.**
- Fit ("is what I need here?"): the whole board, all 184 links, at the old density. This is the thing itself.
- Trust ("it's a stranger"): the internal line "It's a stranger. That's the part that makes you hesitate." It is answered by "The overwhelming majority of craigslist users are trustworthy and well-meaning." (from the scams help page) and by rule #1, "deal locally" (from the about page), with the scams and safety links beside them. Rule #1 is now said once, in the ending.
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

**Critic.** The word was *composed*, "but only just". Overall 7, and better than the old page. The thing to protect was the ending, "wanted: ____ (found)", and it is untouched.
1. *Bring the turn up, with no dead gap.* I dropped the rules under each link, closed the rows to 2px, set housing and jobs in two columns, and turned the empty "resumes" heading into a plain line under gigs. The directory now ends at about 1,180px instead of 1,600, and "It's a stranger." follows 64px later. Its 28px misalignment was a bug: the padding shorthand cancelled the gutter. That is fixed, and the stranger section, the ending and the board now share one left edge. On the phone, the groups fold to their heads, like the old category rail.
2. *A hint of the story on the first screen.* A purple "(found)" with “any chance I can get my rock back?” sits on the line under the wanted line and links to the peak. I did not take the critic's example ("last found: Free volvo 240dl"), because nothing published says the volvo was found; the rock's edit says it was.
3. *Make the rock local, and say rule #1 once.* The post is labelled "from nearby cl: redding", and redding is in the nearby cl column. The rock stays because it is the only best-of post I found with a published found-and-returned ending. The rule #1 line in the middle was cut, so it is said only in the ending. The apostrophes are now curly.
Smaller fixes: the stamp no longer runs through the descender, and the best-of table header rule is 1px.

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
- A capture with scripting off. It was checked in a headless browser instead: the stamp is visible and all 8 groups are open.

**Finish list.**
- True: every figure and quotation is on the True list. "From nearby cl: redding" is true.
- Kept: everything on the Keep list is present. The grey group bands were replaced, as noted.
- Signature: the wanted line appears four times (opening, hint, peak, ending).
- Maker's notes: only the footer line.
- Phone at 390: the menu opens with 10 links, there is no sideways overflow, and the wanted line, search, subareas and the "(found)" hint are on the first screen.
- Reduced motion: the stamp has no animation.
- Scripting off: everything is shown.
- Files: no request failed. The hover writes into the blank (checked with "bikes").
- Hallmark lint: not re-run after the revision. The two runs were made on the draft.
