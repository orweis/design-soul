# Plan: Project Gutenberg home (concept)

## Storyboard

| # | Question the reader has now | Answer | Evidence shown | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | Where am I, can I search, can I give? | Logo, Donate, nav | Logo as captured; Donate + PayPal form; About ▾ submenu | Blue bar with the logo tile, as now | medium | — |
| 0b | Is the site working? | The volunteers' notice | "WE'RE BAAAACK!!!! …" verbatim, Newsletter link | One strip, ink on white | loud (the exception) | — |
| 1 | What is this and can I find my book? | A library of 79,824 free eBooks; search | h1 fact, "No fees, no registration, completely free.", search form, No. 1 (Dec 1, 1971) and No. 80012 (Dec 3, 2026) | Headline + full-width search, then the two ends side by side | loud | Are they still adding books? |
| 2 | What's new? | Ten entries released Dec 3, 2026 | Numbers, covers (small), titles, authors, languages | The release sheet: packed rows | medium, slow to read | And the famous ones? |
| 3 | Do they have the classics? | Most popular, with their numbers | Ten real covers, large; No. 1342 etc. under each | A shelf of covers, cover-led | loud (pictures) | How else can I browse? |
| 4 | How else can I browse? | Main categories, reading lists, search options | Nine category names; links | A typeset list in columns | quiet | Who makes this? |
| 5 | Who runs this, is it really free? | Project Gutenberg facts | 100% Free; No Apps Required; 55+ Years since 1971; Volunteer-based; late CEO Dr. Greg Newby; stickers; Donate | Definition list, large terms | medium | How do I read / help? |
| 6 | How do I read these, and how can I help? | Get help / How to help | Reading Options & Kindle, FAQ, Help; Distributed Proofreaders, Fix and improve, LibriVox | Two plain columns | quiet | — |
| 7 | Ending | Useful links, newsletter, audio books, social, feeds, legal, host; the latest entry line | All current footer content; "Latest eBook: No. 80012, Dec 3, 2026" | Footer of lists on paper-2, closing with the latest number | quiet, returns to the idea | — |

Nine parts with the bar and notice (Hallmark: six to nine).

## Copy (changed lines listed in review.md and summary.json)
- h1: "A library of 79,824 free eBooks" (was "Project Gutenberg is a library of 79,824 free eBooks"; the name is in the logo and the title; 7-word limit).
- Sentence: "No fees, no registration, completely free." (from the check list, verbatim minus "100% Free -").
- Search: placeholder "Quick search", button "Go!" (as now), label "Search books" (as now, aria).
- Two ends: "No. 1 · …" no middle dots: "No. 1" / "Dec 1, 1971" / "The Declaration of Independence by Thomas Jefferson"; "No. 80012" / "Dec 3, 2026" / "Corografia portugueza … by António Cândido". Author of 80012 is from its book page.
- Section heads: "New releases" + "Released Dec 3, 2026"; "Most popular"; "Main categories"; "Project Gutenberg"; "Get help" / "How to help"; footer heads as now.
- Links "find more" become "All new releases" and "All popular books" (same hrefs).
- All other lines verbatim.

## States and ordinary places
- Search: focus, hover, active; empty submit goes to the site's search page (server behaviour, unchanged). No-results line specified in intent, lives on the results page (not built).
- Missing cover: each cover sits on a white mount with the number visible; if the image fails the number and title remain (alt is the title).
- Long title: rows wrap; titles truncated only in the hero's No. 80012 line (full title in the sheet).
- Ordinary place where the idea must reach: the footer "Latest eBook: No. 80012, released Dec 3, 2026" and the popular covers' "No. 1342" lines.
- Favicon: the site's own. Title: "Free eBooks | Project Gutenberg" (as now).

## Assets
| Asset | Source | Use |
| --- | --- | --- |
| `assets/pg-logo.jpg` | captured from `/gutenberg/pg-logo-new.jpg` | header, as is |
| `assets/favicon.ico` | captured | favicon |
| `assets/ibiblio-logo.png` | captured | footer host mark |
| `assets/covers/pg*.jpg` (20) | captured from `/cache/epub/<n>/pg<n>.cover.medium.jpg` | sheet thumbnails, popular shelf |
| Generated images | none | — |

## Motion
None authored.
