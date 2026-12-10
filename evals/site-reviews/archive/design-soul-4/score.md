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

## 5. Build

(see below)
