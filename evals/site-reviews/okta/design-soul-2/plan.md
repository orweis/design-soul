# Plan: Okta, round 2

Builder: Hallmark 2.0.0, custom route (`direction.md`), Design Soul's stage 4 as its divergence step. Live URL and no source: built from scratch in new files, old page as content inventory (`builders.md`, Redesigns). Stamp carries `copy: verbatim` because every line is the owner's (rule 9). Overrides recorded in `review.md` and `summary2.json`.

## Storyboard

| # | Question now | Answer | Evidence | Form | Volume | Ground | Leaves open |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Where am I, can I log in? | Utility bar and nav, in the owner's order | owner nav | bar over the night | quiet | night | |
| 1 | What is this? | "Bring agents out of the shadows" + lede + Dive deeper / Contact sales | owner hero | the night room: full-bleed picture, headline at 10 vw, half lit | loud | night | what else is new? |
| 2 | What else is Okta saying now? | The carousel's other two stories, still: Product innovation ("Future-proof your identity stack") and Oktane 2026 ("Welcome to the secure agentic future") | owner carousel | two entries on the night floor at the foot of the hero, under a thin rule; first entry marks the current story | quiet | night | the alliance |
| 3 | Who else is in this? | "No one can secure the agentic future alone" + Blueprint Alliance lockup + Discover the framework | owner block, owner lockup | night band, lockup large left, words right; the coral horizon line closes it | medium | night | daylight |
| 4 | What does it secure? | "Transform your identity across your business" + the three kinds with the owner's lines | owner product doors | day comes on: three full-width rows, very large kind names in serif, owner line and link on each row | loud | day | who trusts it? |
| 5 | Who trusts it? | "Powering access for Fortune 100s, governments, global brands, & counting" + six logos + McLaren story, 100% | owner | logo row, then the McLaren photograph full width with the figure set on it | loud (photo) | day | is it proven? |
| 6 | Is it proven? | "Standardize on a proven industry leader" + Gartner and Forrester | owner | two columns with the analysts' marks, words verbatim | quiet | day | what are they thinking? |
| 7 | What are they thinking? | "Go inside the minds of the leaders in identity" + five topic names + three cards | owner blog | topic list as plain links + three cards with the owner's thumbnails | medium | day | what do I do now? |
| 8 | How do I start? | "Ready to secure your next big move?" + three ways | owner | night returns: the dawn picture (if it passes) with three ways set on it as rows | loud | night→dawn | |
| 9 | Footer | contact line, link columns, disclosure, legal | owner | quiet columns | quiet | night | |

The ending returns to the idea: the page starts at night and ends at first light.

## Copy (all owner's, verbatim, from `../before/before-text.txt` and the live HTML)

- Bar: "Masterclass: Govern all identities at scale" "Watch now"; "+1 (800) 588-1656"; "Search"; "United States (EN)"; "Login".
- Nav: Products, Solutions, Learning & Support, Developers, Partners, Company; Free trial; Contact us.
- Hero: "Bring agents out of the shadows" / "Okta helps you scale securely by shutting down rogue AI and protecting every identity." / Dive deeper / Contact sales.
- Stories: "Okta secures AI" (current); "Product innovation: Future-proof your identity stack. See the platform breakthroughs transforming identities, access points, and workflows. Explore innovations"; "Oktane 2026: Welcome to the secure agentic future. Missed the livestream? Catch up on the new Blueprint Alliance and our latest product innovations. Watch now · Read the highlights".
- Alliance: "Proud partner of the Blueprint Alliance" is in the lockup image; "No one can secure the agentic future alone" / "Okta has joined a cross-industry coalition to help organizations secure AI and govern the agentic stack." / Discover the framework.
- Kinds: "Transform your identity across your business" / "Discover flexible product solutions built for your agents, audience, or scale." / Agentic identity: "Secure the agentic enterprise." Explore Okta for AI agents / Workforce identity: "Empower your workforce, human and non-human." Explore Okta Workforce Identity / Customer identity: "Protect your customer experience." Explore Okta Customer Identity.
- Customers: "Powering access for Fortune 100s, governments, global brands, & counting" / Explore customer stories / "McLaren Racing speeds toward seamless fan and partner experiences with Okta." "100%" "growth in number of partner users being onboarded" / See full story.
- Analysts: "Standardize on a proven industry leader" / Gartner text / Read more / Forrester text / Read more. ("Read more" twice gets an accessible name naming its report; visible text unchanged.)
- Blog: "Go inside the minds of the leaders in identity" / AI & Innovation, Identity Security, Product Releases, Industry Insights, Company News / three cards with tags Blueprint Alliance, Agent SSO, Okta secures AI (sentence case; owner sets them in caps through CSS) and titles verbatim, including "Stop shadow AI eliminate credential sprawl, & protect every identity" as written.
- Close: "Ready to secure your next big move?" and the three ways verbatim.
- Footer verbatim, plus the disclosure, which must change to stay true: owner's "Some images on this page were generated using the AI tool Midjourney and are used for illustrative purposes." becomes "Some images on this page were generated using an AI image tool and are used for illustrative purposes." (the tool changed; the sentence is otherwise the owner's).

Changed lines: the disclosure (truth), tag case (Hallmark floor 9, house rule; the words are unchanged), the carousel tab labels in sentence case. Nothing else.

## Assets

| Asset | Source | Use |
| --- | --- | --- |
| hero-night.webp | generated (`work/gen-hero-night.png`) | hero, illustrative |
| owner-hero.webp | okta.com (Midjourney, owner's) | alternative in the hero slot via `?art=owner` |
| close-dawn.webp | generated, if it passes | closing band, illustrative |
| okta-logo.svg | okta.com | nav, footer |
| blueprint-lockup.svg | okta.com | alliance band |
| six logos, mclaren-story.jpg | okta.com (round 1 download) | customers |
| gartner.svg, forrester.svg | okta.com | analysts |
| three blog thumbnails | okta.com | blog cards |

## States and ordinary places

Reduced motion: no headline warm-up. Image missing: the hero falls back to a CSS night field with a soft cone, so the headline still stands in light. Keyboard: skip link, focus ring visible on night and day. Phone: menu as a `details` element. Footer disclosure is the ordinary place for the truth of the pictures; the horizon line is the ordinary place for the device.

## Motion

One: the headline's unlit words warm from the dimmest step to the unlit tone in 1.2 s after load. Opacity only. Off under reduced motion.
