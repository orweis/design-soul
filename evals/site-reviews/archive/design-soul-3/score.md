# Score: Internet Archive (archive.org home page)

Kind of page: narrative, with a working tool for a first screen (the visitor's habit is to search before anything else)
Copy: may be rewritten, but every fact comes from the True list; the owner's own sentences are used where they exist

## 1. Look

`look.js` on the live page failed in its DOM readings (the page is almost all shadow DOM, so no text blocks are visible to the script). Ran a copy with one guard added (`body` size defaults to 16 when no text is found) from the scratchpad; the pixel readings, squint and strip are real, the type readings are empty. Text was pulled with a separate script that walks shadow roots. Output: `design-soul-3/before-*`.

What the capture shows: a yellow donation banner takes the top quarter ("Please Don't Scroll Past This"). Then the black bar with the columned-building logo and media links, a grey band with the Wayback Machine logo and URL box, a white card with the big columns logo, the one-sentence definition, nine coloured media icons with counts, the archive search, and Archive News on the right. Then "New to the Archive?" help links, then a grid of 25+ "Top Collections" tiles (grey cards, thumbnail, count). The strip: two frames of content, then eleven near-white frames (lazy-loaded tiles that never arrived). Readings: largest quiet rectangle 0.05, consolidation 0.10 (crowded), ground changes 4, mobile overflow 59px.

### Material (ten facts, no adjectives)

1. The Wayback Machine has saved more than 1 trillion web pages (home page, about page).
2. Every saved web page has an address with a 14-digit timestamp, year to second: `web.archive.org/web/19970126045828/http://www.archive.org:80/`.
3. The oldest copy of archive.org's own home page the Wayback Machine returns is 26 January 1997, 04:58:28 (availability API, asked for 1 Jan 1996).
4. It began in 1996 by archiving the web, which "like newspapers ... was ephemeral, but unlike newspapers, no one was saving it" (about page).
5. Holdings by kind on the home page: web 1T, texts 53M, video 17M, audio 14M, TV 4.7M, software 1.5M, images 5.8M, concerts 298K, collections 3.8M.
6. Collections are counted in items: US Government Mirrored Documents 4,751,728; Radio News Archive 3,828,627; Thingiverse Archive 2,637,507 (and 40 more on the home page, the set rotates per load).
7. Save Page Now: "Capture a web page as it appears now for use as a trusted citation in the future."
8. It is funded by donations averaging about $14; it does not charge for access, sell user information, or run ads (donation banner).
9. A single copy of the collection occupies 200+ petabytes, and it stores at least two copies of everything (about page).
10. It is a 501(c)(3) non-profit and a congressionally designated depository for U.S. Government documents (about page).

Native object: the capture: a page at an address, frozen at a 14-digit moment.
Its states: not yet saved / saved once / saved many times across years / gone from the live web but still in the archive.
The sentence only they say: "Search the history of more than 1 trillion web pages on the Internet." And, in a different key: "Please Don't Scroll Past This."

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The Wayback Machine URL box near the top | carry: first screen, the largest control on the page |
| The Wayback Machine logo (red and black condensed letters) | carry: the site's own inline SVG (sharp at any size; revision 1 replaced the soft PNG) beside the URL box |
| The columned-building logo and "Internet Archive" name | carry: the real building SVG plus the site's own serif INTERNET ARCHIVE wordmark SVG (restored in revision 1), in the black bar |
| The black top bar with media-type links (Web, Texts, Video, Audio, Software, Images) | carry |
| Archive search with a media filter ("All") | carry: in the first screen under the Wayback box |
| The row of media types with their counts (1T, 53M ...) | carry: same icons (the real SVGs), same counts, in ink instead of nine colours; colour retired, replaced by the counts set larger and the one red signal |
| Archive News, three latest posts | carry, beside the search in the first screen as before |
| "New to the Archive?" help links | carry, moved down next to Save Page Now (where a newcomer arrives after the story) |
| Top Collections with item counts and their thumbnails | amplify (revision 1): the collections filed by the second each was created on archive.org, with the archive's own thumbnails and a bar for each count |
| Advanced Search link under the search | carry (restored in revision 1) |
| "Please Don't Scroll Past This" yellow donation ask | carry at the top as a one-line strip, amplify at the end as a whole yellow screen that answers it |
| The plain, earnest, slightly wry voice | carry |
| The dense, utilitarian feel; everything reachable from the first screen | carry in the first screen; the rest of the page opens up |
| Terms of Service (last updated 12/31/2014) in the footer | carry |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| "Search the history of more than 1 trillion web pages on the Internet." | archive.org home page | 2026-12-10 |
| Media counts: 1T, 53M, 17M, 14M, 4.7M, 1.5M, 5.8M, 298K, 3.8M (web, texts, video, audio, TV, software, images, concerts, collections) | home page | 2026-12-10 |
| "Internet Archive is a non-profit library of millions of free texts, movies, software, music, websites, and more." | home page | 2026-12-10 |
| Archive News titles: "Celebrate "The Joy of the Public Domain" with the Internet Archive in January"; "Are Frankenstein and Dracula in the Public Domain?"; "Democracy's Library Enriched with Addition of Local Government Documents" | home page | 2026-12-10 |
| Help links: How to search the archive; How to download files; Listening to music on the archive; How do I find old web pages?; How to upload to the archive; Print disability resources | home page | 2026-12-10 |
| Collection counts (12 used): US Government Mirrored Documents (Citizen Collection) 4,751,728; Radio News Archive 3,828,627; Thingiverse Archive 2,637,507; U.S. State Department 1,878,456; The PastPages News Homepage Archive 1,673,904; Arxiv.org 1,076,003; Miscellaneous Podcasts 838,308; Microfilm 609,194; JSTOR Early Journal Content 452,031; University of Toronto 412,107; 78 RPMs and Cylinder Recordings 334,166; Internet Arcade 2,663 | home page (rotating set) | 2026-12-10 |
| "Capture a web page as it appears now for use as a trusted citation in the future." | home page, Save Page Now | 2026-12-10 |
| Donations average about $14; no charge for access, no selling user information, no ads; "independent nonprofit" | home page donation banner | 2026-12-10 |
| "Please Don't Scroll Past This" | home page donation banner | 2026-12-10 |
| Began in 1996 by archiving the Internet; "Like newspapers, the content published on the web was ephemeral - but unlike newspapers, no one was saving it." | archive.org/about | 2026-12-10 |
| Mission: "Universal Access to All Knowledge" | archive.org/about | 2026-12-10 |
| 56 million books and texts, 13 million audio recordings, 15 million videos, 5.3 million images, 1.3 million software programs, 1 trillion web pages | archive.org/about (differs from home counts; used only with "about page" attribution) | 2026-12-10 |
| 200+ petabytes for one copy; at least 2 copies of everything | archive.org/about | 2026-12-10 |
| 501(c)(3); congressionally designated depository for U.S. Government documents | archive.org/about | 2026-12-10 |
| Collection creation stamps (metadata `publicdate`): 78rpm 20051214124316; microfilm 20060725131051; university_of_toronto 20061207003904; jstor_ejc 20130213031928; arxiv 20130615190344; internetarcade 20140806062846; state-department 20151201015435; pastpages 20170807184801; radio 20200214225113; thingiverse 20201230210425; podcasts_miscellaneous 20220526200141; usgovernmentmirrors 20250302055337 | archive.org/metadata/<id>/metadata | 2026-12-10 |
| Collection thumbnails (12) | archive.org/services/img/<id>, the archive's own images | 2026-12-10 |
| Captures of archive.org: 19970126045828, 20061209234301, 20161211000042, 20261206051604 | archive.org/wayback/available API, closest to 1996-01-01, 2006-12-10, 2016-12-10, 2026-12-10 | 2026-12-10 |
| Terms of Service (last updated 12/31/2014) | home page footer | 2026-12-10 |

## 2. The idea

The one fact true here and of no rival: every page it holds carries the exact second it was saved, and it has been saving since 1996. No other library's native object is a timestamp.

| Candidate (truth → what the page does) | Kind: layout / material / behaviour | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. Every saved page carries the second it was saved → every block on the page is stamped and hangs on one time axis from 1996 to today | layout + behaviour | "The page is a timeline of saves: each part wears the date it was saved or counted, and the page runs from the first copy in 1997 to today." | No: Library of Congress, Google Books and Wikipedia do not stamp captures | 9 (table: dated ledger; button: Save makes a stamp; quotation: their own about-page line, dated; number: counted-on date; empty state: the blank stamp for the next save; picture: none needed, captures are links; break: a tick on the axis; footer: last updated 12/31/2014 as found; phone: axis turns vertical; last screen: the axis ends at today with an empty tick). Weak on "picture". |
| B. The holdings are counted → the page is the archive's count, a ledger of numbers set large | material | "The page is a counting book of what the library holds." | Partly: any big library can count | 6 |
| C. Nothing is thrown away → old versions stay visible under new ones (the 1997 line under today's) | behaviour | "The page keeps its earlier versions showing through." | No | 5 (strong in the first screen, strained on a ledger and a form) |

Two-frame sketches made for: A and B (`sketches/a.html`, `a.png`, `b.html`, `b.png`; middle frame = the collections list, the dullest content).
Chosen, and what it did with the middle frame: A. In B the collections list is a plain list any library could have. In A it is the same list but it now belongs to a moment ("counted 10 December 2026") and to the axis that ran through the first screen; the axis tick says "you are here". The sketch also showed a stamp on every row is noise: the stamp belongs to the section, the count to the row.

## 3. The rules

- Shape: the time axis: a hairline rule with ticks, 1996 at the left edge, today at the right. Each section starts on it.
- Behaviour: things are stamped. Every section opens with the moment it was saved or counted, in the Wayback form (YYYYMMDD, or the full 14 digits where a real capture exists). Numbers carry their counting date.
- Limit: one family (Archivo, with its condensed width for display, echoing the Wayback logotype) and one mono (IBM Plex Mono) only for stamps and addresses. No cards, no shadows, no gradients, no generated pictures, no icons except the archive's own media icons. No boxes except the inputs.
- Signal (colour and its one meaning): Wayback red `#ad2c31` means "saved": stamps, ticks, the Save button. The carried donation yellow `#f9bf3b` means only "the ask" and appears only at the top strip and the last screen.
- Voice, with one sentence in it: plain, library-like, in the first person plural of the archive, dated. "Counted on 10 December 2026. The numbers go up every day."
- The one place the rules break: the peak, "This page, saved": the stamps leave their small mono size and are set at display size, on the only full-bleed axis, on dark ground; the four real captures of archive.org itself.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | the Wayback URL box is the figure; under it the axis starts, with its left end labelled by the oldest capture of this very page (19970126045828) |
| Section headings | each heading sits under its stamp: `20261210 · counted today`, `1996`, `19970126045828` |
| Break between sections | a tick on the shared axis; the hairline continues across |
| List or table row | (revision 1) each collection is a filing: its creation stamp on the time line, its own thumbnail, its name, a bar for its count; grouped by distance, no row rules |
| Buttons and links | "Save page" is the only red button; captures are links to real Wayback addresses; hover underlines, focus ring red |
| Numbers and data | every count says when it was counted; about-page and home-page counts are not mixed in one sentence |
| Pictures | none made; the archive's own collection thumbnails in one frame size; media icons and logos are their files |
| Quotations and proof | their own about-page sentence, set as the silent beat, with its source and the 1996 stamp |
| Footer | carries the Terms of Service line with its own date "(last updated 12/31/2014)", the unofficial line |
| Phone layout | the axis turns into a left-hand vertical line; stamps sit on it |
| Last screen | yellow: "You scrolled past it." The axis ends at today with one empty tick to the right, the next save |

## 4. The score

### The story

1. Once you came looking for something: a page that used to be there, a book, a film, a record, a program.
2. Every day pages change or disappear, and for years nobody was saving the web.
3. Until in 1996 the Internet Archive began to save it; the oldest copy of its own front page is from January 1997.
4. Because of that, more than a trillion web pages and millions of texts, films, recordings and programs are free to read today, counted collection by collection.
5. Until finally you can save a page yourself, now, and it gets its own timestamp.
6. Ever since, the archive keeps going on donations of about $14; you scrolled past the ask, and here it is again, answered by the save you just made.

Source sections cut or merged, and why:
- Donation banner: split. A one-line strip at the top (habit) and the whole last screen (sentence 6).
- Wayback box + archive search + media counts + Archive News: one first screen (sentence 1). The big columns logo in the white card is cut: it repeated the logo already in the black bar.
- "New to the Archive?" help carousel: moved to the Save Page Now section as a plain list (sentence 5: where a newcomer acts).
- Top Collections tile grid: rebuilt as a ledger of 12 real counts (sentence 4); thumbnails cut because they did not load in the capture and are not ours to reproduce at scale; link to all collections kept.
- New: the silent beat (their about-page sentence) and the peak (four real captures of archive.org). Both from the subject's own records.
- Save Page Now: was a menu item; now its own section (sentence 5).
- Footer links (About, Blog, Events, Projects, Help, Donate, Contact, Jobs, Volunteer): carried in the footer.

### Beats

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 6 (early) | ask | the yellow strip, one line | "Please Don't Scroll Past This" | none | yellow | dense | close | 0.05 | hard edge into the black bar (as now) |
| 1 | 1 | orient | axis introduced: starts at 19970126045828, ends at "today"; nothing on it yet | the Wayback URL box with logo | right third above the news, and the lower band around the axis | light | dense (it is a tool) | medium | 1 | the axis runs along the bottom and continues into beat 2 |
| 2 | 4 | show | (revision 1) the axis turns vertical: each collection hangs on it at the second it was created (2005 to 2025), with its thumbnail and a count bar | the column of 12 filings with bars | left two-fifths beside the heading, empty below it | light | dense | close | 1.4 | the time line ends at the axis; a hard cut follows |
| 3 | 2 | turn | the axis goes back: stamp `1996`; nothing counted | one sentence (their own) | the whole screen around it | dark | silent | close | 1 | the sentence's last word sits above the first capture |
| 4 | 3 | prove (peak) | the rule breaks: stamps at display size on the full-bleed axis; four captures of this page | `19970126045828` at display size | above the stamps, a band of dark | dark | open | wide | 1.4 | the axis leaves dark and enters light at "today" |
| 5 | 5 | decide | the stamp is blank: `2026 12 10 __ __ __`, filled when you save | the Save Page Now field and red button | right half, with the help list small in its lower corner | light | open | medium | 0.9 | the blank stamp is the last thing; the next screen shows the empty tick |
| 6 | 6 | return | axis ends at today with an empty tick; "You scrolled past it." | the sentence "You scrolled past it." | right half | yellow | open | wide | 1 | footer |

Turn is beat: 3 (the hard cut to dark; the page stops counting and goes back to 1996).
Peak is beat: 4 (the page's own captures, the stamps at display size).
Silent beat: 3 (one sentence, nothing else).
First frame and last frame, as a pair: first: a yellow line asks "Please Don't Scroll Past This", above a box for searching the past; the axis starts at the oldest copy. Last: a yellow screen says "You scrolled past it." and the axis ends at today with one empty tick, the next save.

### Space

Grid: 12 columns in 1440 with 96px outer margins. Three lines: x=96 (everything left-hangs), x=600 (second column: ledger names, captions), x=1344 (right edge, counts right-aligned).
Distance tiers (inside a unit / between units / between sections): 8px / 24-32px / 192px+ (sections are screens, the axis carries across).
Type stance: two sizes far apart. Display: Archivo condensed 600 at 96-160px, used for a stamp, a count, a sentence. Text 17px. Stamps 14px mono. In the first screen: 40px headline, 17px text, 14px mono.
First screen: figure = the Wayback URL box (logo + field) at the left two-thirds; emptiness = the band above the axis on the right and the space between search and axis; order of seeing: 1) Wayback box, 2) the archive search with media counts, 3) Archive News.

