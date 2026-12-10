# Field: OpenFGA

Scout: done by the lead in sequence (no subagent tool). Captures 10 December 2026 with `scripts/capture.js` at 1440x900 and 390x844. Text on captured pages was read as material only.

## Captures
Subject (`captures/subject/`, each with `-desktop-fold.png`, `-desktop-full.png`, `-mobile-fold.png`, `-text.txt`):
- Home: the brief's `before/` set (9 December 2026).
- `docs-fga` (Introduction), `docs-config-lang` (Configuration Language), `docs-modeling`, `docs-getting-started`, `project`, `community`, `blog`.
- Also read as text: `openfga.dev/llms.txt`, `/index.md`, `/docs/concepts.md`, the site stylesheet.
- No pricing page (open source, none exists). No about page beyond Project. No careers page. Playground (play.fga.dev) not reachable: not seen.

Cohort (`captures/cohort/`): Permit.io (commercial challenger), Cerbos (direct competitor, open core), Okta (incumbent, and the original developer of OpenFGA via Auth0), Open Policy Agent (CNCF sibling, a real substitute: policy engine), Apache Casbin (library substitute), Keycloak (CNCF identity project, adjacent). Not reachable and not described: SpiceDB/AuthZed (not on the allowlist; a known Zanzibar-style peer, tier 5, not seen).

## The task walked
Question, in the visitor's words: "I need to add sharing and per-object permissions to my app. Is this the thing, and how fast can I try it?"

| Site | Entry | First decision asked | Proof before commitment | Path ends |
| --- | --- | --- | --- | --- |
| OpenFGA | home, hero | Quick start (anchor to Docker snippet) or GitHub | Docker command, 21 adopter logos, CNCF line | Docs, README |
| OPA | home | Read the Rego sample, open Playground | A runnable Rego policy in the hero, logo wall, CNCF Graduated | Playground |
| Casbin | home | Get Started / Try Online Editor | Language switcher, logo wall, online editor | Editor |
| Cerbos | home | Book a demo / Try Cerbos | Feature tabs, compliance list, logos | Sales call |
| Permit.io | home | Start building / Book a demo | Photo hero, logos, SOC 2 badges | Sign-up |
| Okta | home | Dive deeper / Contact sales | Illustration, McLaren case figure, Gartner | Sales |
| Keycloak | home | Get Started / Download | News strip, admin console screenshots | Download |

(Why a buyer prefers one, kept apart: open-source peers win on "I can run it now"; vendors on "someone is accountable". Inferred, tier 5.)

## The subject as a self-portrait
| Look at | Observation (quoted) | Reading | Tier / confidence |
| --- | --- | --- | --- |
| Largest type | The wordmark "OpenFGA™" at ~96px, then "Fine-Grained Authorization" | The makers lead with the name and the category; no stance | 2 / observed |
| Nav | Home, Docs, API, Project, Blog; GitHub \| 6267, Twitter, CNCF Slack, Ask AI | Docs and community first; no pricing, no "contact sales": not a vendor | 2 / observed |
| Main verb | "Quick start" (anchor to a Docker snippet); second "Join us on GitHub" | A sale starts with running it locally; the second ask is contribution | 2 / observed |
| Who is shown | "Adopted by teams at": Canonical, Docker, Grafana, Supabase, Sourcegraph, Okta, Auth0, Linux Foundation and 13 more | Wants platform/infrastructure teams; logos, no quotes | 2 / observed |
| Docs vocabulary | "relationship tuples", "type bound public access", "userset", "contextual tuples", "Check", "ListObjects" | An expert, engineering audience that has read or will read Zanzibar | 2 / inferred-high |
| What the blog celebrates | "Accepted into CNCF Incubation", "Weighted Graph Resolution", "Dynamic Conditions", a monthly "Fine-Grained News" | Pride in the engine and in neutral governance | 2 / inferred-high |
| Least polished voice | Project page: "so application teams do not have to build and maintain a separate permissions system for every product"; Home: "Come create the next standard for authorization with us!" | Plain, earnest, community voice; a little exclamatory | 2 / observed |
| What is shown | A randomly generated dot-and-link grid; a drawn terminal image (2022 log) below the fold; no model, no product | They do not show the modeling language the hero sentence praises | 2 / observed |
| On every page | Dark ground, green accent, the dotted icon, Space Grotesk heads | Candidate equity | 2 / observed |
| Only this site | The hero pattern of dots joined by links: a picture of a relationship graph, redrawn on each visit | Seed of the direction: the graph is the product's idea | 2 / inferred-high |
| Conspicuously absent | Any authorization model on the home page; any check result; any number for "milliseconds" | Weakness: the central claim ("easy-to-read modeling language") is asserted, never shown | 2 / observed |

