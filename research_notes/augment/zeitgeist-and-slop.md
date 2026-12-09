# Zeitgeist and slop: what is current, and what reads as machine-made

Research note for Design Soul. Written 9 December 2026. Every source below was accessed on 9 December 2026.

## Read this first: how far to trust this note

**Page fetching was blocked for almost every host.** This session's network allowlist does not include the design press, the galleries or the vendor blogs. WebFetch failed on webflow.com, figma.com, 925studios.co and world.hey.com, and the proxy refused awwwards.com and dev.to. Web search worked. So this note rests on two grades of evidence, and every citation carries its grade.

| Mark | Meaning | Trust |
| --- | --- | --- |
| **[O]** | Opened and read in full or in the cited part: local clones of Hallmark and Impeccable, files on raw.githubusercontent.com, one npm package, four Hacker News threads | Quotable |
| **[S]** | Search-result summary only. The page was not opened. Wording, dates and attributions come from the search tool's digest | Treat as a lead to open before relying on it |

Consequences you should know about:

- **No gallery was observed directly.** Awwwards, FWA, Godly, Siteinspire, Land-book, Mobbin, Fonts In Use and Brand New were unreachable, and search returned nothing citable from them. Nothing here is a first-hand reading of what those galleries show.
- **Life-cycle stages are my inference** from who is saying what and when, not measurements. Each row says what the inference rests on.
- Most [S] trend sources are vendors or agencies with something to sell. The strongest evidence in this note is the [O] set: five independently maintained anti-slop lists that agree with each other.
- Hosts that would need allowing to verify the [S] items: itsnicethat.com, creativebloq.com, fastcompany.com, nngroup.com, evilmartians.com, awwwards.com, tympanus.net, bubble.io, muz.li, rgd.ca, newyorker.com, underconsideration.com, fontsinuse.com.

---

## Part 1. Spirit of the times, late 2025 through 2026

### The one-paragraph reading

The organising fact of 2026 is that competent polish became free, so polish stopped signalling care. Nearly every source frames its trends as reactions to machine-made sameness [S3][S4][S5][S27]. That produced two waves of reaction, and both are already contested. The first swapped the purple-gradient SaaS kit for "calm editorial" (cream paper, serif display, terracotta). Models learned it within months and it is now the most-named tell [O6][O7][S11]. The second reached for visible handwork (grain, scans, hand lettering), and by early 2026 senior critics were calling that forced when it is applied as a surface [S7][S8]. Inference: a style can no longer carry the signal on its own, because any style that can be described can be generated. What still signals is evidence the page could only have been made for this subject: real product, real numbers, real photographs, a structure derived from the content.

### Visual language and surface

