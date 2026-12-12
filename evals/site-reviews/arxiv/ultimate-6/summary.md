# Summary: arXiv home, round 6

Status: **draft, critique packet ready** (`ultimate-6/critique/`). Revision pending the outside review.

**Idea.** Every paper is stamped with one number down its margin, so the page is set along that stamp, and the search sits in its blank.

**Signature object.** The grey identifier stamp printed up the left margin of every arXiv PDF (`arXiv:YYMM.NNNNNvV [cat]`), set in a Times-like serif (STIX Two) at screen height.
- Opening (first screen): `arXiv:2612._____v1 [______]`, with the number and category left blank in Campus Red, beside the search. Typing an identifier into the search fills the stamp.
- Decisive (peak, about 55% down): the stamp turns horizontal and becomes the axis (`arXiv:9108 … 2612`) under 425 real monthly submission bars. The current month is red, and the marked months are October 2014 (8,871, four digits nearly full) and October 2026 (42,152).
- Answered (ending): `arXiv:2612.17330v1 [hep-th]`, a real paper, at the same size and in the same place, linked, with the same search beside it.

**One action.** Search. The old first screen had 4 header controls, a select with 3 buttons and about 150 equal links. Submit, Donate and Log in stay in the header. Browsing by subject stays right under the search, at full density.

**Objections and proof.**
- Is it current? The announcement week: Sunday to Thursday at 20:00 ET, Friday and Saturday empty (help/availability; rung 3).
- Is it big and alive? 425 monthly counts, 3,294,249 total (stats; rung 3).
- Can I trust it? "Materials on this site are not peer-reviewed by arXiv." set as the heading, then moderation, the version history of 0704.0001, and two real first pages with their stamps (rungs 7 and 5).
- Is it free, and who pays? "Free to read. Free to submit." plus "Donations have no impact..." and the funders (rungs 3 and 6).

**Kept.** The real logo SVG on the Repository Brown header; Search, Submit, Donate and Log in; the owner's opening sentence verbatim; "Subject search and browse" with its select, Search, Form Interface and Catchup; all 20 archives with every new, recent and search link, 146 subcategory links and the "detailed description" links; the footer links and the funders line. Amplified: the archive codes, now `[hep-th]` in the stamp's bracket form opening every row. Colours and faces come from arXiv's brand pages: Repository Brown, Library Grey, Archival Blue for links, Campus Red for the number, IBM Plex Sans and Mono, and STIX Two.
**Cut, merged or moved.** Nothing was cut. The index moved from a single column into two columns (Physics on the left, the other seven groups on the right). New beats were added after the index: when papers appear, the count, what a paper here is, free and who pays, and the ending.

**Pictures.** No generated pictures. The two real PDF first pages (arXiv:0704.0001v2 and arXiv:2612.17330v1) were rendered from arXiv's own PDFs with pdftoppm. The chart is drawn in code (SVG) from the stats CSV. The logo is the live SVG.
**Derived figures.** None on the page.

**Critic.** Pending.

**Not checked.** Screen reader pass. Hallmark lint still has open findings: FAIL 58 (words per screen, which is the kept index), REFLEX 82 (the chart flagged as a "counting device"), REFLEX 25 (subcategory measure) and REFLEX 64 (mono labels, which is the brand's face for identifiers). These are recorded as overrides. Whether arXiv's trademark terms would allow its logo on a third-party concept: the brief allows the real file, and the concept's footer line says it is unofficial.
