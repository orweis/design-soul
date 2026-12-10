# Soul statement: OpenFGA

Entry: current site (headless, inferred) · 10 December 2026 · Confidence overall: medium. Unofficial concept.

| Line | Statement | Tier | Confidence | Rests on |
| --- | --- | --- | --- | --- |
| Who, when | A backend or platform engineer who has just been asked for per-object sharing ("share this folder with a teammate", "only the doc's editors can see it") and who today has a roles table and if-statements; reading the home page before deciding whether to run the Docker command | 2 + 5 | inferred-low | Docs modeling guides (Direct Access, User Groups, Parent-Child Objects, Public Access); Project page "so application teams do not have to build and maintain a separate permissions system"; adopter list is platform companies |
| The job | Answer "may this user do this to this object?" in one call, from rules the whole team can read, without writing that logic into every service | 2 | inferred-high | Concepts: "answers authorization checks by determining whether a relationship exists between an object and a user"; Home: "powerful enough for engineers, but friendly enough for other stakeholders" |
| The belief | Access is a relationship between a user and an object, written down as a tuple, and the model that relates them should be readable by people who are not engineers | 2 | observed (the second half quoted) / inferred-high (the first) | Home: "The modeling language is powerful enough for engineers, but friendly enough for other stakeholders on your team as well."; Concepts: the tuple definition |
| The enemy | Authorization logic scattered through application code | 2 | observed | Docs: "Move authorization logic outside of application code, making it easier to write, change and audit." |
| The tension | Google-scale design (Zanzibar) held as something you can start with one Docker command | 2 | inferred-high | "takes the best ideas from Google's Zanzibar paper"; "Trying OpenFGA is as easy as…"; "works just as well for small startups and hobby programmers…" |
| The one detail | Four lines from the docs: `define viewer: [user] or editor`, the tuple `user:anne editor document:new-roadmap`, and a check for `viewer` that returns `{ "allowed": true }` because editor implies viewer | 2 | observed | `docs/concepts` (implied relationship example) |
| Only-ness | "The only CNCF authorization project that stores access as Zanzibar relationship tuples, with a model a non-engineer can read." Substitutions: OPA (CNCF, but policies in Rego, not tuples: false); Keycloak (CNCF, identity and sessions: false); Cerbos (policies, not CNCF: false); Permit.io (commercial service built on OPA/Cedar/OPAL: false); Casbin (Apache, PERM config: false); Okta (vendor; Auth0/Okta originally developed OpenFGA but sells the hosted product: false). SpiceDB not seen, not CNCF per prior knowledge (tier 5). | 2 + 3 | inferred-high | Project page; cohort captures |
| The refusal | No abstract art standing in for the product, no sales funnel, no invented numbers. Missed by: anyone who wants a "how fast" figure (the site gives only "milliseconds") and anyone who liked the generative dot grid as decoration | lead | decision | |
| The feeling, in order | 5 s: "this is authorization as relationships, and I can read it". 30 s: "I could run it now, and teams I know already do". Carry away: the four lines and the Docker command | lead | hypothesis | |
| Voice | Plain, never cute. Exact, never jargon for its own sake (use the docs' own nouns: type, relation, tuple, check). Open, never salesy. Welcome: "Run it locally in one command." Error: "That check returned false: no tuple relates user:anne to document:new-roadmap." (both built from the site's own words; the error line is a pattern, not page copy) | 2 + lead | inferred-high | Site and docs register |
| Equity to keep (proxy) | Wordmark OpenFGA™ as captured; the dots-and-links icon; the green; Space Grotesk; the Docker snippet; the 21 adopter logos; the CNCF line; nav order Docs, API, Project, Blog, GitHub, Slack | 2 | proxy, not measured | Equity audit in `field.md` |
| Absent proof | Latency numbers; adopter quotes or case figures on the home page; a Playground screenshot (host not reachable); team | 2 | observed absent | |
| Life of the piece | Years; returning visitors are contributors and adopters who come for Docs and GitHub | 5 | inferred-low | Nav weight on Docs, GitHub, Slack |