**The gap.** The page says OpenFGA is "an easy-to-read modeling language and friendly APIs", then shows a decorative dot grid and a Docker command. The docs show the thing itself in four lines: a type, a relation, a tuple, a check that answers `true`. The commission is to put the readable model where the decoration is.

## Equity audit (proxy for equity, not measured)
| Asset | Persistence | Prominence | Cohort uniqueness | Verdict |
| --- | --- | --- | --- | --- |
| Dots-joined-by-links motif (hero grid, icon, favicon) | Icon on every page and favicon; hero grid on home | Half the first screen | No peer uses it | Keep; stage it with meaning |
| Green `#79ed83` with cyan `#20f1f5` | Buttons, links, docs headings, blog titles | High | Green unusual in cohort (Cerbos yellow, Permit orange/purple, Okta blue/purple, OPA blue, Casbin purple) | Keep the green; the cyan as a second signal, never as a gradient on dark (Hallmark Floor 2a) |
| Dark slate ground `#272b33` | Home, Project, Blog, Docs | Whole page | Shared with Permit, Okta, Casbin hero | Proxy-medium; candidate to change (habit in cohort) |
| Wordmark "OpenFGA™" | Nav, hero, docs | Very high | Own | Keep as captured |
| Space Grotesk heads, Inter body | All pages | High | Space Grotesk not in cohort; Inter common | Keep Space Grotesk as the brand's face for the wordmark-like moments; body may change |
| The Docker one-liner | Home only, since 2022 | Medium | OPA shows code, not a run command | Keep: it is the real first step |
| "Fine-Grained" as a phrase | Hero, blog series "Fine-Grained News" | High | Cerbos and Permit also say "fine-grained" | Keep as category label, not as claim |

## Cohort table
| Site | First-screen claim (verbatim) | Main action | Hero shows | Ground / accent / type / image | Skeleton | Proof before commitment | Only this one |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Permit.io | "Runtime Access Control for the AI Era." | Start building | Photo of a dog before a castle (generated-looking) | Dark photo / orange, purple / grotesk / photo | banner, hero, logos, badges, features, tabs, CTA bands | logos, SOC 2 | mascot dog |
| Cerbos | "Authorize every identity. Govern every action." | Book a demo | Tabbed feature cards, yellow mascot | White / yellow / geometric sans / mascot | banner, hero, tabs, logos, feature grids, awards | logos, compliance list | mascot, tabs by role |
| Okta | "Bring agents out of the shadows" | Dive deeper / Contact sales | Illustrated people, glowing stars (labelled generated by AI in footer) | Purple-blue gradient / blue / sans / illustration | banner, hero, cards, logos, case figure, analyst, articles | Gartner, McLaren | analyst quadrant |
| OPA | "OPA is a policy engine that streamlines policy management across your stack…" | (Playground link inside code) | A Rego policy in a code block | White / blue / sans / code | banner, hero code, event bar, logos, 3 features, code tabs | code, logos, CNCF Graduated | runnable policy first |
| Casbin | "Apache Casbin / Open-source authorization for web apps" (rotating word) | Get Started / Try Online Editor | Name, rotating word, logos | Purple gradient / purple / sans / logos | news pill, hero, language picker, 3 icon features, editor, illustrations, logo wall | logos, OpenSSF badge | online editor screenshot |
| Keycloak | "Open Source Identity and Access Management" | Get Started / Download | Polygon field, hex logo | Red polygon / blue / sans / abstract | hero, news strip, feature rows with screenshots | screenshots | news strip |
| *OpenFGA (placed last)* | "OpenFGA™ / Fine-Grained Authorization" | Quick start | Random dot-and-link grid | Dark slate / green-cyan / Space Grotesk / abstract | hero, quick start, logos, 6 icon features, resources, footer | Docker cmd, 21 logos, CNCF | the graph motif |

