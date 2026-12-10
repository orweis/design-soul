# Score: Internet Archive (archive.org home page)

Opens with: a working tool (two searches: the Wayback Machine and the Archive's catalogue)
Body: story with a list inside (the story goes back in time; the list inside is Top Collections)
Scope: rebuild
Copy: may be rewritten; the owner's own sentences are kept wherever they exist (home page and About page)

## 1. Look

`look.js` on https://archive.org: `design-soul-4/before-*`. The live text dump was empty (the page renders in shadow DOM), so the text was read with a separate Playwright walk of the shadow roots (scratch: `r4-archive/home.txt`, `about.txt`). The provided full capture shows the real page ends at about 3,000 px; frames 4 to 7 of the strip are empty ground below it.

What I saw: a yellow fundraising banner fills the top quarter ("Please Don't Scroll Past This"). Under it the dark Archive bar with the columns logo and media links, a dark grey second bar of site links, a mid-grey band holding the Wayback Machine logo and URL field on a cream panel, then a white box: big columns logo, the one-sentence description, a row of nine coloured media icons with counts (1T, 53M, 17M ...), the catalogue search, and Archive News on the right. Then "New to the Archive?" help carousel, then "Top Collections": a wall of grey tiles, five across, each a real collection picture, title and item count. A thin grey "Terms of Service (last updated 12/31/2014)" bar sticks to the bottom of the window. Squint: one centred mass, consolidation 0.1, no figure. Phone: 59 px sideways overflow; the first phone screen is the banner, the Wayback panel and the columns logo; the catalogue search is below the fold.

### Material (ten facts, no adjectives)

1. The Wayback Machine lets you search "the history of more than 1 trillion web pages on the Internet" (home page).
2. It holds 53M texts, 17M videos, 14M audio, 4.7M TV, 1.5M software, 5.8M images, 298K concerts, 3.8M collections (home page media row).
3. "We began in 1996 by archiving the Internet itself ... no one was saving it." (About).
4. "We began archiving television programs in late 2000"; first public TV project: news around 11 September 2001; in 2009 TV news became searchable by captions (About).
5. "We began a program to digitize books in 2005 and today we scan 3,700 books per day in 22 locations around the world." Pre-1930 books download; modern books borrow (About).
6. Every item record carries two dates: the date of the thing (`date`) and the date it entered the Archive (`addeddate`). Principia, New York edition of 1846: record added 21 March 2006 (metadata API).
7. Items per year by `addeddate`, from the Archive's own search: 76 in 2001, 139,269 in 2005, 1,236,328 in 2009, 13,424,598 in 2020, 13,975,421 so far in 2026 (advancedsearch, 10 Dec 2026).
8. Search finds 130,272,696 items in all (advancedsearch, 10 Dec 2026).
9. Save Page Now: "Capture a web page as it appears now for use as a trusted citation in the future." (home page).
10. "Powered by online donations averaging about $14"; "a congressionally designated depository for U.S. Government documents"; "we avoid keeping the IP addresses of our readers" (banner, About).

Native object: the item record, a thing with two dates: when it was made and when it was saved. (On the web side, the capture: a URL at a date.)
Its states: not yet saved; saved on a date; borrowable; downloadable; and the web page that is gone everywhere except here.
The sentence only they say: "Like newspapers, the content published on the web was ephemeral - but unlike newspapers, no one was saving it."

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| Wayback Machine logo and URL field on its cream panel | amplify: the first screen's figure; the cream (#fcf5e6) becomes the page's "today" ground |
| Catalogue search with category select (All, Books/Docs, Text Contents, Radio, TV, Video, Audio, Software, Images, Live Music, Collections, Data, Web Sites) and Advanced Search link | carry: first screen, same order of options |
| Columns logo and INTERNET ARCHIVE wordmark (real SVGs from the page) | carry: header, same place |
| Dark Archive bar: Wayback Machine, Texts, Video, Audio, Software, Images; Donate with heart; Sign up / Log in; Upload | carry: header, one row |
| Second bar: About, Blog, Events, Projects, Help, Donate, Contact, Jobs, Volunteer | carry, moved: to the footer and the phone menu. Reason: the first screen gives the space to the two searches; every link stays reachable |
| Row of nine media icons with counts (1T ... 3.8M) | amplify: the first screen's second line, the counts set larger and dated |
| One-sentence description "Internet Archive is a non-profit library of millions of free texts, movies, software, music, websites, and more." | carry, verbatim |
| Archive News, three dated posts + More posts | carry, in "This week" |
| New to the Archive? help links (8) | carry, all eight, as a plain list in "This week" |
| Top Collections wall with real pictures and item counts (24) | carry all 24 as real pictures, regrouped by medium (see beats) |
| Yellow fundraising banner | retire as a banner, replaced by: the Donate link in the header (heart kept) and a full donate block in the ending, with the $14 fact. Reason: a seasonal campaign laid over the page, not part of the page's own design |
| Sticky "Terms of Service (last updated 12/31/2014)" | carry: footer, verbatim, date and all. It is an odd old date on a page about dates; regulars know it |
| Save Page Now form, Wayback apps and browser extensions, Archive-It links (in the Wayback menu) | amplify Save Page Now: it becomes the ending's working form; carry the apps and extensions links beside it |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| "Search the history of more than 1 trillion web pages on the Internet." | archive.org home | 10 Dec 2026 |
| "Internet Archive is a non-profit library of millions of free texts, movies, software, music, websites, and more." | home | 10 Dec 2026 |
| Media counts: Web 1T, Texts 53M, Videos 17M, Audio 14M, TV 4.7M, Software 1.5M, Images 5.8M, Concerts 298K, Collections 3.8M | home media row (alt text gives the names) | 10 Dec 2026 |
| 24 Top Collections with item counts (e.g. Government Documents (Worldwide) 18,639,749; RECAP 9,206,736; Internet Archive Books 5,762,556; Electric Sheep 876) | home, live text walk | 10 Dec 2026 |
| Archive News: "Celebrate “The Joy of the Public Domain” with the Internet Archive in January" (9 Dec 2026); "Are Frankenstein and Dracula in the Public Domain?" (7 Dec 2026); "Democracy’s Library Enriched with Addition of Local Government Documents" (1 Dec 2026) | home links (dates from blog URLs) | 10 Dec 2026 |
| 1996 start; "Like newspapers, the content published on the web was ephemeral - but unlike newspapers, no one was saving it." | archive.org/about | 10 Dec 2026 |
| TV from late 2000; 9/11 news the first public TV project; captions-search since 2009; "Like the Internet, television is also an ephemeral medium." | About | 10 Dec 2026 |
| Books from 2005; 3,700 books a day in 22 locations; pre-1930 download; modern books borrow through Open Library; most digitized books available to people with print disabilities | About | 10 Dec 2026 |
| "The Internet Archive, a 501(c)(3) non-profit"; "Our mission is to provide Universal Access to All Knowledge." | About | 10 Dec 2026 |
| "we avoid keeping the IP (Internet Protocol) addresses of our readers" | About | 10 Dec 2026 |
| Donations "averaging about $14" | home fundraising banner | 10 Dec 2026 |
| Save Page Now: "Capture a web page as it appears now for use as a trusted citation in the future." | home Wayback menu | 10 Dec 2026 |
| Items per year by addeddate, 2000 to 2026 (31 values; 1996 to 1999 are 0) | archive.org/advancedsearch.php, addeddate ranges | 10 Dec 2026 |
| 130,272,696 items found by search (`*:*`) | advancedsearch | 10 Dec 2026 |
| Newton's Principia, New-York, Daniel Adee, 1846 (first American edition); record added 2006-03-21; title page image n8 | item newtonspmathema00newtrich | 10 Dec 2026 |
| Five TV records of 11 September 2001 in "Understanding 9/11" (CNN Live at Daybreak, Today on WRC, Noticiario Hechos on AZT, Live With Regis and Kelly on WJLA, 9 Eyewitness News at 9am on WUSA); their records added August/September 2011 | items in collection 911 | 10 Dec 2026 |
| Wayback, columns logo and wordmark SVGs | inline SVG / data URIs on archive.org home | 10 Dec 2026 |

## 2. The idea

The one fact true here and of no rival: the Archive keeps things after they have gone everywhere else, and every record says when it was saved. (Fact 3 and 6. Libraries keep books; Google indexes today's web; only the Archive answers "what was there, and when?")

| Candidate (truth → what the page does) | Kind | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. Everything is shelved by medium → the page is a card catalogue, one drawer per medium, count on the label | layout | "It's a catalogue cabinet with a drawer for books, one for films ..." | yes: any library, HathiTrust, LoC | 5 (table, number, footer, phone, button; not quotation, empty state, last screen, picture, break) |
| B. Every holding is a real thing with a picture and a count → the page is built only from real covers; nothing drawn | material | "The whole page is the Archive's own covers, like a wall of record sleeves" | partly: any museum or streaming catalogue | 6 (picture, table, number, phone, break, footer; not button, empty state, quotation, last screen) |
| C. Everything has two dates, made and saved → the page goes back in time; every thing carries its dates | behaviour, with one drawing from real data | "You start at today with a search; as you scroll you go back through when the Archive started saving each kind of thing, to 1996, and the last screen asks you to save a page today." | no: only the Archive saves the web and dates the saves | 10 (table row = item with its two dates; button = Save stamps today; quotation dated; number dated "as of"; empty state = "not yet saved: save it now"; picture = a real item with made/saved dates; section break = a year on the time strip; footer = the Terms date; phone = years stack; last screen = Save Page Now, today again) |

This skill's habits the chosen idea uses, and the subject's reason for each:
- A time line: not a line down the left with dots. It is a horizontal strip of years at the top, drawn from the real items-per-year counts, used as the where-you-are marker. Reason: the Wayback Machine's own interface is a strip of years with capture bars; this is the subject's own device.
- File or log in mono: not used. One text face.
- Dark cut: not used; header and footer keep the Archive's own dark bar.
- Giant word: not used. The years are set at section-heading size, not enormous. The peak is a drawing to scale, not a word.
- No pictures: not this page. Real collection pictures, a real scanned title page, real TV thumbnails.

Two-frame sketches made for: C (time) and B (covers). `sketches/c-time-1`, `c-time-2`, `b-covers-1`, `b-covers-2`.
Chosen, and what it did with the middle frame: C. Its middle frame (Top Collections) became a list of real covers where each row carries its count "as of" today and the group heading is the year: the dull reference block reads as "what is being added now". B's middle frame failed: it had to pair help links with unrelated covers, which says something false.

## 3. The rules

- Shape: the year strip, 1996 to 2026, 31 slots with a bar for each year's items added; every section hangs from one slot of it.
- Behaviour: things are dated. Every item, count and post carries its date; scrolling moves the reader back along the strip, and the last screen returns to today.
- Limit: one family (Atkinson Hyperlegible Next); the Archive's own logos and media icons are the only icons; no cards with shadows, no gradients, no stamps, no mono, no carousel.
- Signal (colour and its one meaning): Wayback red #ab2e33 means "the moment you are looking at" (today's date, the year the strip marks). Links and buttons stay the Archive's blue (#194880 for text-safe contrast); the Wayback logo keeps its own red.
- Voice, with one sentence in it: a librarian's plain present tense, with the date. "In 2005 the Archive began scanning books. Today it scans 3,700 a day."
- The one place the rules break: the peak. The strip's thin bars become one solid field: 1 trillion web pages drawn as one square against all 130 million items as another, to scale; the only large solid shape on the page.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | today's date in red over the Wayback search ("see a page as it was saved") and the catalogue search; the strip marked at 2026 |
| Navigation and its smallest control | the strip is the second navigation: each year slot with a section is a link; the red marker is the smallest control |
| Where-you-are marker (long pages) | the sticky strip under the header, red slot = the year of the section in view |
| Section headings | each section heading begins with its year: "2026 · Being added now", "2005 · Books", "2000 · Television", "1996 · The web" |
| Break between sections | the year changes; a hairline from the strip is not repeated; distance plus the year heading |
| List or table row | a collection: real picture, name, count "items as of 10 Dec 2026" (date said once at the group head) |
| Buttons and links | Archive blue; the Save button says "Save page now" and reports the date it would stamp |
| Numbers and data | dated once per group ("Counts read 10 December 2026"); the per-year bars are the data drawing |
| Pictures | real items, each captioned with its two dates: made, and added to the Archive |
| Quotations and proof | the Archive's own sentences from About, set as the year's text; no third-party quotes exist on the old page |
| Footer | site links, and "Terms of Service (last updated 12/31/2014)", the page's last date |
| Phone layout | the strip shrinks to a one-row scale of years with the red marker; sections stack; covers two across |
| Last screen | Save Page Now, today again: the strip's marker returns to 2026, the first screen's question answered by an action |

## 4. The score

### The story

1. Once a page you relied on was there; then the site changed, or closed.
2. Every day people come looking for a book, a broadcast, a program or a page that exists nowhere else now.
3. Until the Internet Archive kept a copy, and dated it: more than 1 trillion web pages, 53 million texts, 17 million videos.
4. Because of that, today it is still being added to, collection by collection (13,975,421 items so far this year); and it reaches back: books from 2005, television from 2000.
5. Until finally you reach 1996, when nobody was saving the web, and see its size against everything else the Archive holds.
6. Ever since, the question "what was there?" has a second half: save what is here now.

Source sections cut or merged, and why:
- Fundraising banner → merged into the ending's donate block (sentence 6) and the header link.
- Second link bar → footer.
- Big columns logo in the white box → cut at that size; the logo stays in the header. It repeated the header mark and was a second figure.
- "New to the Archive?" carousel → merged with Archive News into "This week" (sentence 2), as a plain list: a carousel hides six of eight links.
- Top Collections → sentence 4, the list inside.

Reference blocks: Top Collections (24) is carried in the idea's shape: grouped by medium under "2026 · Being added now", counts dated. Help links compressed into one calm list. Media counts carried in the first screen.

### Beats

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | – | orient | header + strip; marker at 2026 (introduced) | logo, media links | – | dark bar + white strip | dense | – | 0.1 | strip sticks |
| 1 | 3 | promise (tool) | today's date in red; Wayback search = "as it was" | Wayback logo and URL field on cream | right third of the cream panel, full height | cream | open | wide | 1 | media counts row sits on the panel's lower edge, crossing into white |
| 2 | 2 | orient | dated news, this week; help as a list | three dated headlines | left margin column empty | white | dense | medium | 0.5 | shared left edge |
| 3 | 4 | show (the list) | "2026 · Being added now"; marker 2026; each row dated as of today; one exception: the largest collection drawn larger | Government Documents (Worldwide) row, large | between groups | white | dense | medium | 1.5 | the year heading of the next beat changes to 2005 |
| 4 | 4 | turn | marker leaves 2026 for 2005 (repeated, moving) | Principia 1846 title page, real scan, large | right half beside the type | white | open | close | 1 | the year changes |
| 5 | 4 | show | 2000: TV; five real 9/11 records with aired/added dates | row of five real thumbnails at true size | above and below the row | white | open | medium | 0.8 | the year changes |
| 6 | 5 | silent | 1996; one sentence | "no one was saving it" | the whole screen around one sentence | white | silent | wide | 0.8 | the sentence leads into the drawing |
| 7 | 5 | peak | strip's bars become one solid field (transformed) | the 1 trillion square against the 8 px square of 130 million items | right of the square, the small square alone in white | white with ink field | open | wide (to scale) | 1.2 | the square's edge, then a cut back to cream |
| 8 | 6 | return | marker back at 2026 (resolved); Save Page Now | Save Page Now field on cream, same position and size as the Wayback field | right third of the cream panel | cream | open | wide | 1 | footer |
| F | – | – | Terms (last updated 12/31/2014) | links | – | dark | dense | – | 0.3 | – |

Turn is beat: 4. Kind of turn: time. The page stops being today and starts going back; the strip's marker leaves 2026 for the first time.
Peak is beat: 7. Kind of peak: the one picture at full width, a drawing to scale from the True list.
Silent beat: 6, one sentence from the About page.
First frame and last frame, as a pair, at the same weight: frame 1 is the cream panel, red date "Wednesday 10 December 2026", the Wayback logo, "See a page as it was." with the URL field. Frame 8 is the same cream panel, same red date, same field position and size: "Save a page as it is." with the Save Page Now field, and donate beside it where the catalogue search stood.

### For a list page, in place of the story and the beats

The list inside (Top Collections):
The row: picture 88 px square (the real collection image, contained on a pale tile), name 18 px, count 16 px tabular "18,639,749 items". Eye lands on the picture, then the name. Gap inside a row 16 px; between rows 24 px.
The groups: Texts and documents; Television and film; Audio; Software; Data and images. Gap between groups 64 px (2.7× rows). A group starts with its name at 20 px, no rule.
The opening: real entries; no promise.
The one exception, and the rule that picks it: the collection with the most items is drawn first and twice the size. Today that is Government Documents (Worldwide), 18,639,749.
The ends: begins with the dated line "Counts read 10 December 2026"; ends with "All collections" link.

### Space

First-screen studies made (three arrangements), and the one chosen: see section 5.
Grid: 12 columns in 1312 px (64 px gutters). Lines: column 1 (x=64), column 6 (x≈610), column 8.
Distance tiers: 8 / 24 / 144 px (inside, between units, between sections).
Type stance: two sizes far apart for headings (year headings 56 px over 18 px text), calm otherwise; body 18 px; small 15 px.
First screen: figure = Wayback logo + URL field; emptiness = right third of the cream panel; order of seeing: Wayback field, date line, catalogue search.

### What the visitor is shown

The one picture only this subject could have: the drawing to scale: more than 1 trillion web pages as a square, beside every other item the Archive holds (130,272,696) as an 8 px square. Built from the True list.
Real views of the thing itself, and where each sits: the Wayback search working (first screen); 24 real collection pictures (beat 3); the 1846 Principia title page scan (beat 4, before the midpoint); five real 9/11 TV thumbnails (beat 5).
Proof marks kept (logos, badges, faces), as real files: the old page has no customer marks or badges; the Archive's logo, wordmark, Wayback logo and media icons are real files.
Medium and line: flat SVG and CSS from data, one ink and one red, no strokes over 1 px except the bars.
Palette: white, cream #fcf5e6, ink #222, red #ab2e33.
Crop and frame: real pictures at their own proportions, never cropped to fit; collection images contained in square tiles.
Never in them: generated imagery, faces made up, redrawn logos, text inside drawings except axis years.

First-screen studies (`studies/study-1..3-*`, compared in `studies/studies-compare.png`):
1. Figure left (Wayback logo, field, catalogue search stacked on columns 1-7), emptiness the right five columns, counts across the bottom: consolidation 0.49, 2 masses. Chosen.
2. Figure right, description and counts bottom-left: 0.39, 3 masses; two figures competing.
3. Figure across the top, search and counts across the bottom: 0.56 but 3 masses and the middle band empty with nothing in it; read as a page that had not loaded.
Kept study 1. Its right field is a planned emptiness, not a picture; this is the weakest choice on the page (see summary).

## 5. Build

Rough pass (whole page, real headings, blocks at true size): `studies/rough-*`. The strip showed: (a) the 2005 heading orphaned at the foot of frame 4, its text centred against a 1,350 px scan and pushed into frame 5; fixed by capping the scan at 760 px and hanging the text from the top; (b) a 417 px band in frame 7: it is the field round the 8 px square at the peak, which is the point, so kept, and the silent beat's approach cut from 220 to 168 px; (c) the strip carried no year labels, so the turn could only be found by reading; labels added under 1996, 2000, 2005, 2026. Nothing moved between sections: the order held.
Phone fix: the grid's bare 1fr let the form's min-content push the column to 480 px; changed to minmax(0, 1fr). Catalogue select narrowed on the phone.

Builder: Hallmark 2.0.0, custom route (`theme.mjs scaffold archive --custom`), stamp and critique line at the top of `after4/style.css`. Spent list read before the rules: the page avoids cream-and-serif (the cream is the Wayback panel's own, with a sans), mono labels, stamps and eyebrows. Face checked clear with `theme.mjs check --face`.

| Builder finding | Why the subject wins |
|---|---|
| 58: 128 words on one screen; 824 words on the page (450 max) | The words are the Archive's: its 24 collection names with counts, eight help links, three news headlines. List content is the page (builders.md). Collection names `copy: verbatim`. |
| 59: 10 sections (6-9) | The score's beats; the holdings row is a crossing, not a section. |
| 59: smallest gap 18 px | That is the holdings row crossing the panel's edge, on purpose (the first screen's hand-over). |
| 78: section heads 27 px under a 40 px hero head | Year headings are 56 px; the 27 px is the topic word beside the year. Kept. |
| 39b: controls 69 px tall | The Wayback field is the first screen's figure; the old page's field is also oversized. |
| F4: two filled buttons in the hero | "Go" (Wayback) and "Search" (catalogue): the old page has both searches in its first screen; the catalogue's button is outlined, not filled, the lint reads its border as fill. |
| 49b: help links wrap at 1024 | Owner's link labels, verbatim. |
| 25: 34ch measure on the peak's caption | Caption beside the 8 px square, a caption measure. |
| F15: three column gaps | The 64 px gap at the peak separates the two squares; it is part of the drawing. |
| 26b: no :disabled styles | No control on the page is ever disabled. |
| 7b / 22: pure white and zero-chroma neutrals | Fixed: neutrals tinted 0.002 toward the cream hue. Remaining 7b is on the tokens file's accent ink, left. |
| 19: dash in copy | The About page sentence uses " - "; restored to the owner's hyphen. |
| 63: middle-dot strings | Fixed: captions use line breaks, app links are lists. |
| 26a: focus ring on dark bar; year links | Fixed: white ring on dark grounds; year bars get a 28 px hit area. Not re-linted after the hit-area change. |

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| rough | Wayback logo is the figure; field and catalogue search second and third; right half empty | orphaned 2005 heading; peak visible in frame 7; frames 2-6 one white texture | scan capped, text hung from top, strip labels |
| build 1 | same; consolidation 0.43, 3 masses | 9 frames; turn findable only by the year headings | phone grid overflow found in mobile capture; fixed |
| build 2 (final) | same; consolidation 0.45; 7 masses counted (the nine count cells merge as one row by eye) | peak square frame 7; frames 1 and 8 a cream pair; 2 to 6 all white, open-to-dense range 0.21 | catalogue select narrowed on phone, strip hit areas |

Self-check (not fresh eyes; I made the page): Q2 the idea is visible in frames 1 (date, strip), 4-7 (years, two dates on each picture, the peak) and 8; frame 2-3's news and help lists could sit on any site. Q3 frame 1 figure: the Wayback logo and field; frames 3 and 5 have one dominant (Gov Docs tile, the title page); frame 4 (the collection list) has none. Q6 the strip moves on scale more than ground: frames 2 to 4 are interchangeable white lists; the turn (frame 5, 2005) is readable only through its large scan; the peak (frame 7) is unmistakable. Q7 frame 8 answers frame 1 at the same weight: same panel, date, logo, field, headline size.

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | composed (barely); overall 6; better than the old page | 1. Show a real web page in the 1996 chapter (a Wayback capture) beside the trillion block; tie the small square to the block. 2. Replace the two-column thumbnail directory with one full-width ranked list with count bars; put the year chart beside each year heading. 3. Finish pass: Donate not blue, no slashed zeros, cream not cutting the stat box, stats unboxed with web pages first and largest, no maker's notes, "More posts" as a link, phone placeholder clipped | the bookend "See a web page as it was." / "Save a web page as it is." | see Revision 1 below |

### Revision 1 (draft captures kept in `design-soul-4/draft/`)

First screen first:
- The nine counts left their bordered box below the panel and became a ranked column in the panel's right four columns, the field the critic called unused width: "Held today", 1T web pages set at 64 px, then the media in size order, collections last because it is not a medium, "As of 10 December 2026." The cream panel now ends below everything, so no seam cuts the counts. Consolidation fell from 0.45 to 0.25 (masses 4): the right field is now a column and not emptiness; the squint still has the Wayback logo as figure.
- Catalogue placeholder shortened to "Search" (it was clipped on the phone; the label for screen readers is unchanged).

Change 2, made:
- "2026 · Being added now" was wrong about the counts (they are all-time); renamed "2026 · The collections, today". The two-column grouped directory, the Government Documents photo panel and the empty left shaft are gone. All 25 collections are now one full-width ranked list: 48 px picture, name, a horizontal bar of its item count drawn to scale, the count. The largest bar is ink; the rest grey. Counts are archive.org's own, dated in plain words in the intro.
- Each year heading (2026, 2005, 2000, 1996) now carries a small copy of the masthead year chart with that year in red, so the motif runs down the page (hidden on the phone, where the sticky strip does the same job).
- Declined in part: the critic asked for Government Documents as "the one red bar". Red on this page means only "the moment you are looking at"; the exception is drawn in ink instead.

Change 1, made in part:
- A real Wayback capture image could not be fetched: every connection to web.archive.org failed from here. I did not draw, rebuild or imitate one. Instead the trillion block now holds two real records, set as type: the item `IA-000001-c` (file IA-000001.arc.gz, "Crawldata from Alexa Internet ... to 26 October 1996", 2,452 files, 36 GB, record added 13 July 2012; from archive.org/metadata), and the Wayback Machine's capture of www.archive.org on 26 January 1997 at 04:58:28 (from archive.org's wayback/available API), linked to the capture. Both use the double-date caption.
- The 8 px square is now tied to the block's edge with a 64 px rule at its level, and its caption says it is drawn at the block's scale.

Change 3, finish:
- Donate button: ink, not blue. Apps and extensions links: ink, not a column of blue.
- "More posts" is now a link (a selector bug had set it as a headline).
- Maker's notes: "Holdings as shown on archive.org" deleted; the peak's note rewritten for the visitor: "A web page and a catalogue item are different things; this compares how many, not how big. Counts on 10 December 2026."
- Dash: the owner's hyphen is now an en dash, as the critic asked. Hallmark rule 19 (no dashes) is overridden: the sentence is the owner's.
- Declined: slashed zeros. They are the default 0 in Atkinson Hyperlegible Next, a face drawn for low-vision readers to tell 0 from O; the face was chosen for that reason (the Archive serves readers with print disabilities). I tried the font's stylistic alternate (`salt`): it removed the slash at regular weight but not at bold in the Google-served file. Changing the face would undo a reason from the subject. The headings are the same face; they look different only because "1996" has no zero.
- Not taken from section 12: the old page's full-colour media icons (the site serves them as black SVGs; colouring them would be my invention) and the large columns emblem as a figure (it would be a second figure beside the Wayback logo).

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| revision 1 | Wayback logo still the figure; the right field now holds the 1T column; consolidation 0.25 | frames 2-4 now one ranked chart instead of a pile of thumbnails, density range 0.17; year chart visible beside every year heading; peak 7 with records in the block; 8 frames, cream pair at 1 and 8 | as listed above |

## 8. Finish and summary

True: every number on the page is on the True list with its source and date; counts carry "10 December 2026" at group heads; the drawing's caption says count, not size. No placeholders. No made pictures. Logos are the site's own SVGs, unaltered except the removed 1em width/height attributes.
Kept: all Keep items present or moved with a named replacement (second link bar → footer and phone menu; fundraising banner → header Donate and the ending's donate block). Old first-screen links: Wayback, Texts, Video, Audio, Software, Images, Sign up, Log in, Upload, Donate in the header; About ... Volunteer in the footer and the phone menu (not the new first screen on desktop: a recorded loss). Terms line kept verbatim.
Readable: text contrast computed (link blue 7.1:1 on white, 6.5:1 on cream; red 6.6:1 / 6.1:1; muted 5.3:1+). Focus rings on all links; white on dark grounds. Phone: no sideways scroll, header one row with a menu that reaches every header and footer link. No motion except the marker's state change; nothing is hidden with reduced motion.
Whole: renders from `after4/` (assets local; only the Google font is remote). Hallmark lint run (counts in summary). No gaps that frame nothing except the peak's field, which frames the 8 px square.

The idea in one sentence: everything the Archive holds has two dates, made and saved, so the page goes back along the years the Archive began saving each kind of thing (today, 2005 books, 2000 television, 1996 the web) and ends by saving a page today.
Rules: shape, the 31-year strip drawn from real items-per-year; behaviour, everything dated, scrolling moves the red marker back; limit, one face, the Archive's own marks only, no cards, stamps, mono or carousels; signal, Wayback red = the moment you are looking at; voice, a librarian's plain present tense with the date.
Story: the six sentences in section 4. Turn at 2005 (time); peak at the web drawn to scale (frame 7); silent beat 1996; ending Save Page Now on the first frame's panel.
Kept, cut or merged, and why: see Keep table and section 4. Cut: the big columns logo in the white box (a second figure repeating the header mark); the help carousel became a list (it hid six of eight links).
What fresh eyes said, and what changed: round 1 said "composed", only just; overall 6; better than the old page; protect the see/save bookend. Changes made: counts moved into the first screen's right field and unboxed; the directory became one full-width ranked list with count bars; the year chart repeats beside each year heading; real 1996 records set in the trillion block, and the small square tied to it; finish fixes. Declined: a real Wayback capture image (web.archive.org was unreachable, so none was drawn or imitated), a red bar for the largest collection (red keeps its one meaning), and removing the slashed zero (the face's legibility glyph). The second critic has not reviewed the revision yet.
Made pictures and their prompts: none. Pictures are real (24 collection images, Principia title page scan, five 9/11 TV thumbnails, the Archive's logos and media icons) or drawn in code from real counts (the strip, the peak squares).
Not checked, placeholders, and what I am unsure of: web.archive.org could not be reached from here, so the Wayback and Save Page Now forms' target URLs (`/web/*/<url>`, `/save/<url>`) are from knowledge of the service, not tested; the catalogue form's `sin` values are guessed from the old select's labels and not tested; `addeddate` on TV items equals air date for some records, so the per-year bars mean "by the date each record says it was added", which may differ from upload date; the 1T/130M ratio compares unlike units (said on the page); TV thumbnails are 180 px originals shown at about 240 px and are soft; no screen reader pass;  the right five columns of the first screen are empty cream, which a critic may read as unfinished; frames 2-4 are one white texture.
