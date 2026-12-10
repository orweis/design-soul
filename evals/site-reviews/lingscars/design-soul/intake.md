# Intake: LINGsCARS

Date: 10 December 2026. Lead: one agent, working every role in sequence (no Agent or Task tool in this session; see "Access").

## Entry, medium, surface, authority
- Entry: from a current site, headless. A live URL only: https://www.lingscars.com. No interview, no source code.
- Medium: public web page. Surface: the home page.
- Authorised: a bespoke concept (Hallmark `custom`) of the home page. Delivered as an **unofficial concept**. Nothing is shipped to the live site.
- Depth: default (scout, three sketchers, blind judge, blind reader, task walker), all run in-thread as labelled self-review.

## Material inventory

### Real (tier 2, observed on the subject's own pages, 9 and 10 December 2026)
- Name and wordmark: "LINGsCARS.com", strapline "no-nonsense car leasing" (logo image, with the Ling caricature on a rocket truck). Downloaded as `raw/dl/logo.png` (800 x 255).
- Phone 0191 460 9444; "Chat to us on WhatsApp" (wa.me/447457406295); sales@lingscars.com; Mon-Fri 9am-5:30pm.
- Address and registration: LINGsCARS.com Limited, company 06178634, 15 Riverside Studios Amethyst Road, Newcastle Business Park, Newcastle Upon Tyne, NE4 7YL; FCA 721481; ICO Z1098490; credit broker not a lender; full commission disclosure paragraph (carried verbatim).
- Navigation: Car leasing, Van leasing, Manufacturers, About Us, Your Account, Contact Us. Sub-links: Personal, Business, Short-Term, Poor Credit, Flexible Business car leasing; van deals; About us, Meet the team, Trustpilot Reviews, FAQ'S, Museum.
- Search: I want a car / I want a van; Personal / Business; All makes, All models, All body styles, Any budget; Get deals.
- Four hero slides (images with text baked in, Ling's face cut out in the driver's window): Mazda 6E £280 a month inc VAT, 24 month contract, 9 months upfront, 8000 miles a year, business price £233 + VAT, "INSANE DEAL! METALLIC CRYSTAL WHITE PEARL!"; BYD Dolphin G £222, 36 month, 9 months upfront, 8000 miles, business £185 + VAT, "PEARL SUNSET ORANGE! IN STOCK NOW!"; LEAPMOTOR B10 £237, 24 month, business £193 + VAT, "METALLIC STARRY NIGHT BLUE!"; Abarth 500e £264, 24 month, business £220 + VAT, "SOLID ANTIDOTE WHITE! FACTORY ORDER".
- Three category tiles with the Ling caricature: LING's ELECTRIC DEALS (yellow, rocket truck), LING's IN STOCK DEALS (blue, motorbike), LING's SPECIAL OFFERS (magenta, tank), each with a paragraph of copy.
- Twelve special-offer cards: make, model, derivative, initial payment, contract length, miles per annum, monthly price inc VAT, "In stock" flag on four. Car images from the leasing platform's image service (downloaded).
- "Why Choose LINGsCARS?" block: four headed paragraphs ("Real People. No Scripts. No Nonsense.", "We Love Saving You Money", "You're Not Just Another Order Number", "Simple From Quote To Keys") ending "Proudly North East. Delivering Across The UK."
- FAQ list (nine questions; answers not captured, collapsed).
- Brand list: 52 makes. BVRLA Leasing Broker mark. Feefo logo link (image broken on capture). "Powered by motorcomplete" in footer.
- Paisley background tile (`paisley-bg.png`, 1920 x 1280).
- About page: an interview with Ling Valentine (Chengdu; Finland; "contract hire's Ryanair" quoted from Fleet News, January 2006; a 2008 customer letter from Alan Johnston). Dated material; not used as current claims.
- Mazda 6E deal page: £279.39 per month inc VAT, £2,514.51 initial payment + £225.00 processing fee, 9 months / 24 months / 8,000 miles; spec 0 to 62 in 7.9 secs, 258 bhp, 348 mi range, 78 kWh, 8 yrs battery warranty.

### Can be captured
- Every page on www.lingscars.com renders through Playwright (curl gets a Cloudflare challenge).
- Images on prodimages.cdn.motorcompleteplatform.co.uk and images.motorleaseplatform.com download directly.

### Absent
- museum.lingscars.com (the archive of the earlier site, linked as "Museum", "Meet the team" and "FAQ'S") would not load: host refused. The earlier site is therefore **not seen** in this run.
- FAQ answers, Trustpilot and Feefo scores (not shown on the page; Feefo image broken), customer counts, any testimonial on the home page.
- Ling's own photograph (the about page image failed to load). Brand font files (Typekit `sofia-pro`, host blocked).

## Builders and locked files
- Hallmark 2.0.0 at `.upstream/hallmark` (chosen: a public page rebuilt from scratch, custom route). Impeccable 4.13.1 present, not used.
- No `design.md` / `DESIGN.md`: none (no source).

## Access
- Fetch and render: yes for the subject's host; all car-leasing cohort hosts tried once (vanarama.com, selectcarleasing.co.uk, carwow.co.uk, leasing.com, nationwidevehiclecontracts.co.uk, leasecar.uk) were refused by the network policy. Cohort is therefore unseen; one web search returned only Autotrader listing text (not rendered).
- Image generation: available; not needed (the subject has its own pictures).
- Browser: Playwright, headless. No subagents: every role is self-review in sequence.

## Targets
- Accessibility: WCAG 2.2 AA.
- First-screen weight: under 600 KB at 390 wide excluding fonts (the current hero slide alone is a 1600 px PNG).
- Widths: 320, 390, 1280, 1440, 1920.
- Life of the piece: the home page of a broker whose offers change weekly; the frame lives years, the deals days. Seen by a returning customer every lease cycle (2 to 5 years) and by a shopper several times in a week.
