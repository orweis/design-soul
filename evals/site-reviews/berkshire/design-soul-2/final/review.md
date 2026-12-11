# Review: Berkshire Hathaway Inc. home page (redesign)

The whole page fits in one screen, so the strip has one frame (frame 1). `fold.png` and `full.png` are the same image. The same is true of the old page.

## 1. The idea
With the title covered, the page is a plain two-column list of about sixteen underlined links: letters, reports, filings, notices. The idea is *a company that will not spend on itself*. Here the absence of design is the statement. It is not a style laid on top. The page is the 1990s HTML document it has always been, and that is the point.

## 2. Reach
There is only frame 1, and the idea holds across all of it: the centred small-caps name and street address, the link list, the GEICO plug, and the note that says "we are unable to provide a direct response". None of the content could be moved onto another site unchanged. "Charlie Munger's Letters to Wesco Shareholders", a GEICO phone number on a holding company's home page, and the line about the "limited number of personnel in our corporate office" all belong only here.

## 3. Figure
In the squint, the one figure is the name block at the top centre: "BERKSHIRE HATHAWAY INC." with the address under it. It is faint, but it is the only centred, darker mass. Below it the list reads as two even grey columns of equal weight with no dominant item. The GEICO wordmark is a small second figure between the rules.

## 4. Emptiness
The empty space on the first screen falls in three places: the wide side margins around the list (about 100 px on the left and about 100 px on the right of the right column), the gutter between the columns, and the blank bottom fifth of the screen below the copyright. The blank bottom is one shape and reads as the page simply ending. It is honest, not a failed section. Nothing is quiet on purpose, and nothing reads as broken. Row spacing in the list is uneven: there is extra air above "Link to SEC Filings" and "Greg Abel's Letters", which looks like a leftover `<br>` and not a decision.

## 5. Grouping
Four full-width grey rules do the work that distance could do. They sit under the masthead, above GEICO, above the comment note and above the legal line. The rule above the comment note and the one above "Legal Disclaimer" each fence a single line. The sixteen links are shown as equals, but they are not. The passing of Warren Buffett and the fraud warning are notices. The letters and reports are the archive people come for. Corporate governance and sustainability are routine. The pairing across the rows is accidental: "Annual & Interim Reports" sits beside "Annual Meeting Information", but "Greg Abel's Letters" sits beside "BHE Investor Presentations". The worst frame, frame 1, has five left edges: the page margin of the footer text and rules at about 8 px, the left bullets at about 105, the left link text at about 119, the right bullets at about 745, and the right link text at about 760. On the phone, the rule is inset to 48 px while the bullets hang at about 20.

## 6. Tempo
This is an index, so it has no turn. Judged on its own terms:
- **Rows:** clear, with dates in small type under the items that change. In the new page the dates are larger and easier to read, which helps.
- **Groups:** there are none. Letters by three authors are scattered across rows 5, 6, 7 and 8 of the left column, and the two dated news items sit in different columns.
- **The one exception:** the GEICO plug is the page's only exception and its only piece of colour or brand. It is charming, but it is an ad, not the content. The real exception should be the top notice of Buffett's passing, and it has the same weight as "Sustainability".

## 7. The ending
Set side by side, the first frame and the last are the same frame. The page opens with the name and address and closes with "write us at the address shown above" and the copyright. That is a real answer: the masthead address is the only way to contact the company, and the footer says so. It is small, though. It is a 13 px note above the legal line, not something at the weight of the masthead.

## 8. Pictures
There are no pictures. The thing itself (the businesses, Omaha, the letters) is never shown, and the GEICO wordmark is the only image. For this page that is right, and nothing here is generated or made up. There is no text on a busy picture.

## 9. The mark of a person
"Charlie Munger's Letters to Wesco Shareholders", a GEICO quote line with a 24-hour phone number, and the plain-spoken comment note: "due to the limited number of personnel in our corporate office, we are unable to provide a direct response." No template puts those there. Someone who knows this company wrote them.

## 10. Faults
- On desktop, "News Releases from Berkshire Hathaway.(including archived releases from Warren Buffett)" has no space after the full stop. In the new page it now wraps onto two lines, leaving "Buffett)" alone on the second.
- The list rows have uneven vertical gaps (rows 4–5).
- Visited and unvisited link colours mix purple and blue. That is browser default, but it reads as unfinished.
- On the phone, the header is the centred name block, there is no navigation row, and every link is in the single list, so all of them can be reached. The first screen says clearly what the page is. The new phone layout is one column, which reads far better than the old squeezed two columns. It shows about thirteen links on the first screen against about six before.
- The phone list keeps the desktop's row-by-row reading order, so the fraud notice falls between the Buffett announcement and the archived message, and the letters stay scattered.
- No text reads as the maker's note to themselves. "Official Home Page" is close, but it serves a purpose against impostor sites.

## 11. Seen before
Yes. This is the default HTML document of 1996: Times, blue and purple underlined links, `<hr>` rules and a `<ul>` in a table. It is not this year's template, though. It is the opposite of one, and famous for it. Few sites in the world could carry it.

## 12. Against the old page
The new page lost almost nothing. The old page had tighter, slightly denser rows, and its small 10 px dates and GEICO lines kept the list the loudest thing. The new page raises the dates and the GEICO text to a readable size and makes the phone a single column. That fixes the one real failure of the old page, the cramped two-column list on the phone with links breaking every two words. A regular visitor would not notice a change on desktop, which is right. On the phone they would just find it easier. Both look like the same one person cared. The new one is marginally kinder to read. Neither is more memorable than the other, and both are memorable.

## Three changes, in order of effect
1. **Group the sixteen links by kind, using distance and not rules.** Put the notices (Buffett's passing, fraudulent claims) first, as two lines set apart from the rest. Then put the letters (Greg Abel, Warren Buffett, 50th Anniversary, Munger/Wesco) as one run, the reports and filings (Annual & Interim, SEC, News Releases, Annual Meeting, Common Stock) as another, and the company links (Operating Companies, BHE presentations, Governance, Sustainability) as a third. Mark each group with nothing more than a blank line and one plain bold word. Keep the plain HTML look, and apply the same order on the phone.
2. **Bring the left edges down to two.** Align the footer text and the four rules to the same left edge as the list's bullets, or centre the list column under the masthead so it shares the masthead's axis. On the phone, start the rule at the same x as the bullets.
3. **Cut two of the four rules and even the row rhythm.** Keep the rule under the masthead and the one above GEICO. Let a blank line separate the comment note and the legal line. Remove the stray extra gaps above "Link to SEC Filings" and "Greg Abel's Letters". Add the missing space in "Berkshire Hathaway. (including…".

## One thing to protect
The refusal to decorate: Times, underlined links, the address under the name, the GEICO line and the "we are unable to provide a direct response" note. The page's whole character is that it costs nothing and hides nothing. Any revision that adds a hero, a photo, a card grid or a brand typeface destroys it.

## One word
**restrained**

## Scores
| | |
|---|---|
| Idea | 7 |
| Reach of the idea | 8 |
| Use of empty space | 5 |
| Grouping | 3 |
| Tempo | 4 |
| Ending | 5 |
| Pictures | 5 |
| Finish | 5 |
| **Overall** | 6 |

## Old page vs new
The new page is **better**. It is the same on desktop apart from legible dates and GEICO text, and it is clearly better on the phone, where the single column replaces the cramped two-column list. It is a small change, made rightly.
