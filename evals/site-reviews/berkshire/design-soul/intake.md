# Intake: Berkshire Hathaway

Date: 10 December 2026 (captures of the home page supplied from 9 December 2026; my own captures 10 December 2026)

## Entry and authority
- Entry: **from a current site**, headless. Live URL only: https://www.berkshirehathaway.com. No interview, no source repository.
- Medium and surface: one public web page, the home page.
- Authorised: a bespoke Hallmark `custom` concept for a public page (trial brief). Delivered as an **unofficial concept**. Nothing is published.
- Depth: default. Roles that the skill gives to subagents are done by me in sequence: no Agent or Task tool is available in this session. Each role is labelled as self-review where it is one.

## Material inventory

### Real (tier 2, observed on the subject's own pages)
- Home page HTML fetched 10 Dec 2026 (`captures/raw/home.html`): HTML 4.0 Transitional, generator "MSHTML 8.00.6001.18828", `<body link="#800080" text="#000080" vlink="#ff0000" bgcolor="#ffffff">`, no stylesheet, browser default serif.
- Wordmark: the name typed in capitals with the initials at `font size=6` and the rest at `size=4`, so it reads as small capitals; "INC." at size 2. Text, not an image.
- Address: 3555 Farnam Street, Omaha, NE 68131. "Official Home Page".
- Sixteen links in a two-column table, five with an "Updated <date>" line (see `captures/raw/home.html`).
- GEICO block: `geicoimg.gif` (75 x 15, captured to `captures/raw/geicoimg.gif`), "FOR A FREE CAR INSURANCE RATE QUOTE THAT COULD SAVE YOU SUBSTANTIAL MONEY", WWW.GEICO.COM, 1-888-395-6349, 24 HOURS A DAY.
- Comment line: "If you have any comments about our WEB page, you can write us at the address shown above. However, due to the limited number of personnel in our corporate office, we are unable to provide a direct response."
- Legal Disclaimer link; "Copyright © 1977-2026 Berkshire Hathaway Inc."
- Deeper pages captured for context only (not home-page copy): letters index 1977 to 2024, Greg Abel letters (2025), news releases 2026, shareholder meeting page ("The 2027 Shareholder Meeting will be held on May 1, 2027. More details to follow."), reports table 1995 to 2026, operating companies list, the archived Buffett message, the disclaimer.

### Can be captured
- Every page above, at 1440 and 390, in `captures/subject/`. The PDFs (the announcement, the fraud notice) were not opened: their contents are not used.

### Absent
- Photographs of anything. Logos of operating companies other than GEICO's gif. Executives' portraits. Any figure on the home page (no stock price, no results). No mission statement, no tagline. No favicon was requested by the page (not checked further). Earlier versions of the site (Wayback Machine not on the allowlist: tier 4 unseen).
- Every competitor conglomerate site I tried (markel.com, loews.com) was refused by the network: unreachable, not described.

## Builders and locks
- Hallmark 2.0.0 at `/home/user/design-soul/.upstream/hallmark` (custom route authorised). Impeccable at `/home/user/design-soul/.upstream/impeccable` (not chosen: this is a public page).
- No `design.md` or `DESIGN.md`: there is no project. The live site's own HTML attributes are the brand facts (brand-truth step done by reading the fetched HTML, not memory).

## Access
- Can fetch and render: yes, the subject's host and the allowlisted cohort (Playwright via `scripts/capture.js`).
- Generate images: available (`genimage.py`). Not expected to be needed: the subject shows nothing and has nothing to show that a generated picture could honestly be.
- Browser for the task walk: Playwright headless, scripted. No human hands.
- Subagents: none. All roles sequential.

## Targets
- Accessibility: WCAG 2.2 AA.
- First-screen weight: under 60 KB transferred excluding web fonts; under 150 KB including them. The current page is about 6 KB of HTML plus a 1 KB gif and a Google Analytics tag.
- Widths: 320, 390, 1280 x 800, 1440.
- Life of the piece: years. The current home page has kept the same construction for a long time (the generator tag names Internet Explorer 8's editor; earlier versions not seen). A visitor sees it a few times a year, around the annual letter (February), quarterly results and the meeting (May).