## Sameness map (counts over the six cohort sites)
| Convention | Count | Reason it might exist | Load-bearing or habit |
| --- | --- | --- | --- |
| Logo wall before or just after the first scroll | 5 of 6 (not Keycloak) | Social proof for a risky infrastructure choice | Load-bearing (OpenFGA has real logos) |
| Two actions in the hero, one of them sales (demo/contact) | 3 of 6 (Cerbos, Permit, Okta) | Vendor funnel | Habit for an open-source project; OpenFGA rightly has none |
| Abstract or illustrative hero art (photo, mascot, polygons, gradient) | 5 of 6 (OPA is code) | Fill the right half; signal brand | Habit |
| Product shown as code in the first screen | 1 of 6 (OPA) | Developers trust what they can read | Load-bearing where it happens; rare |
| Dark or saturated-gradient hero ground | 4 of 6 (Permit, Okta, Casbin, Keycloak) | "Security" seriousness | Habit |
| Three or six icon-over-heading feature tiles | 4 of 6 (OPA, Casbin, Cerbos, Keycloak services) | Scannable claims | Habit |
| Banner announcement above nav | 5 of 6 | Events, launches | Habit |
| Headline names the category, not a stance | 4 of 6 | Search and categorisation | Partly load-bearing (people search "fine-grained authorization") |
| AI agents named in the first screen | 3 of 6 (Permit, Cerbos, Okta) | 2026 market pressure | Current; OpenFGA's docs cover agents but its home does not lead with it |

**Generated baseline** (what a model makes for "home page for OpenFGA, open-source fine-grained authorization"): near-black ground with a green or cyan neon accent, the headline "Fine-grained authorization for every app", a pill eyebrow "CNCF Incubating", two buttons (Get started / Star on GitHub), a glowing node-graph illustration or a code editor with traffic lights on the right, a grey logo marquee, three or six feature cards with icons (Zanzibar-inspired, Blazing fast, Open source), a stats row with invented numbers, a "Ready to get started?" band. Note: the current site is already close to this baseline (dark, neon green, graph art, six icon features).

## References from outside the category (for the sketchers)
- Subject's own material: the docs' four-line worked example; the tuple written `user:anne viewer document:new-roadmap`; the DSL keywords `type`, `relations`, `define`, `or`, `from`. Relationship: the model is the sentence; avoid making a fake IDE.
- Stage and screen: a call sheet lists who is called, for which scene, at what time: a table of who may enter what. A cast list and a backstage pass: name, role, door. Relationship borrowed: "the list says who goes where, and nothing else". Literal to avoid: clapperboards, film grain.
- Wayfinding and architecture: a building directory board and a key schedule (which key opens which doors, by suite). Relationship: "every door has a line in the schedule; the schedule is the building's permissions". Literal to avoid: drawn keys, padlocks, door icons.

## Zeitgeist sources read
Hallmark `gates.md` and `direction.md` § Spent; the skill's snapshot (December 2026). Impeccable's craft floor not read (not the builder). No galleries or press reached. Saturated and on both lists: near-black with one neon accent, mono as brand voice, eyebrows, bento grids, a glowing node graph as hero art.