## Position
- **Codes kept.** Top nav with Docs, API, Project, Blog, GitHub (with its star count), Slack; "Quick start" as the main action and the Docker snippet as its destination; the adopter logos as the proof; CNCF and Linux Foundation lines; the footer's legal sentence verbatim; a code face for code only.
- **The code broken.** The category's decorative hero art (5 of 6 peers, and the current site's own random dot grid) is replaced by the product's own model and data: the dots and links stop being random and become a real relationship (user, relation, object) drawn from the docs' example, with the DSL line beside it. Shows in the first screen.
- **The claim.** Access is a relationship you can read. (Hypothesis: steers emphasis; the page copy itself stays in the site's words: "easy-to-read modeling language".)
- **The demonstration.** The four-line docs example: a model line, a tuple, a check, `allowed: true`.
- **The device.** The tuple as a line: two dots joined by a labelled link, `user:anne` ●—editor—● `document:new-roadmap`. It is the existing icon's dot-and-link, made to carry a word. Small: two dots and a stroke (the existing favicon already is this). Monochrome-safe.

Claim, demonstration and device are one idea: the relationship between a user and an object, written down.

## Verdicts on the moment
| Current | Stage | Evidence | Verdict | Shows in | Because |
| --- | --- | --- | --- | --- | --- |
| Real product in the hero | rising | OPA 1 of 6; snapshot | ride | first screen: the model and check, as text | developers trust what they can read; it is the gap the site has |
| Near-black with one neon accent | saturated | both builder lists; current site | refuse (bend the ground) | page ground | move to the brand's slate-free light or keep dark only where it serves; decided in sketches |
| Glowing node graph as hero art | saturated | generated baseline; current site; Okta stars | refuse as decoration, keep as data | the hero graph has 3 to 5 labelled nodes from the docs, not 120 random ones | the motif is equity; randomness is what made it decoration |
| Mono as brand voice | saturated | Hallmark 64; snapshot | refuse | labels and headings in the sans; mono only inside code and tuples | code is code |
| Eyebrows, pills ("CNCF Incubating" chip) | saturated | Hallmark 54 | refuse | the CNCF fact becomes a sentence with its date in its own section | |
| Logo wall | load-bearing | 5 of 6 | keep | one quiet band, real SVGs as captured, no marquee | real proof, and the site already has it |
| AI agents in the hero | current | 3 of 6 | ignore on the home first screen | (docs cover agents; the home page carried no agent copy, so none is added) | adding it would add a claim the home page never made |
| Reduced motion, fast first paint | expectation | snapshot | ride | no scripted hero; static SVG | |

## The three inferences this depends on
1. The visitor's question is "can I read and model my permissions in this?", not "is it a safe vendor?". Overturned by analytics showing most home visits go straight to Docs/GitHub from search with no time on the hero, or by the owner saying the home page's job is adopter reassurance.
2. Showing the docs' `user:anne` example on the home page reads as product, not as toy. Overturned if maintainers consider the example too trivial for the audience (then use the Configuration Language sample model instead).
3. The random dot grid is decoration the owners will trade for a meaningful graph. Overturned if it is a cherished brand asset in the community (then keep it as a quiet band and make only the hero graph meaningful).

## Paper pre-check (self-review)
- Only-ness substituted with each cohort name: false for all six (above).
- The refusal and who misses it: no decorative art, no sales path, no invented numbers; missed by people who wanted a speed figure and by fans of the generative grid.
- The ordinary place: the footer and the "Get involved" section. The idea should appear there as a tuple (`you contributor openfga`)? No: that would invent copy. The ordinary place chosen is the **Quick start code block**: after the Docker run, the next lines a reader sees are the model and tuple they would write first. Second ordinary place: the favicon/icon, which already is two dots and a link.

## Shown to the user
Headless: no one to show. This block goes at the top of the delivery for the owner to correct.
