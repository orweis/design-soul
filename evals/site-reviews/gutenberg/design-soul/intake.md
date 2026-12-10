# Intake: Project Gutenberg

Run date: 10 December 2026. Entry: **from a current site**, headless (no owner to interview, no source code, only https://www.gutenberg.org). Depth: default.

## Medium, surface, authorisation
- Medium: public website. Surface: the home page only.
- Authorised: a bespoke concept ("custom" in Hallmark's word) for a public page. The result is an **unofficial concept**, built from scratch in new files with the current page as the content inventory. Nothing is deployed.
- Builder: **Hallmark 2.0.0**, custom route (`.upstream/hallmark`). Reason: a public page rebuilt from a live URL with no source (builders.md). Impeccable 4.13.1 is installed but is for interfaces people work in. No `design.md` / `DESIGN.md` exists for the subject, so no locked system.

## Access
- Fetch and render: yes, `capture.js` (Playwright, 1440 and 390). The subject's own host is reachable.
- Cohort: the direct peers (Standard Ebooks, Internet Archive, Open Library, LibriVox, Wikisource, Distributed Proofreaders, Faded Page, Project Gutenberg Australia, HathiTrust, ManyBooks) were refused by the network proxy (HTTP 403) on 10 Dec 2026. They are recorded as **unreachable** and are not described anywhere in this run. Reachable substitutes and plain-site neighbours from the allowlist: arxiv.org, sqlite.org, news.ycombinator.com, berkshirehathaway.com.
- Image generation: available (`genimage.py`); policy: illustrative only. Not needed for this subject (see plan).
- Subagents: **no Agent or Task tool in this session.** Every role (scout, three sketchers, judge, blind reader, task walker, Hallmark's hero and finish reviewers) is done by the lead in sequence and labelled self-review. This damages the blind read-back most.
- Browser: Playwright headless via capture.js and ad-hoc scripts; no human device.

## Material inventory
Real, from the subject (tier 2, observed, captured 9 and 10 Dec 2026):
- Home page text (`../before/before-text.txt`), all links, the search form (`GET /ebooks/search/`, field `query`), the PayPal donate form (hosted button), nav and footer links.
- Headline fact: "Project Gutenberg is a library of 79,824 free eBooks".
- Status notice: "WE'RE BAAAACK!!!! Thank you everyone for your patience; …" (owner's voice, verbatim).
- Ten New Releases with eBook numbers in their links (#80012 to #80001, with #80006 and #80005 absent from the row), released Dec 3, 2026 (from the release-date listing).
- Ten Most Popular with eBook numbers (#1342, #84, #2701, #11, #1661, #345, #98, #100, #1513, #174).
- Covers for all twenty, downloaded from the site's own `/cache/epub/` paths into `after/assets/covers/`.
- Logo `pg-logo-new.jpg` (576×360, wordmark with gold initials and an engraving of a hand press), favicon, ibiblio hosting mark. Used as captured.
- Feature list: 100% Free; No Apps Required; 55+ Years, since 1971; Volunteer-based; late CEO Dr. Greg Newby.
- Get Help, How to Help (Distributed Proofreaders, errata, LibriVox), Useful Links, Monthly Newsletter, Audio Books (662 of our own titles; almost 5,000 computer-generated titles), social links, footer.
- From other subject pages (tier 2, used for reading only unless listed in the plan): every book page carries "eBook-No."; eBook #1 is The Declaration of Independence by Thomas Jefferson; About: "All Project Gutenberg eBooks are completely free and always will be."; mission "To encourage the creation and distribution of eBooks."; Michael Hart invented eBooks in 1971.
- Brand colours read from the live CSS and pixels (brand-truth, not memory): header blue `#7ebed0`, nav blue `#c7dde3`, logo ground `#ddeaf0`, headline gold `#9a772b`, button teal `#427E94`, link navy `#003366`. Face: "Open Sans" (on Hallmark's banned-as-default list; the current site's, so noted).

Absent: any reader quote, usage numbers on the home page, photographs of people or places, a picture of the press beyond the logo engraving, volunteer counts beyond "hundreds", any figure for donors.

## Targets
- Accessibility: WCAG 2.2 AA. Keyboard reachable search, visible focus, reduced motion, no horizontal scroll at 320.
- First-screen weight budget: under 350 KB at 390 wide (logo + fonts + at most ten small covers lazy below).
- Life of the piece: a home page for years, seen by returning readers weekly and by first-time visitors once. Only slow currents.
