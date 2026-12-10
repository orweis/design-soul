# Character ledger: arXiv home page, round 2

Lead: one agent, no subagents. Intake and field are carried from round 1 (`intake-round1.md`, `field-round1.md`) with one addition: on 10 December 2026 the twenty archive "new" listings were fetched from arxiv.org (`work/fetch/`, counts in `work/day.json`). info.arxiv.org was refused by the network again (HTTP 403 at the proxy), so nothing from it is used.

## What round 1 did to the signature

Round 1 carried the plainness, promoted the codes into a mono column, and kept the red only inside the logo's X. It was right about the codes and the refusal. It left the page with no moment: a tidier index, nothing a stranger would carry away. By this file's rule the red was weakened (it lived in the old header and in the legacy CSS, `#header { background-color: #b31b1b }`, and round 1 did not use it), and the daily rhythm, the thing researchers actually come for, stayed hidden behind three small links per row.

## The signature

| # | Signature | Kind | Evidence | Verdict | Replacement | Shows in |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **The archive codes spoken aloud** (hep-th, cond-mat, CoRR, q-fin) | vocabulary, a world made of names | home page, every listing heading, every abstract page (tier 2, observed) | **Amplify** | n/a | First screen: the twenty codes are the display type of the page, not a label column. Ordinary place: the 404 line and the subject form's options. |
| 2 | **The red** (#b31b1b, the old header and mobile header in `arXiv.css`; #aa142d in the logo's X) | colour with a history | legacy CSS still ships it; logo (tier 2/4, observed) | **Amplify** | n/a | First screen: one full-bleed red field that holds the day's announcement. Nowhere else except the logo and focus rings. |
| 3 | **Plainness and refusal**: text and links only, no pictures, no featured or ranked papers, "Materials on this site are not peer-reviewed by arXiv." | temperature (severe, institutional, Cornell-era) | the whole home page (tier 2, observed) | **Carry** | n/a | No image, no photograph, no generated art anywhere; the spectacle is built from arXiv's own counts and names, in the order arXiv lists them, never ranked. |
| 4 | **The daily rhythm**: "Showing new listings for Wednesday, 9 December 2026" on every listing; Catchup; new / recent | a habit, invisible on the home page today | every listing page (tier 2, observed) | **Amplify** | n/a | First screen: the date of the latest announcement is the headline and each code carries that day's count of new submissions. |
| 5 | **Repository Brown bar** with Search, Submit, Donate, Log in | chrome | every page (tier 2) | **Carry** | n/a | Top of every screen, unchanged. |

No retirements. Nothing is moved off the first screen: the intro sentence and the disclaimer stay above the fold at both widths.

## Spectacle

The one thing in the first screen the cohort does not have: **the day's announcement as a red field**: the date of the last mailing in large type and the twenty archive codes, each set at display size with its count of new submissions that day, in arXiv's own order. Gutenberg shows covers, Hacker News a ranked list, SQLite a paragraph; none shows the size of the day.

Truth check on the numbers: each count is the "New submissions (showing N of N entries)" figure on `https://arxiv.org/list/<archive>/new`, fetched 10 December 2026, listing date Wednesday, 9 December 2026. The 2,085 total is the sum of those twenty figures (primary submissions only, so no paper is counted twice; cross-lists are excluded). The sum is arithmetic on found facts and is listed for the owner. In a live page the figures would be read from the same listings at each announcement; in this concept they are a dated snapshot and the page says the date.

## Making pictures: considered, declined

`genimage.py` works. arXiv has no illustrated world, no photographic habit and no texture; its character is that it shows nothing but the record. A generated picture of paper stacks, a library or an abstract "knowledge" image would decorate Berkshire Hathaway: it would retire signature 3 with nothing of equal force. The spectacle is made of data and type instead. Generated images: none. This is a decision for this subject, not an omission: the batch report asks that atmosphere not be removed without replacement; here there was no atmosphere to remove, and the replacement for round 1's flatness is the red field and the day's numbers.

## Batch check

The category default from round 1 (one real decision in a panel, headline left and panel right on light ground) does not apply to an archive, and none of the three sketches uses headline-left, panel-right.