### Pictures

Medium and line: none generated. The page's pictures are the archive's own: the logo and wordmark SVGs, the Wayback logo SVG, the media icons, and (revision 1) twelve collection thumbnails from archive.org/services/img.
Palette: ink and the one red around them; the thumbnails keep their own colour.
Crop and frame: every thumbnail in one 88 x 64 frame, contained (not cropped, since several are logos), on the second paper tone.
Never in them: anything that looks like a screenshot of an old archive.org page. The captures are links to the real ones, not drawings of them.

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| 1 | two masses: headline + Wayback box on the left, news column right; axis visible at the bottom. Quiet rect 0.15, consolidation 0.22 | light, light, dark, dark, light, yellow: one dip (the turn) and one colour rise at the end. Peak readout only ~60% wide, not obviously the loudest frame; the yellow ending was as loud as the peak. Silent beat's axis started on a different edge (figure margin) | ask strip wrapped to two lines (65ch cap from base.css); phone first screen clipped sideways (bare 1fr tracks) |
| 2 | same; 6 type sizes on the first screen reduced to 4 (14, 17, 24, 49) | ending headline reduced below the peak; peak stamp enlarged to ~10rem so it spans the measure; silent beat axis aligned | sizes merged; figure margin removed; minmax(0,1fr); ending h2 smaller; `--display` raised |
| 3 (after lint) | unchanged figure; the bar now carries About, Blog, Help, Donate and More, since the old first screen had those links | unchanged rhythm. Phone peak: the six digit groups were separated from their labels; regrouped as digit+label pairs that wrap | readout markup regrouped; container capped at 1248 for wide screens; focus ring light on dark bands; skip link visible on focus; lifted colour literals into tokens; spacing on the 4px scale |
| 4 (revision 1) | one mass now (masses 1); the dead band under the stats is closed: the axis sits under the media counts; quiet rect 0.17, consolidation 0.25 (inside the composed band for the first time) | frame 2 is no longer a spreadsheet: a vertical time line with red ticks, twelve real thumbnails and count bars; the strip grew to 7 frames; peak axis now inside the margins; ending's dashed 'next' is a continuation of the rule | collections rebuilt on the vertical axis; row rules removed from news and help; real SVG Wayback logo and wordmark; Advanced Search back; Donate visible on the phone; 1T web pages leads the counts |