| Tendency and what it looks like | Stage, and the evidence for it | Who it signals to; what adopting says; what refusing says |
| --- | --- | --- |
| **1. Calm editorial ("the Claude look").** Cream or ivory ground near `#F4F1EA`, high-contrast serif display, often one italic word, terracotta or clay accent near `#D97757`, airy spacing | **Saturated, now a tell.** Named as cluster 1 in Anthropic's own frontend-design skill [O6], as tell 4 in Refero's list [O7], as gate 65 in Hallmark [O1] and in Impeccable's calibration [O4]. Mainstream press covered it in spring 2026 (The New Yorker via [S11]); "tasteslop" coined by mid-2026 [S12] | Signals literary, humane, anti-tech-bro. Adopting it now says "we asked a model for taste" unless the subject is truly editorial, cultural or hospitality [O7]. Refusing it costs nothing; a book or food brand that still wants warmth must move at least one axis (accent first) [O1] |
| **2. The purple SaaS kit.** Indigo-to-violet gradient, Inter, centred hero, three icon cards, rounded everything | **Fading as a fashion, entrenched as a default.** The original tell (Tailwind indigo in training data) [O7][O9]; HN in Oct 2025 already treated it as a joke [O13]. Still what untouched builders emit [S33] | Signals "starter template" to anyone technical. No audience reads it as a choice. Refusing it is table stakes, not a statement |
| **3. Near-black with one neon or acid accent.** `#0B0B0B` ground, a single acid green, cyan or vermilion, glow edges | **Saturated.** Cluster 2 in [O6]; in Impeccable's calibration [O4]; Hallmark's Spent list [O2]; pixelslop patterns 3, 4 and 22 [O9] | Signals developer, crypto, AI infra. Adopting says "serious and technical" to buyers and "generated" to designers. Refero goes further and calls dark-by-default itself a fingerprint [O7] |
| **4. The Linear descendant.** Dark, dense, thin borders, small type, product screenshot under a two-line pitch | **Saturated.** HN asked in Dec 2025 why every B2B SaaS looks like Linear or Stripe, with replies of "shadcn" and "look like something already trusted" [O12]; 2026 essays call it a monoculture [S15] | For B2B buyers familiarity is still read as safety [O12]. Adopting says "we are a real company". Refusing says "we have a point of view" and risks the "cheap" reading one founder reported for a serif site [S15] |
| **5. Bento grid.** Mixed-size rounded tiles as the feature section | **Saturated but not dead.** Still filed as "established" in mid-2026 lists [S4][S19]; note that one anti-slop list still recommends bento as the cure for three equal cards [O8], which is how a fix becomes a tell | Signals modern product marketing, Apple-keynote lineage. Adopting is neutral. Refusing is only noticed if what replaces it is structured by the content |
| **6. Proof of hand.** Paper grain, scans, visible brush or pen, hand lettering, collage, misregistration | **Rising in brand and advertising, already contested.** Landor's "Anti-AI Crafting" and Canva's "Imperfect by Design" labels [S6]; NN/g calls handmade a trust signal [S9]; Fast Company says it has drifted into something forced [S7]; Elizabeth Goodspeed (It's Nice That, 29 Jan 2026) argues faking realness on a computer gets nowhere new [S8] | Signals care and human labour to consumers; luxury is leaning in hardest [S7]. Adopting with real handwork says "someone made this". Adopting as a filter says the opposite once noticed. Both skills already refuse the fake version (see Part 2) |
| **7. Glass and blur (Liquid Glass and its imitators).** Translucent layered panels over content | **Peaked and walked back.** Readability backlash from Sept 2025; Apple reworked it in June 2026 [S18]. Decorative glass is a refusal in Impeccable [O3] and a pattern in pixelslop [O9] | Signals "Apple-adjacent, current OS". On the web it now reads as borrowed. Refusing says you put legibility first |
| **8. Neo-brutalism.** Flat saturated fills, black outlines, hard offset shadows, heavy condensed type | **Cooling.** Described as cooling in 2026 roundups [S32], filed as established not emerging [S4], and listed among the four generated clusters by Impeccable [O4], which bans hard offset shadows outside a truly brutalist world [O3] | Signals indie, creator-economy, anti-corporate. Adopting in 2026 says 2023. Legitimate where the brand already owns it |
| **9. Tactile and volumetric.** Depth, material, soft realism, subtle skeuomorphic controls | **Rising** per trend lists that call flat "emotionally thin" [S5][S4]. Weak evidence: vendor sources only | Signals premium consumer product. Adopting says craft if the material comes from the subject; Hallmark's Spent list warns against "a dial or a knob as ornament" [O2] |
| **10. Saturated colour.** Full-strength palettes, colour as surface | **Rising (inference).** Figma's library reports saturated palettes returning [S2]; Impeccable tells builders to render warm subjects from their saturated materials instead of cream [O4]; a security rebrand was praised for colour [S22] | Signals confidence and youth. Adopting says commitment. Refusing (a timid single accent on a pale ground) is itself on Hallmark's Spent list [O2] |
| **11. Barely-there UI.** Two or three tones, one family, little chrome | **Rising** in mid-2026 lists [S4], while "soft minimal everything" is criticised as safety without substance [S27] | Signals tools and utilities. The difference between restraint and blandness is whether something specific was kept. Adopting says "the content is the design" only if the content is strong |

### Typography

| Tendency and what it looks like | Stage and evidence | Signals, adopt, refuse |
| --- | --- | --- |
| **12. Serif display on tech and AI brands.** Instrument Serif, Fraunces, Playfair over sans body | **Saturated.** Creative Bloq reports AI brands "obsessed" with serifs and designers calling Instrument Serif lazy [S10]; both skills list these faces as spent or saturated [O1 fonts.md][O4] | Signals warmth, seriousness, anti-hype. Adopting a free default serif says the opposite of what was intended. A serif still works when it is a specific, licensed face tied to the subject |
| **13. Mono as brand voice.** Geist Mono, Departure Mono, JetBrains Mono on labels, captions and nav; tracked uppercase microcopy | **Saturated.** Reported as "everywhere" in 2026 [S16]; refused as costume by Hallmark gate 64 [O1], Impeccable [O3], pixelslop pattern 12 [O9] and Anthropic cluster 5 [O6] | Signals "technical". To developers it now signals "wants to look technical". Mono still earns its place on code, figures and measurements |
| **14. Revival grotesks, condensed display, variable by default.** Early-grotesque revivals, tall condensed heads, mixed "pick and mix" pairings | **Rising** in foundry-adjacent reporting [S31][S36]. Weak: no foundry page opened | Signals design literacy. Adopting a paid, less-seen face is the cheapest strong differentiator available, since models reach for free Google faces [O4] |
| **15. The accented word.** One headline word in italic, a second face or the accent colour | **Saturated tell.** Called "after the eyebrow, the most common machine-made head" by Hallmark [O1]; listed first among typographic tells by Anthropic [O6]; fingerprinted by Refero [O7] | Signals nothing but the tool. Refuse unless it is a real type-system rule |

### Motion and interaction

| Tendency and what it looks like | Stage and evidence | Signals, adopt, refuse |
| --- | --- | --- |
| **16. Fade-up on every section.** Staggered opacity and translate on scroll, hover lift on every card | **Fading, actively reacted against.** "Death to Scroll Fade" (Jan 2026) drew a 200-comment HN thread, with Webflow's module blamed for making it universal [O11]; named as generic and generated by Anthropic [O6], Impeccable [O3] and ux-skill [O8] | Once read as boutique; now reads as template. Refusing says the page respects the reader's time. One authored moment still lands [O6][O3] |
| **17. Scroll-jacking and long pinned sequences** | **Fading for task sites**, per NN/g testing and 2026 lists [S30][S4]; still present in award showcase work (not verified, galleries unreachable) | Signals agency showpiece. Wrong for anyone trying to do something |
| **18. Immersive WebGL and shaders.** Full 3D scenes, shader backgrounds replacing 2025's glow | **Rising at the high end, with overuse predicted.** GSAP went free in April 2025, the 2025 Awwwards Site of the Year was a WebGL build, shaders and Motion landed in Figma in 2026 [S1]; Muzli says accessible 3D "is about to get overused" [S5] | Signals budget and spectacle: sport, entertainment, launches. Adopting says "event". Cheap tooling means the floor is rising fast |
| **19. ASCII, dither and retro-tech rendering.** Real-time ASCII or bitmap shaders, pixel faces, scanlines | **Rising toward saturation in developer and AI circles (inference).** Codrops tutorials in Jan and Sept 2026 and ready-made Framer components [S17]; components in a marketplace usually mark the top | Signals hacker heritage and anti-gloss. Adopting says "we are builders" until every infra startup has it; watch this one |
| **20. Agent-readable structure.** llms.txt, markdown twins of pages, clean semantic structure for machine readers | **Emerging to rising in developer docs.** Spec updated Aug 2026; major AI vendors publish one; evidence of benefit is thin [S29]; trend lists call it "machine experience" [S4] | Signals technical competence to developers. Invisible to everyone else. Refusing costs little today outside docs |

### Imagery, marks and copy

| Tendency and what it looks like | Stage and evidence | Signals, adopt, refuse |
| --- | --- | --- |
| **21. Generic AI imagery.** Photoreal stock-like generations, glossy 3D blobs | **Fading and punished.** Brand pledges (Aerie, Dove), pulled campaigns, Getty finding 66% prefer real unedited photos, EU labelling duty from 2 Aug 2026 [S28]; listed as fading in [S4] | Using it says "we did not have anything real to show". Real photographs, credited, are the counter-signal |
| **22. AI sparkle, gradient orb, swirl mark** | **Saturated to fading.** Multiple 2025 to 2026 critiques of sparkle and "glowing ring" sameness [S20][S34] | Signals "AI feature" generically. Refusing it is now the differentiating move for AI products [S20][S21] |
| **23. Cute AI mascots.** Dot-eyed characters for agents | **Peaking, backlash begun.** Fast Company's "cutewashing", Fortune and Dazed coverage in autumn 2026 [S21] | Signals approachability to consumers; critics read it as distraction from risk. Wrong register for security or enterprise |
| **24. The real product in the hero.** Live embed, runnable code, true screenshot in a telling state | **Rising, strongest in developer tools.** Evil Martians' study of 100 dev tool pages [S14]; Hallmark gate 84 refuses a mock where the product could be captured [O1] | Signals confidence. A styled-div fake dashboard says the reverse. This is the hardest signal to fake |
| **25. Editorial first screens.** Magazine-front openings, broadsheet hairlines, dense columns, zero radius | **Rose late 2025, saturating.** Practitioners describe replacing heroes with editorial fronts [S25]; already cluster 3 in Anthropic's list [O6] and in Impeccable's calibration [O4] | Signals seriousness and content depth. Earned by publications and long-form products; a costume elsewhere |
| **26. Template chrome.** Tracked-caps eyebrow over every heading, `A · B · C` strings, `Learn more →`, `01 / 02 / 03` markers, status dots | **Saturated tell.** Cluster 5 in [O6]; Hallmark Floor gates 54, 63, 67 [O1]; Impeccable bans the eyebrow outright [O3] | Signals "designed" without carrying a fact. Refuse by default |
| **27. Plain, specific, anti-hype copy** against the rebuttal cadence ("Not a tool. A platform."), tricolons and buzzwords | **Plain specificity rising; the cadence saturated.** Evil Martians: no salesy language, a number instead of a claim [S14]. One study found most "AI tics" barely move engagement, except "not only… but also" [S26]. Newer models use fewer em dashes, so that tell is weakening [S26] | Specific nouns and real figures say a person who knows the product wrote this. Note the audience gap: designers spot tics that readers mostly do not punish |

### Category-specific readings

| Category | What is conventional now | What is tired | What a pointed refusal looks like | Evidence |
| --- | --- | --- | --- | --- |
| **Developer tools, B2B SaaS** | Dark dense product-led page, mono accents, shadcn-shaped app chrome, live product or code in the hero | The Linear clone; mono-caps labels; centred "classic SaaS" hero, which the Evil Martians study calls the exception in dev tools | Light ground, the product running, a number where a claim would be, docs depth over production value | [O12][O10][S14][S15][S33] |
| **Security and identity** | Leaving padlocks, shields, hooded figures and navy for colour, motion motifs and human imagery (Microsoft Security by Koto, 2025; Pentagram's MIND); stock searches for "hacker" down 30% | Fear imagery, circuit boards, network-node diagrams | Calm specificity: show the actual policy, log or decision the product makes. Inference: incumbents can stay conventional, challengers gain most from leaving | [S22] |
| **AI products** | Serif warmth, hand-drawn illustration, a mascot | Sparkle, orb, purple bloom, and now the cream-and-serif answer to them | Show the task being done in the user's real app instead of a symbol for intelligence | [S20][S21][S10][S7] |
| **Editorial** | Type-led fronts, strong measure, nostalgia for plain early-web structure (Slate revisited its 1996 homepage, Oct 2026) | Editorial styling on non-editorial products | Being a real publication: bylines, dates, an archive | [S25][O6] |
| **E-commerce** | Dark "premium" DTC, video on product pages; muted earth palettes as the counter-current | AI product imagery; "soft minimal" sameness | Real photography with provenance, the product in use | [S23][S28][S27] (weakest row; vendor sources only) |
| **Portfolio** | Fewer, shorter, outcome-led case studies; shipped links over process narrative | The Windows 98 desktop novelty ("when everyone does it, it stops being surprising") | Plain index of real work; "hand-coded, no AI" positioning is emerging, noticed on HN as a first | [S24][O11] |

### Finding the current state at run time

This list will be stale within a quarter. The ux-skill list says as much about itself: "Update this list quarterly" [O8]. A designer or agent should rebuild it per commission.

**Where to look, in order of signal quality**

1. **The category's own pages, dated.** Ten direct competitors and two adjacent leaders, captured today. This beats any trend report because it shows what this audience has already seen.
2. **Generated baselines.** Give two or three current builders (v0, Lovable, Claude, whatever is current) the bare brief with no direction and look at what comes back. That is the live definition of slop for this subject. Anthropic's skill recommends the same test: "work through a similar prompt to see if you arrive somewhere similar" [O6].
3. **Anti-slop lists as lagging indicators.** Read the current Hallmark `gates.md` and `direction.md` § Spent, Impeccable `craft-floor.md` and `new-work.md` calibration, Anthropic's frontend-design skill, Refero's list. Anything on two of them is saturated.
4. **Curated galleries** (Godly, Siteinspire, Land-book, Awwwards SOTD, Mobbin for apps, Fonts In Use for type) for what is rising; **Codrops and component marketplaces** for what is about to be everywhere.
5. **Critical press** (It's Nice That, Brand New, Fast Company design, NN/g) for what is being argued about.

**Queries that worked today:** `"<category>" landing page looks the same <year>`; `<style name> overused OR forced OR tired <year>`; `AI slop tells <year>`; `site:news.ycombinator.com "vibe coded" tell`; `<typeface> everywhere`; `trends we should stop repeating <year>`.

**Telling rising from saturated (heuristics, inference)**

| Signal | Reading |
| --- | --- |
| Seen in two or three studio or foundry pieces, no tutorial yet | Emerging |
| Tutorials on Codrops; appears in gallery picks across categories | Rising |
| A Framer or Webflow component or template sells it; vendor trend lists lead with it | Peak |
| A model emits it from a bare prompt; it has a nickname; it appears on an anti-slop list | Saturated |
| A named critic calls it forced; the originator walks it back | Fading |
| The "fix" recommended by last year's lists | Check twice: it is probably this year's tell |

---

## Part 2. Machine-made versus made by a person

### The tells people name in 2026

All rows are from sources opened today unless marked.

| Dimension | Tells | Named by |
| --- | --- | --- |
| **Palette** | Indigo and violet (`#6366f1`, `#8b5cf6`); purple-to-blue or cyan-on-dark gradients; gradient text; cream plus terracotta; near-black plus neon; tinted near-black standing in for black; grey text on colour; framework default swatches | [O7][O9][O6][O1][O3] |
| **Type** | Inter, Roboto, Geist as the "tasteful" default; Instrument Serif, Fraunces, Playfair, Space Grotesk as the "distinctive" default; one accented word; tracked uppercase labels; mono for "tech vibes"; Title Case everywhere | [O1][O4][O6][O7][O8][O9][O10] |
| **Layout** | Hero, three features, testimonials, CTA, footer; three equal icon-above-heading cards; cards wrapping everything and cards inside cards; everything centred; identical spacing and identical section seams; hero-metric block (big number, small label, supporting stats); one radius and one soft grey shadow on everything | [O1][O3][O6][O7][O9] |
| **Chrome** | Eyebrow above every heading; middle-dot strings; arrow glued to link text; numbered markers on non-sequences; left accent stripe on cards; version or BETA pill in the hero; pulsing status dot; rotated decorative text | [O1][O3][O5][O6][O7] |
| **Copy** | Buzzwords (seamless, empower, unlock, supercharge); rebuttal cadence; "quietly trusted by"; em dashes throughout; round invented metrics; Jane Doe and Acme; stock secondary CTA; a section's last line restating its heading; UI text that explains the obvious as if addressing the operator | [O1][O8][O10] |
| **Imagery** | Empty gradient blocks; drawn SVG illustrations of objects; fake browser or device frames; styled-div "product UI"; stock photo walls; illustration packs, 3D blobs, isometric scenes | [O1][O3][O9] |
| **Iconography** | Emoji as icons; icon in a rounded coloured tile above a heading; two icon libraries on a page; decorative sparklines and progress rings | [O1][O3][O7][O9] |
| **Motion** | Fade-up with stagger on every section; identical hover lift on every card; bounce easing; image zoom on hover; `transition: all` | [O1][O3][O6][O8][O9] |
| **Structure and behaviour** | Dark mode by default; modals by reflex; forms that print success with nothing behind them; same page shape as the last three builds; newsletter sign-up as the stock ending | [O7][O3][O1] |
| **App UI (B2B)** | Smaller uniform panels and navs, standard components, "a new Bootstrap"; unmodified shadcn radii | [O10][S33] |

### How the tells shifted (yesterday's fix, today's tell)

| When | The tell | The prescribed fix | What the fix became |
| --- | --- | --- | --- |
| 2024 to 2025 | Purple gradient, Inter, three cards [O13][O9] | "Use a serif, a warm palette, editorial layout" | Cream, serif, terracotta: cluster 1 by 2026 [O6]; Refero: "newer models often avoid obvious indigo SaaS slop by switching to another safe template" [O7] |
| 2025 | Three equal cards | "Asymmetry, bento, 60/40 splits" (still in [O8]) | Bento saturated [S19] |
| 2025 | Plain system UI | "Add a mono label and an eyebrow for craft" | Template chrome, Floor-banned [O1][O6] |
| 2025 to 2026 | Flat and sterile | "Add grain, paper, a sketch" | Painted-on subject, refused [O2]; `feTurbulence` grain and sketch SVG banned for one model family [O3]; critics call it forced [S7][S8] |
| 2025 | Inter | "Use Geist" or "use Instrument Serif" | Both on saturated lists [O1 fonts.md][O4][O10] |
| 2025 to 2026 | Em dash in copy | Strip em dashes | Newer models already use fewer; other tics take over [S26] |
| 2026 | Any named look | "Avoid the list" | Impeccable's test: if the aesthetic can be guessed "from category-plus-avoidance", it failed [O4]. Refero names the mechanism: reference averaging, where strong references are blended into "warm cream canvas with muted clay accents" [O7] |

The pattern (inference): each fix was a style, and a style is learnable. The durable fixes in the same sources are procedures, not looks: derive from the subject [O6], pick one direction and keep its signature traits [O7], check against your own last builds [O1].

### What practitioners cite as the mark of a person

| Mark | Concretely | Source |
| --- | --- | --- |
| **Specificity** | "Could belong to no other product" as the top score; "no line a competitor could use unchanged"; a fact in every heading; odd real numbers over round ones | [O1][O2][O8] |
| **Commitment** | "Build the one a design lead would fight for, never the safest"; "when torn between refined and committed, commit"; a bold reference "should either stay bold or be rejected" | [O2][O3][O7] |
| **Restraint with a cost** | Restraint scored 5 only when the page "lost something you liked"; "spend your boldness in one place"; remove one accessory | [O1][O6] |
| **Real material** | The product running and captured; the user's own photographs, credited; real names and customers; the deletion test (remove a picture and the page loses a fact) | [O1][O2][O8][S14] |
| **Structure that carries information** | Numbering only for true sequences; a stripe only when its colour means something; cards only for interactive containers | [O6][O7] |
| **Authored voice** | The owner's own nouns; a headline "with a shape of its own"; voice with an edge instead of sterile politeness | [O2][O8] |
| **One idea running the whole page** | "An idea that stops at the hero is a template with a good hero" | [O2] |
| **Intentional asymmetry** | Break one alignment on purpose; vary section seams; at most two centred elements in a hero | [O1][O8] |
| **Craft in the unglamorous places** | Themed selection colour, caret, scrollbars, focus rings; tabular numerals; error text that names the recovery | [O3][O6] |
| **Memory** | "Human creatives have memory and always try to do something new"; a build log to differ from | [O6][O1] |
| **Real handwork, not its texture** | Analogue process as an actual method, not a filter | [S8] |
| **A joke or oddity only this brand could make** | Mother Design's call to "make branding weird again" | [S27] (search summary; the two skills do not address humour) |

### What Hallmark and Impeccable already catch

Read from local clones: Hallmark at `04977e1` (11 Nov 2026), Impeccable at `06588f9` (9 Dec 2026). For Impeccable I read `craft-floor.md` and the calibration passages of `new-work.md` and `new-work-world.md` in full, and only grepped rule IDs in `crates/detect` (17 IDs seen; an HN commenter says 59 rules [O10], which I did not verify).

| Area | Hallmark [O1][O2] | Impeccable [O3][O4][O5] |
| --- | --- | --- |
| **Mechanism** | Gates numbered up to 85 (some retired) in four tiers (Floor, Reflex with recorded waivers, Finish, Ledger); `sloplint.mjs` static and render checks; a six-axis pre-emit critique (Philosophy, Hierarchy, Execution, Specificity, Restraint, Variety); a build log to enforce variety | A craft floor of verify checks and "category defaults" to refuse; a deterministic detector CLI; a seeded direction roll (`concept-seed`) to stop convergence |
| **Colour** | Purple, cyan-on-dark gradients; pure black and white; glow and mesh blobs; cream-serif-terracotta; framework swatches; accent footprint | Gradient text; glow halos; glass as decoration; "ai-color-palette"; grey on colour; light or dark picked by category |
| **Type** | Default faces as display; mono as costume; tracked caps (Floor); accented word; measure; banned and saturated face lists | Reflex faces list; mono as costume; system display faces; tracking and measure floors |
| **Layout** | Card tells, nested cards, the AI template, uniform seams, fold rules at three widths, thin sections, dead bands | Identical card grids, nested cards, hero-metric template, numbered markers, modal by reflex |
| **Chrome and copy** | Eyebrow (Floor), template punctuation (Floor), decoration text, buzzword and cadence list, invented metrics, the fake send, the echo, 80-word screen budget | Eyebrow (ban), copy in the product's own language, no invented claims, "X-theater" |
| **Imagery** | Drawn illustration, empty picture, fake product, imitation material, photo wall, device frames, uncredited or paid stock | Sketch SVG and grain (one model family), geometric masks faking cut-outs, glyph icons, sparklines as filler, loaded symbols |
| **Motion and states** | `transition: all`, uniform hover, bounce, reduced-motion, focus, hidden-at-rest reveals | One authored moment, no section fades, bounce easing, full state coverage, browser surfaces |
| **Direction** | A "Spent" list refused on sight; three divergent sketches; one idea runs the page | Four named generated clusters; the category default "and its predictable opposite" both excluded; guess-from-category test |

Both are thorough on **what a generated page looks like** and on **mechanical craft**. Design Soul should not restate any tell above; it should point to these files.

### What neither covers (Design Soul's ground)

Based on what I read; "not found" means my reading and greps did not find it, not proof of absence.

1. **Time.** Neither says where a tendency sits in its life cycle or how to check. The lists are snapshots with no dates. A grep of Hallmark's skill for trend or currency language found nothing. Nothing tells a builder that a currently "allowed" look is about to peak.
2. **What a choice means to a specific audience.** Both refuse the category default. Neither reasons about when convention is the right call because the buyer reads familiarity as safety [O12], or what refusing it costs. Impeccable keeps "the category standard, played straight" as a user-only exit [O4] but gives no way to argue for it.
3. **Designer-visible versus audience-visible tells.** Both treat tells as absolute. The one engagement study found most tics do not hurt with readers [S26]. Deciding which tells matter for this audience is a direction question.
4. **The positive brief.** Both say what to refuse and how to diverge. Neither supplies the audience evidence, market comparison or proof inventory that would make a direction correct and not merely different. Hallmark's Specificity axis scores it but does not source it.
5. **Humour, oddity and authored point of view** beyond "the owner's nouns". No guidance on a joke only this brand could make, or on when wit damages trust.
6. **Imagery provenance as policy.** Both demand real or credited pictures. Neither addresses generated imagery, disclosure duties, or the consumer penalty for it [S28], nor commissioning.
7. **Marks and characters.** Sparkle, orb, mascot and logo clichés are untouched (grep for "sparkle" found nothing; "mascot" appears only as an illustration example).
8. **Surfaces beyond the page and the app.** The cream-and-serif look was documented in slide decks as much as sites [S11]. Neither skill covers decks, PDFs or print, or carrying one idea across them.
9. **Second readers.** Agent-readable structure is absent from both (grep for "llms.txt" found nothing).
10. **Real handwork as a method**, as opposed to refusing its imitation.

---

## Sources

All accessed 9 December 2026.

### Opened and read [O]

- **[O1]** Hallmark `gates.md` and `fonts.md`, local clone at commit `04977e1`. https://github.com/Nutlope/hallmark/blob/04977e15f3dfd6ee4b74c887dac3eb52665d6c92/skills/hallmark/references/gates.md
- **[O2]** Hallmark `direction.md`, same commit. https://github.com/Nutlope/hallmark/blob/04977e15f3dfd6ee4b74c887dac3eb52665d6c92/skills/hallmark/references/direction.md
- **[O3]** Impeccable `craft-floor.md`, local clone at commit `06588f9`. https://github.com/pbakaus/impeccable/blob/06588f921cfe1dd0d4744976a8ca71edb2955237/skill/reference/craft-floor.md
- **[O4]** Impeccable `new-work.md` and `new-work-world.md`, same commit. https://github.com/pbakaus/impeccable/blob/06588f921cfe1dd0d4744976a8ca71edb2955237/skill/reference/new-work.md
- **[O5]** Impeccable detector rule IDs, grep of `crates/detect` and `crates/core`, same commit (partial).
- **[O6]** Anthropic `frontend-design` skill. https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md
- **[O7]** Refero skill, `anti-ai-slop.md`. https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md
- **[O8]** ux-skill wiki, "Anti-AI Slop: The Ban List". https://raw.githubusercontent.com/wiki/Laith0003/ux-skill/Anti-AI-slop-ban-list.md
- **[O9]** pixelslop 0.3.8 (npm), `dist/skill/resources/ai-slop-patterns.md`, section headings read. https://registry.npmjs.org/pixelslop
- **[O10]** Hacker News, "Ask HN: How can you tell a site/app is vibe coded?", 13 Aug 2026. https://news.ycombinator.com/item?id=49290499
- **[O11]** Hacker News thread on "Death to Scroll Fade" (article at dbushell.com, 9 Jan 2026, not opened). https://news.ycombinator.com/item?id=47426932
- **[O12]** Hacker News, "Ask HN: Why does every B2B SaaS have to look like Linear/Stripe?", 7 Dec 2025. https://news.ycombinator.com/item?id=46179202
- **[O13]** Hacker News, "Every vibe-coded website is the same page with different words", 17 Oct 2025. https://news.ycombinator.com/item?id=45622944

### Search summaries only, pages not opened [S]

- **[S1]** Digidop, web design trends 2026. https://www.digidop.com/blog/5-web-design-trends-2025/index.md
- **[S2]** Figma resource library, web design trends. https://www.figma.com/resource-library/web-design-trends/
- **[S3]** DesignRush, "Why Polished Is No Longer Enough". https://www.designrush.com/agency/website-design-development/trends/web-design-trends
- **[S4]** Bubble, "Web Design Trends 2026: What's In, What's Out", 30 Jul 2026. https://bubble.io/blog/web-design-trends/
- **[S5]** Muzli, landing page design trends 2026. https://store.muz.li/articles/landing-page-design-trends-2026
- **[S6]** Creative Bloq, "Texture, warmth and tactile rebellion". https://www.creativebloq.com/design/graphic-design/texture-warmth-and-tactile-rebellion-the-big-graphic-design-trends-for-2026 · Studio 2AM, "Proof of Hand". https://studio2am.co/blogs/news/proof-of-hand-why-designers-are-reaching-for-imperfection-in-2026
- **[S7]** Fast Company, "AI fears are fueling the 'handmade' branding trend". https://www.fastcompany.com/91584397/ai-fears-are-fueling-the-handmade-branding-trend-technology-ai-fear-handmade-design · on luxury handmade ads. https://www.fastcompany.com/91632291/prada-ad-luxury-brands-all-in-on-handmade-ads
- **[S8]** Elizabeth Goodspeed, It's Nice That, 29 Jan 2026. https://www.itsnicethat.com/articles/elizabeth-goodspeed-on-analogue-creative-industry-290126
- **[S9]** NN/g, "Handmade Designs". https://nngroup.com/articles/handmade-designs
- **[S10]** Creative Bloq, "Why AI brands are obsessed with serif fonts". https://www.creativebloq.com/design/fonts-typography/why-ai-brands-are-obsessed-with-serif-fonts
- **[S11]** Pixel Envy on Kyle Chayka's New Yorker piece. https://pxlnv.com/linklog/claude-aesthetic/ · Axios, 19 Apr 2026. https://www.axios.com/2026/04/19/ai-taste-anthropic-claude-opus · Northeast Times, 31 Jul 2026. https://northeasttimes.com/2026/07/31/ai-design-tools-are-making-every-website-look-the-same/
- **[S12]** Xataka on "tasteslop". https://www.xataka.com/robotica-e-ia/ultimo-truco-empresas-ia-para-parecer-artificiales-usar-tipografias-clasicas-llegada-tasteslop
- **[S14]** Evil Martians, "We studied 100 dev tool landing pages". https://evilmartians.com/chronicles/we-studied-100-devtool-landing-pages-here-is-what-actually-works-in-2025
- **[S15]** brainy.ink, "Why every SaaS looks the same", 6 May 2026. https://brainy.ink/paper/why-every-saas-looks-the-same-2026 · https://www.buildmvpfast.com/blog/linear-aesthetic-tokens-density-keyboard-first-ux-2026
- **[S16]** "Why Monospaced Fonts Are Everywhere in 2026". https://www.whatfontis.com/blog/why-monospaced-fonts-are-everywhere-in-2026/
- **[S17]** Codrops. https://tympanus.net/codrops/2026/01/04/efecto-building-real-time-ascii-and-dithering-effects-with-webgl-shaders · https://tympanus.net/codrops/2026/09/04/beyond-the-luminance-ramp-a-shape-aware-ascii-renderer-in-three-js/ · https://www.framer.com/marketplace/components/ditherverse/
- **[S18]** TechCrunch, 8 Jun 2026. https://techcrunch.com/2026/06/08/apple-is-tweaking-its-controversial-liquid-glass-design · MacRumors, 17 Sep 2025. https://www.macrumors.com/2025/09/17/ios-26-liquid-glass-critiques/
- **[S19]** SaaSFrame on bento grids. https://www.saasframe.io/blog/designing-bento-grids-that-actually-work-a-2026-practical-guide
- **[S20]** Studio Output, "When did AI brands become just a sparkle". https://www.studio-output.com/thought/when-did-ai-brands-become-just-a-sparkle/ · https://www.indiehackers.com/post/the-ai-purple-problem-why-every-ai-brand-looks-the-same-6cb0aa2a02
- **[S21]** Fast Company, "Big tech is cutewashing its AI agents". https://www.fastcompany.com/91620091/big-tech-is-cutewashing-its-ai-agents · Fortune, 2 Oct 2026. https://fortune.com/2026/10/02/meta-openai-ai-agent-mascots-jolly-dots-trust/
- **[S22]** Creative Bloq on Microsoft Security. https://www.creativebloq.com/design/branding/microsoft-securitys-colourful-rebrand-feels-like-a-breath-of-fresh-air · Creative Boom on Pentagram's MIND. https://www.creativeboom.com/news/pentagram-crafts-fluid-identity-that-brilliantly-evokes-the-nature-of-cybersecurity/ · Getty. https://www.gettyimages.com/visualgps/creative-trends/technology/cybersecurity
- **[S23]** Redefine Web, e-commerce trends 2026. https://redefineweb.com/blog/ecommerce-web-design-trends-2026-that-drive-conversions/
- **[S24]** "6 trendy UX design portfolio formats in 2026". https://beyourowndesignteam.beehiiv.com/p/6-trendy-ux-design-portfolio-formats-in-2026 · https://www.thefountaininstitute.com/blog/senior-product-designers-hired
- **[S25]** https://www.pravinkumar.co/blog/editorial-layouts-replace-hero-sections-webflow-2026 · Nieman Lab on Slate, Oct 2026. https://www.niemanlab.org/2026/10/when-slate-went-back-to-its-1996-homepage-it-learned-some-web-design-lessons-for-2026/
- **[S26]** Search Engine Land, AI writing tics study. https://searchengineland.com/ai-writing-tics-engagement-study-470051 · Inc. https://www.inc.com/chris-morris/wondering-if-ai-wrote-that-document-these-are-the-surprising-new-clues/91413963
- **[S27]** RGD, 29 Jan 2026. https://rgd.ca/articles/2026-top-5-branding-trends-of-2025-we-should-stop-repeating-in-2026 · Creative Boom, "How being weird can save branding in 2026". https://www.creativeboom.com/insight/how-being-weird-can-save-branding-in-2026/
- **[S28]** Marketing Brew on Aerie, 30 Mar 2026. https://www.marketingbrew.com/stories/2026/03/30/aerie-doubles-down-on-its-no-ai-pledge-in-its-latest-campaign · Inc. https://www.inc.com/annabel-burba/the-ai-ad-backlash-is-here-and-big-brands-are-leaning-in/91285342 · FashionUnited on EU labelling. https://fashionunited.com/news/fashion/ai-in-fashion-advertising-when-to-use-it-how-to-disclose-it-and-how-to-avoid-a-backlash/2026120776184
- **[S29]** Vercel agent readability. https://vercel.com/kb/guide/agent-readability-spec · https://llmstxt.org/
- **[S30]** NN/g, "Scrolljacking 101". https://www.nngroup.com/articles/scrolljacking-101/
- **[S31]** Creative Bloq, typography trends 2026. https://www.creativebloq.com/design/fonts-typography/breaking-rules-and-bringing-joy-top-typography-trends-for-2026 · https://madegooddesigns.com/font-trends-2026/
- **[S32]** https://theplusaddons.com/blog/web-design-trends-2026/ · https://blog.hubspot.com/website/neo-brutalism
- **[S33]** https://codemyspec.com/blog/vibe-coded-websites-look-the-same · https://www.mindstudio.ai/blog/avoid-vibecoded-landing-pages
- **[S34]** LogoLounge 2026 Trend Report. https://www.logolounge.com/trend/2026-logo-trend-report
- **[S36]** It's Nice That, "The graphic trends you'll want to bookmark for 2026", 12 Jan 2026. https://www.itsnicethat.com/features/forward-thinking-graphic-trends-2026-graphic-design-120126

### Could not verify

- Any direct observation of Awwwards, FWA, Godly, Siteinspire, Land-book, Mobbin, Fonts In Use or Brand New.
- The full text and exact date of every [S] item, including the New Yorker piece, the Fast Company and It's Nice That essays, and the Evil Martians study.
- The claim in one blog that Anthropic rewrote its frontend-design skill in September 2026. The current file [O6] does contain the hex-coded clusters; its change date was not checked.
- Impeccable's full detector rule count.
- E-commerce and portfolio rows rest on vendor and advice blogs only.
- Nothing in this note is written from memory; where evidence was thin the row says so.
