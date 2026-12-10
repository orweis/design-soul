# Intake: arXiv (https://arxiv.org)

- **Entry:** from a current site, headless. No owner to interview, no source code. Live URL only. Run at default depth.
- **Medium / surface:** a public web page: the arXiv home page (https://arxiv.org/).
- **Authorised:** a bespoke (Hallmark `custom`) concept for this public page, delivered as an unofficial concept built in new files from the current page as content inventory (`references/builders.md` § Redesigns, "a live URL and no source"). No edits outside `evals/site-reviews/arxiv/`. No commit.
- **Records folder:** `design-soul/` (in place of `.design-soul/`, per the trial brief).

## Material inventory

| What | Status | Where |
| --- | --- | --- |
| Home page text, every link and both forms | real, captured 9 Dec 2026 (brief) and re-fetched 10 Dec 2026 | `../before/before-text.txt`, `captures/subject/source/home.html`, `captures/subject/source/links.txt` (255 anchors, including a duplicate mobile copy) |
| Home page renders, 1440 and 390 | real | `../before/before-*.png` |
| arXiv logo (SVG, grey #7c7469 letters, red #aa142d X) | real, downloaded from `static.arxiv.org/static/design-system/latest/logos/arxiv-logo.svg` | `../after/assets/arxiv-logo.svg` |
| Favicon 32px, apple-touch icon | real, downloaded from arxiv.org | `../after/assets/` |
| arXiv design-system tokens (Repository Brown #1c1a17, Library Grey #6b6459, Open Blue #a5d6fe, Archival Blue #1f5e96, Link Blue #1565c0, Visited Purple #7b2fbe) and faces (IBM Plex Sans, Plex Sans Condensed, Plex Mono, Plex Serif, STIX Two Math) | real, from the site's own CSS | `captures/subject/source/dscomp.css`, `dsfonts.css` |
| Legacy body CSS (Lucida Grande / Helvetica, #b31b1b red) | real | `captures/subject/source/arXiv.css` |
| Listing page (cs.LG new), recent page (hep-th), an abstract page (1706.03762), search, catchup | real, captured | `captures/subject/*` |
| info.arxiv.org pages (about, help, submit, reports) | **unreachable** (tunnel refused). Not described anywhere in this run. | none |
| Counts per category, submission statistics, member and funder names | **absent** from the home page; not invented | none |
| Photographs, people, testimonials | **absent**; arXiv's home page shows none | none |

Facts the home page states, carried as found and listed for the owner: "more than 3.2 million scholarly articles"; the eight fields; "Materials on this site are not peer-reviewed by arXiv."; the full subject taxonomy with codes; "We gratefully acknowledge support from our major funders, member institutions, and all contributors."

## Builders and locks

- Hallmark 2.0.0 at `/home/user/design-soul/.upstream/hallmark` (custom route; linter with `--render` available).
- Impeccable at `/home/user/design-soul/.upstream/impeccable` (not chosen: this is a public page).
- No `DESIGN.md` in the target. arXiv does publish a design system (the `--ds-*` tokens above); it is not a locked file supplied to us, so it enters as brand truth (Hallmark `brand-truth.md`), not as a locked system.

## Access

- Fetch and render: yes, for arxiv.org (and static.arxiv.org for the logo and design-system CSS). info.arxiv.org refused.
- Cohort reachable from the allowlist: gutenberg.org, news.ycombinator.com, sqlite.org. The natural cohort (bioRxiv, SSRN, OpenReview, Semantic Scholar, Google Scholar, PubMed Central, Zenodo, HAL) is outside the allowlist and was not attempted; none of them is described in this run.
- Image generation: available; not needed (see plan).
- Browser: Playwright via `capture.js`; Hallmark's render tier via puppeteer-core.
- Subagents: **none available** in this context (no Agent or Task tool). Every role (scout, three sketchers, judge, blind reader, task walker, Hallmark reviewers) is done by the lead in sequence and labelled self-review.

## Targets

- Accessibility: WCAG 2.2 AA.
- First-screen weight: under 150 KB excluding fonts (the logo SVG is 2 KB; no raster images).
- Widths: 320, 390, 1280, 1440, 1920.
- Life of the piece: years. The current page has carried the same structure for a very long time (tier 5 prior; the page itself gives no date). Seen daily by the same returning researchers (inferred-high from the per-class new/recent links and Catchup).