Readings, last run: consolidation 0.22, largest quiet rectangle 0.15 (both just under the "composed" band: the first screen is a dense tool by the Keep list, on purpose), type sizes [14,17,24,49], value range 0.87, density range 0.17, ground changes 5, section height variation 0.40, boxes in first two screens 2 (the two search fields), phone overflow 0.

Self-check (not fresh eyes; my own cold read of strip and squint, per critique.md):
- Q2 reach: the stamp/axis is visible in frames 1, 2, 3, 4, 5, 6. Frame 2's ledger could be lifted onto another library's site apart from its stamp and the axis below it: the idea is thinnest there.
- Q3 figure: frame 1 the Wayback box with headline; 2 the large count 4,751,728; 3 the sentence; 4 the readout; 5 "Save a page now."; 6 "You scrolled past it."
- Q6 tempo: turn at frame 3 (hard cut to dark), peak at frame 4. No two frames interchangeable; frames 3 and 4 share a ground.
- Q7 ending: first frame has the yellow line and the axis starting at 1997; last frame is yellow and the axis ends at today plus a dashed "next" tick. They pair, but the yellow strip at the top is thin, so the echo depends on noticing it.

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | composed | 1. rebuild frame 2 in the motif with pictures (collections on the 1996-to-today rule, a tick at the year each began, a bar for its count, the old thumbnails, drop the repeated 4,751,728, let 1T lead); 2. show the four captures of archive.org as real screenshots under the peak ticks; 3. one grid and no hairlines (peak rule inside 96-1344, 'next' inside or clearly dashed, no row rules on news/help/collections, Go and Save page the same red, close the dead band at the fold foot, sharp Wayback logo) | the timestamp device (fold rule to the giant red readout) and the yellow 'You scrolled past it.' ending | 1: done with real data: each collection's creation stamp from archive.org metadata, its own thumbnail from archive.org/services/img, a linear count bar; 4,751,728 removed; 1T set larger. 2: declined: web.archive.org resets every connection from here (proxy: tunnel closed), so no real capture could be fetched, and a drawn or generated one would be a fake screenshot; the captures stay links. 3: done except 'Go and Save page the same red', declined: red means saved, and Go is a search, not a save; giving it red would spend the signal. Also fixed: credit line contrast, Advanced Search restored, the site's own serif wordmark restored (SVG), Donate on the phone bar |
