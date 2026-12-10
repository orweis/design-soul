# Intake: Phean (https://phean.ai)

Date: 10 December 2026 (before captures dated 9 December 2026)

## Entry and authority
- Entry: **from a current site**, headless. Nobody to interview; no source code; only the live URL. `references/inference.md` applies to every line.
- Medium and surface: a public marketing home page, desktop and phone.
- Authorised: a bespoke concept (Hallmark `custom`) for the public home page. Delivered as an **unofficial concept**, built from scratch in new files with the current page as the content inventory (builders.md, "A live URL and no source").
- Depth: default. Run without subagents (no Agent or Task tool in this session): every role (scout, three sketchers, judge, blind reader, task walker, Hallmark's hero and finish reviewers) is done in sequence by the lead and labelled self-review. See "Limits" in review.md.

## Material inventory
Real (tier 2, observed on the subject's own pages):
- Home page text and images (`../before/`), recaptured sections with reduced motion (`captures/subject/sec-*.png`, `sec2-*.png`).
- Docs overview, getting started, security; blog index; founder post "Introducing Phean" by Or Weis, 20 November 2026 (`captures/subject/blog-introducing-phean-text.txt`); `llms.txt`; `connect.md`; sign-up page.
- Brand facts fetched from the site's CSS (brand-truth protocol): paper `#f3efea`, panel `#fffdfb`, ink `#151820`, accent `#414c9c`, signal `#f7a55f` (apricot/ember), late `#c52b30`, station colours for inbox `#41a3c1`, to do `#cc85c5`, in progress `#5360b3`, done `#3b976c`. Display face Bricolage Grotesque (self-hosted, `--font-bricolage`), body Inter Variable. Site theme switcher names: Dusk (default, "Slate and bone, a periwinkle brand and an apricot signal"), Ledger, Ink, Console.
- Mark: `captures/subject/phean-icon.svg`, an ember ball on a periwinkle slope in a dusk tile. Used as captured, never redrawn.
- Facts on the page: MCP endpoint `https://phean.ai/mcp`; command `claude mcp add --transport http phean https://phean.ai/mcp`; MIT licence; GitHub `github.com/orweis/phean`; self-host on Vercel with Neon Postgres; access levels Read, Write, Admin with a lifetime; number keys pick, J and K move; webhooks and a WebSocket stream; morning digest; agents named on the page (Claude Code, Cursor, VS Code, Claude, ChatGPT, Grok, Dots, Muse, Instinct); trademark note.
- Sample data on the page (labelled by the site as sample or illustrative): the Globex workspace, Copywriter / Builder / Finance clerk / Recruiting agents, the subject-line decision, the 7:40 or 9:15 decision, the timetable rows.

Pictures:
- Product: the real app needs sign-in, so it cannot be captured. The site's own built renders of the Decisions page and the timetable are captured from phean.ai (they carry the site's own sample data).
- The site's generated-looking clay illustrations (boulder, robots, hills) exist at `/marketing/*.webp`. Not reused as the lead picture (see soul.md, verdicts).
- Hallmark's photo library: not reachable (Wikimedia blocked). Not used.
- Generated images: allowed under composition.md policy; none planned unless a sketch needs one.

Absent:
- Any customer, logo, testimonial, user count, star count, uptime, price. The page has none and gets none.
- A screenshot of the real signed-in app.
- Who the audience is beyond the site's own words.

## Builders and locked files
- Hallmark 2.0.0 at `/home/user/design-soul/.upstream/hallmark` (chosen: a public page, custom route).
- Impeccable 4.13.1 present, not used.
- No `design.md` / `DESIGN.md` (no project root; only the live site).

## Access
- Fetch and render: yes (Playwright through the proxy). phean.ai, Google Fonts and a short list of hosts reachable.
- Cohort hosts tried and refused by the network: linear.app, asana.com, humanlayer.dev, trello.com. Recorded as unreachable, not described.
- Images: `genimage.py` available.
- Browser for the task walk: headless Playwright (keyboard and viewport emulation possible; no real touch or screen reader).

## Targets
- Accessibility: WCAG 2.2 AA.
- First-screen weight: under 500 KB on the first screen (fonts plus one image at most), no script needed to read it.
- Widths: 320, 390, 1280x800, 1440x900, 1920.
- Life of the piece: a home page for a product launched 20 November 2026; likely lives six to twelve months, seen by a returning visitor a handful of times (docs and sign-in are where they come back).
