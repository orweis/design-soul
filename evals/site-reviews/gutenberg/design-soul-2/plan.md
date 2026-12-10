# Plan: Project Gutenberg home (round 2)

Builder: Hallmark 2.0.0, custom route (bespoke page from a live URL with no source; built from scratch with the old page as inventory). Stamp carries `copy: verbatim`. No theme dealt.

## Storyboard

| # | Question now | Answer | Evidence | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | Where am I? | The bar | Logo (240 px tile), About ▾, Frequently Downloaded, Main Categories, Reading Lists, Search Options, PayPal, Donate | Blue bar as live | quiet | — |
| 1 | What is this? | Project Gutenberg is a library of 79,824 free eBooks | Owner's h1; "No fees, no registration, completely free"; search; the volunteers' notice; No. 1 and the ten newest on the shelf | Full-bleed engraved hall, type centred in the vault, real covers on an ink ledge along the foot | loud | what are those books? |
| 2 | What came in this week? | New Releases | Ten titles, authors and numbers (from the live page's links); "find more" | A numbered list on paper, two columns, numbers on gilt labels | quiet, reading pace | what do most people read? |
| 3 | What do people read? | Most Popular | Ten covers with numbers, titles, authors; "find more" | Dark cloth bay, large covers, gilt labels (from sketch B) | loud | how else can I browse? |
| 4 | How else can I find a book? | Main categories | Nine category links | Typeset list in three columns on paper, no icons | quiet | who makes this? |
| 5 | Who makes this, and is it really free? | Project Gutenberg (the owner's check list) | ✓ 100% Free …, ✓ No Apps Required …, ✓ 55+ Years …, ✓ Volunteer-based …, ✓ late CEO; "New this month: we're giving out stickers!"; Donate + PayPal | The check list verbatim beside the stickers slip and the Donate actions | medium | can I help? |
| 6 | Can I help? | How to Help | "Distributed Proofreaders welcomes new volunteers … just a page a day will help!", errata, LibriVox | The shelf engraving (generated) with the owner's sentence "just a page a day will help!" set large | medium | where's help for me? |
| 7 | I need help reading | Get Help | Three help links | Plain list | quiet | — |
| 8 | Ending | Footer | Useful Links, Monthly Newsletter, Audio Books, Our Social Media, Feeds of New Books, legal links, ibiblio, latest number label | Lists on paper-2, closes on "Latest eBook: No. 80012" label and the logo small | quiet | returns to the shelf's open end |

Ending returns to the idea: the footer ends on the shelf's open end, the newest number.

## Copy (owner's words unless listed in `review.md` as changed)
All copy from `before/before-text.txt`. Headings kept in the owner's case: New Releases, Most Popular, Get Help, How to Help, Useful Links, Monthly Newsletter, Audio Books, Our Social Media, Feeds of New Books. "find more" kept. New lines written by the lead: shelf labels "No. 1", "Dec 1, 1971", "No. 80012", "Dec 3, 2026" (tier 2 facts from book pages); section head "Main Categories" (from the nav); "Latest eBook: No. 80012, released Dec 3, 2026." in the footer.

## Images
| Image | Source | Where |
| --- | --- | --- |
| Library hall engraving | generated, `work/hall.png` → `assets/hall-1536.webp`, `hall-900.webp` | hero |
| Bookshelf engraving | generated, `work/shelf.png` → `assets/shelf-1200.webp` | How to Help |
| 21 covers | captured from gutenberg.org `/cache/epub/` (20 from round 1, No. 1 fetched 10 Dec 2026) | hero shelf, Most Popular |
| Logo, favicon, ibiblio | captured | bar, footer |

## States and ordinary places
Search focus and submit (real GET). Hover/focus on every book (the authored lift). Missing image: covers have a cloth-coloured box with the title in alt; hall falls back to paper. Footer: latest-number label (named ordinary place). 404 and no-results: specified line only (they live on the site).

## Motion
The book lift on hover/focus, transform only, 160 ms; none under reduced motion.
