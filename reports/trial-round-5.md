# Trial round 5: the same 18 sites, built with the Wondel.ai skills

Round 5 asks one question. If an agent uses a different, public skill set instead of Design Soul, how good are the pages?

The skills are the design and marketing skills from [wondelai/skills](https://github.com/wondelai/skills) at revision `436074a`. They are pure markdown under the MIT licence.

Each of the 18 sites from rounds 3 and 4 got one lead agent:

- The lead followed the `improve-website` journey through all eight phases: cro-methodology, ux-heuristics, refactoring-ui, web-typography, storybrand-messaging, high-perf-browser (brief only), made-to-stick and design-everyday-things.
- It added `obviously-awesome` for positioning and `top-design` for the signature moment.
- It reviewed its own page with top-design's rubric and with `steve-jobs-design-review`, then fixed the largest problem it found.

Each page was then scored by one independent final critic. The critic used the same brief as rounds 3 and 4 (`evals/site-reviews/FINAL-REVIEW-BRIEF.md`): the same nine scores, the same one-word verdict and the same comparison with the live page.

Files for every site live under `evals/site-reviews/<slug>/`:

- the page: `after5/index.html`, with captures in `after5/after5-*.png`;
- the journey documents: `wondelai-5/docs/`;
- the critic's review: `wondelai-5/final/review.md`;
- the lead's summary: `summary5.json`.

All scores are in `evals/site-reviews/scores-round-5.json`. The lead brief is `evals/site-reviews/TRIAL-BRIEF-5.md`.

**One thing differs from round 4.** In round 4, each Design Soul page got an outside critique and then one revision. Round 5 pages got only the lead's own self-review and one fix. So the fairest comparison for round 5 is round 4's **draft** score. The round-4 final is also shown below, as the upper bound.

## Scores

Mean of 18 pages, out of 10.

| What the critic scored | Round 3 final | Round 4 draft | Round 4 final | Wondel.ai |
|---|---|---|---|---|
| Idea | 7.6 | 6.9 | 7.2 | **7.6** |
| Reach of the idea | 6.7 | 5.8 | 6.4 | **5.2** |
| Empty space | 6.1 | 5.1 | 5.7 | **6.3** |
| Grouping | 6.2 | 5.5 | 6.0 | **5.9** |
| Tempo | 6.7 | 5.8 | 6.3 | **5.7** |
| Ending | 7.4 | 6.2 | 6.9 | **5.7** |
| Pictures | 5.6 | 5.8 | 6.3 | **5.5** |
| Finish | 6.4 | 5.8 | 6.1 | **6.6** |
| **Overall** | **6.9** | **6.3** | **6.7** | **6.4** |

**What the numbers say:**

- **Against the Design Soul draft:** the Wondel.ai pages score a little higher, 6.4 against 6.3, which is inside the noise of one critic per page.
- **Against the revised pages:** the Wondel.ai pages score lower than both revised Design Soul rounds, 6.4 against 6.7 and 6.9.
- **The shape differs more than the total:**
  - The Wondel.ai pages lead on **empty space (6.3)** and **finish (6.6)**, the highest of any round, and tie the best round on **idea (7.6)**.
  - They are clearly weakest on **reach (5.2)**, **tempo (5.7)** and **ending (5.7)**. Those three scores measure whether the idea is carried down the whole page.
- **Critics' one-word verdicts:** 9 composed, 6 poster, 3 stack. "Poster" means the idea stays on the first screen.
- **Against the live page:** 14 better and 4 much better. None was worse or the same.

## Per site

The middle three columns are the overall score from the earlier rounds.

| Site | R3 final | R4 draft | R4 final | **Wondel.ai** | Idea, reach, space, grouping, tempo, ending, pictures, finish | Word | Against live |
|---|---|---|---|---|---|---|---|
| Permit.io | 7 | 6 | 7 | **6** | 7 6 7 6 7 6 4 6 | composed | better |
| Phean | 7 | 7 | 7 | **7** | 8 6 6 6 6 6 7 7 | composed | better |
| Cerbos | 7 | 7 | 7 | **7** | 8 7 7 6 6 7 5 6 | composed | better |
| Okta | 7 | 7 | 7 | **6** | 8 4 6 6 5 6 5 7 | poster | better |
| Open Policy Agent | 8 | 6 | 7 | **7** | 8 6 7 6 7 8 5 7 | composed | much better |
| Apache Casbin | 7 | 7 | 7 | **7** | 8 6 6 5 6 7 5 6 | composed | much better |
| Keycloak | 7 | 6.5 | 7 | **7** | 8 6 6 6 6 7 6 6 | composed | better |
| OpenFGA | 8 | 8 | 7 | **7** | 8 6 6 6 6 6 6 6 | composed | much better |
| AuthZed | 7 | 7 | 7 | **7** | 8 6 6 6 7 5 7 6 | composed | better |
| Descope | 7 | 6 | 7 | **7** | 8 5 7 6 6 7 5 7 | poster | better |
| SQLite | 7 | 5 | 6 | **6** | 7 5 6 6 6 4 6 7 | stack | better |
| arXiv | 7 | 6 | 6 | **7** | 8 4 7 6 5 6 6 8 | poster | better |
| Hacker News | 7 | 6 | 6 | **5** | 7 3 4 5 4 3 6 5 | poster | better |
| Berkshire Hathaway | 6 | 6 | 6 | **6** | 8 5 7 5 5 4 6 7 | poster | better |
| LINGsCARS | 7 | 5 | 7 | **5** | 6 4 6 6 4 4 6 7 | stack | better |
| Project Gutenberg | 7 | 7 | 7 | **7** | 7 5 6 6 6 5 7 6 | composed | much better |
| Internet Archive | 7 | 6 | 8 | **6** | 8 5 7 6 5 6 3 7 | stack | better |
| craigslist | 5 | 4 | 5 | **6** | 7 4 6 7 5 5 4 7 | poster | better |

**Against the round-4 finals:**

- **Equal on 11 sites.**
- **Higher on 2:** arXiv and craigslist. On both, the Wondel.ai rule of one action put search in the hero.
- **Lower on 5:**
  - Archive, 8 → 6: the page dropped the real thumbnails, and pictures scored 3.
  - LINGsCARS, 7 → 5: Ling and the full-page paisley were lost, and the critic called the page "stack".
  - Hacker News, 6 → 5: the sticky chart column shows as empty in static captures, see the limits below.
  - Permit.io, 7 → 6: the page lost the Akita and the purple brand colour.
  - Okta, 7 → 6: poster; the gradient was dropped.

## What the Wondel.ai skills did well

- **One action.** cro-methodology's "a page with three CTAs has no goal" and its question "what is the ONE action?" changed more pages than any other rule. Every lead named this rule first.
  - Permit went from 11 call-to-action clusters to one.
  - Cerbos went from 9 to 2.
  - Phean went from seven exits to one.
  - Berkshire went from 22 equal links to the latest letter.
- **Objections answered in the page's order.** The objection and counter-objection table in cro-methodology (price, trust, fit, effort, timing) gave each middle section a job. Leads looked for real counters the organisation already publishes. For example, Keycloak's case-study figures moved to the second screen, and Cerbos's free tier went into a "Free / $0 / Exit" strip.
- **Concrete ideas.** made-to-stick's "concrete" and "human-scale number" rules produced some of the best first screens:
  - arXiv: "Nearly one new paper a minute", with the real submission curve.
  - Gutenberg: "79,824 books".
  - Berkshire: a shelf of 49 letter spines.
  - LINGsCARS: one real deal shown as a receipt.
- **Design the signature moment first.** top-design's rule gave nearly every page an interactive first screen built from the product itself:
  - Permit's check call with a changing caller;
  - OPA's playground verdict;
  - Casbin's policy rows you can switch on and off;
  - Phean's decision card, tied to its own boulder artwork.
- **Space and finish.** Pages are calmer and more finished at the first screen than any Design Soul round. The critics' space and finish scores are the highest so far.
- **The Jobs review found real bugs.** Its "show me the phone" and "show me the failure state" checks found:
  - Keycloak's Docker command wrapping into eight ragged lines on a phone;
  - LINGsCARS's van and business switches doing nothing, which broke the page's own price-honesty promise;
  - Phean's mobile card showing white text on white;
  - Archive's search box sitting below the fold.

## What they did badly

- **Poster pages.** The idea carries the first screen and then stops. Reach averaged 5.2, the lowest of any round. Below the fold, many pages fell back on the usual parts: numbered 01/02/03 steps, stat bands, rows of boxed cards and logo strips. The critics' most common request was to "carry the hero object through the middle" and "end on the hero".
- **Endings.** The ending score was 5.7, against 6.9 in round 4. Several pages end on a generic call-to-action band or a FAQ that does not answer the first screen.
- **Brand art and real objects were dropped.** The page-wide rules (fewer colours, two fonts, no "AI gradient") stripped out what made several sites recognisable:
  - Permit's Akita;
  - Okta's gradient;
  - Descope's teal;
  - LINGsCARS's Ling and full-page paisley;
  - craigslist's emoji;
  - Archive's real item thumbnails.

  Pictures averaged 5.5.
- **The pages look alike.** Laid side by side:
  - Nine of the ten identity and authorization pages open with the headline on the left and a product panel on the right. Six of those panels end in a big ALLOW, DENY or `true`.
  - Six of the seven non-commercial pages use a large serif headline with an italic or coloured second line.

  This is the "this year's editorial template" look the critics named.
- **Phone menus.** Critics mention the phone menu, usually because it is missing, in 11 of the 18 reviews.
- **Process ceremony.** improve-website assumes a commercial funnel, analytics, A/B testing and an owner who signs off at each gate. With no owner, every lead described the Phase 1 gate, the funnel table and the ICE scoring as "theatre". The six journey documents cost the most and changed the least. Phase 6 (high-perf-browser) and Phase 8 (design-everyday-things) added little to a static home page.
- **The skills conflict with each other and with a responsible brief.**
  - top-design asks for:
    - a Lenis smooth-scroll library, which hijacks scrolling;
    - a custom cursor;
    - a 10:1 display-to-body type ratio, where other skills ask for 1.2–1.5 (leads landed at 5–8:1);
    - never using Inter, where refactoring-ui and web-typography recommend it;
    - no "purple AI gradient", even when purple is the brand's real art (Phean, Okta).
  - refactoring-ui's two-font limit conflicts with top-design's display, body and mono faces.
  - storybrand repeats the main button in every section, against "one primary button per view".
  - top-design contains two scoring methods that disagree: its 12-row quick check gave Casbin 11/12, about 9–10, while its weighted rubric gave 7.2.
- **No honest fallback for proof.** cro, storybrand and made-to-stick push testimonials, specific numbers, guarantees and urgency. All 18 leads refused because nothing true was published, and several noted the skills offer nothing for "no proof available, do not invent". top-design's rubric has no row for honesty or conversion. One lead noted that, under it, a dishonest page could outscore an honest one.
- **Missing cases.** No skill covers:
  - a page for two audiences (self-serve and sales: Okta, AuthZed, Descope);
  - a site that sells nothing (arXiv, Hacker News, Berkshire, Gutenberg, Archive, craigslist);
  - keeping density where density is the product (Hacker News);
  - keeping a brand whose "unprofessional" look is its fame (LINGsCARS);
  - which strengths of an already good page to protect.

**Self-review.** The leads' self-review scores, on top-design's weighted rubric, ran from 6.1 to 7.4. They were close to the critics' overall mean, and the leads were frank about the weak middle of their pages.

## What Design Soul could borrow

1. **Name the ONE action before designing**, and count the competing exits on the live page. This was the most consistent improvement in the round.
2. **An objection table as the plan for the middle.** Each section below the hero answers one named objection, using counters the organisation already publishes. This gives the middle a reason to exist, which is the weakness critics keep naming in both skills.
3. **Design the signature moment first, out of the product's own object**, and then require it to return in the middle and at the end. Wondel.ai has the first half of this rule; Design Soul's story arc has the second half. Together they would address reach, the weakest Wondel.ai score.
4. **The Jobs "show me" checks as a gate:** the phone at 390 px, the failure state and the empty state, each at the same quality as the hero. They caught real bugs that a squint test does not.
5. **Do not borrow** the gate ceremony, experiment cards that cannot run, the scroll and cursor effects, or the colour and font bans that override real brand assets.

## Honesty notes

- **Archive:** "A book every 23 seconds" is the lead's own arithmetic from the published figure of 3,700 books a day. It is not a published claim.
- **Permit:** the service DENY and agent ALLOW examples are illustrative. They were not checked against a real Permit policy model.
- **Descope:** the SDK snippet was written from memory and not run.
- **Berkshire:** the memorial band for Warren Buffett and the tribute from Greg Abel come from the live home page. They are not invented.
- **Phean:** the "wakes in seconds" claim is Phean's own copy and was not checked. Whether hosted Phean has a price is not shown, so the page makes no price claim.
- **LINGsCARS:** the T-Roc deal, £285 a month, and its terms come from the live site on the capture date. The inline notes about van and business pricing are the lead's reading and were not checked against the quote flow.
- **No invented content:** no page invents testimonials, customer quotes, prices, guarantees or scarcity. No picture was generated in this round; every image is the organisation's own or drawn in code.
- **Labels:** every page carries "Unofficial design concept. Not affiliated with …". Critics count that line and the "Illustration, not a live system" captions as maker's notes, which costs a little on finish.

## Limits

- **One critic per page**, and the critic is from the same model family as the leads. A one-point difference on a single site is noise.
- **Static screenshots** (first screen, full page, phone, squint, strip). Interaction is not scored. Hacker News' sticky chart column cannot appear in a static full-page capture, and the critic saw an empty right half, which likely cost that page.
- **No outside revision in round 5**, unlike round 4. The comparison with the round-4 draft is the fair one.
- **Effort and process:** leads and critics ran at medium effort. Leads answered the skills' questions as the owner, with public, qualitative evidence only. They wrote experiments but did not run them.
- **The skills were used as written at one revision.** The improve-website journey was followed in full, which may not be how an experienced user would use the set.
