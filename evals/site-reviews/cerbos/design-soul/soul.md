# Soul statement: Cerbos

Entry: current site (headless, inferred) · 10 December 2026 · Confidence overall: medium. Every line is tier 2 (the subject's own site) unless marked; nothing is tier 1, because there is no owner in the room.

| Line | Statement | Tier | Confidence | Rests on |
| --- | --- | --- | --- | --- |
| Who, when | An engineer or security lead at a software company whose permission checks are scattered through services, the week AI agents and MCP clients start calling those services. Today they use if-statements in each service, or an engine they assemble themselves. | 2 | inferred-high | Home tabs (Security, Engineering, IAM); PDP page "Every permission change is a pull request"; quotes are engineers and CTOs |
| The job | Decide, in one place, what each user, service or agent may do to each thing, and be able to say afterwards why a given request was allowed or denied. | 2 | inferred-high | Home "Capture every decision", "Trace policy lineage"; about "provides evidence of every decision" |
| The belief | "Authorization is its own layer of the stack." "Policies anyone can read." | 2 | observed (about page, "What we stand for") | Quoted |
| The enemy | "Scattered if-statements" / "scattered authorization logic creating blind spots". | 2 | observed (home) | Quoted |
| The tension | Small and exact (one call, allow or deny, under a millisecond, an open-source engine free forever) and also the whole governance record a CISO asks for. | 2 | inferred-high | PDP page "free to run forever"; home audit section |
| The one detail | A decision is a sentence with a reason: principal `sally`, action `view`, resource `expense1`, `EFFECT_ALLOW`, decided by `resource.expense.vdefault`. The rule that decided it is YAML a person can read. | 2 | observed (audit-logs and human-readable pages) | Sample log and policy on cerbos.dev |
| Only-ness | "The only authorization platform named for the dog at the gate whose open-source decision point answers allow or deny from YAML policies anyone can read, and records the exact policy behind each answer." Substituted: Permit (OPA/Cedar policies, also logs decisions, also a dog, not "the dog at the gate"): fails on YAML and name. OPA (Rego, no managed record): fails. OpenFGA (relationship model): fails. Casbin (CONF/PERM): fails. Okta, Keycloak (authentication/IAM, not resource-level decisions): fail. Holds. | 2/3 | inferred-high | Cohort captures |
| The refusal | No symbol for security in the hero: no shield, lock, glow, castle or abstract identity chips. The first screen shows a real decision and the rule that made it. Who misses it: a buyer who wants the reassuring "enterprise security" look at a glance; the current hero's chip animation. | — | lead's decision | field.md code to break |
| The feeling, in order | 5 s: "this is the gate, and I can read why it let that through." 30 s: "it covers people, services and agents, and it is open source underneath." Carry away: Cerbie at the gate, and one log line. | 5 | inferred-low | hypothesis |
| Voice | Plain, never bland. Dry, never cute (Cerbie does the charm). Exact, never jargon for its own sake. Welcome: "Every request stops here. Every answer has a reason." (lead draft, NOT for copy until owner confirms; copy uses owner lines). Error (404): "Denied: this page does not exist. Nothing was logged against you." (lead draft, hypothesis). | 2 | inferred-high | About page and PDP page voice |
| Equity to keep (proxy) | Cerbie and wordmark as served; yellow `#ffc11e`; the headline "Authorize every identity. Govern every action."; black filled primary button; GitHub 4.7k beside the mark; Book a demo + Try Cerbos. | 2 | proxy, not measured | field.md equity audit |
| Absent proof | No live Hub screenshot (sign-in; play/docs hosts refused). No figure for MAP counts by customer. The "10 billion decisions a month" and "thousands of companies" lines are on the about page only, not the home page; carried only if placed as found. | — | — | — |
| Life of the piece | 12 to 24 months; seen a few times per evaluation. Slow currents only. | 5 | inferred-low | — |

## Position
- **Codes kept.** Top nav with Solutions, Product, Resources, Pricing; GitHub count by the mark; the two actions (Book a demo, Try Cerbos) in the first screen; the owner's headline; real customer logos and named quotes; compliance list; the footer link map as on the site.
- **The code broken.** The category puts a symbol in the hero (castle photo, glowing stars, dot graph, rotating word, and Cerbos's own chips). Replaced by **one real decision set as type**: the request, the answer and the policy line that decided it, from Cerbos's own sample. Shows in the first screen.
- **The claim.** Every answer Cerbos gives can be read, and traced to the rule that gave it. (Made from owner lines: "Policies anyone can read", "See the exact policy, version, and release behind each decision".)
- **The demonstration.** `sally` · `view` · `expense1` → `EFFECT_ALLOW`, `resource.expense.vdefault`, beside the four YAML lines that allow it.
- **The device.** The decision line: who, does what, to what, then ALLOW or DENY in a yellow or black block, with the rule's name after it. Survives in monochrome (ALLOW is ink-on-yellow, DENY is yellow-on-ink) and at favicon size reduces to Cerbie's tile, which already is the brand's icon.

The claim, demonstration and device are one idea: the gate's answer, with its reason.

## Verdicts on the moment

| Current | Stage | Evidence | Verdict | Shows in | Because |
| --- | --- | --- | --- | --- | --- |
| Real product in the hero | rising | zeitgeist snapshot; OPA only in cohort (1 of 6) | ride | first screen: the decision and its rule | the mechanism is the difference |
| Symbol for security (shield, lock, glow, navy) | saturated in category | 5 of 6 cohort heroes | refuse | first screen has no shield/glow; Cerbos's own shield art is not used | security buyers are leaving it; Cerbos has a real artefact instead |
| Cute mascot for AI products | peaking | snapshot; Permit's dog | keep the convention (not adopt) | Cerbie stays as mark and as the gatekeeper in the closing section | Cerbie predates the trend (2021, named for Cerberus); the reason is written on their about page |
| Mono as brand voice | saturated | both builders' lists | refuse | mono only inside real policy and log text; labels in the body face | the code is real, the costume is not |
| Dark, dense, thin-bordered product page | saturated | snapshot; 4 of 6 dark heroes | refuse | light ground with one yellow field | yellow is theirs; dark is everyone's |
| "AI" as headline word | peaking | 3 of 6 | keep only as found | "AI agents" in the sentence and use-case list, as the owner wrote it | it is a fact of the product, not a mood |
| Plain, specific copy with a number | rising | snapshot | ride | "< 1 ms decision time", "4.7k", the decision line | owner's own figures |
| Fade-up on every section | fading | snapshot | refuse | no section reveals; one authored moment only | — |

## The three inferences this depends on
1. **Engineers and security leads both need to see the decision, not the platform.** Overturned by: owner data showing demo requests come mostly from executives who never read code; then the decision line would move below the fold.
2. **The YAML policy and sample log on the site are representative and may be shown on the home page.** Overturned by: the owner saying the sample is outdated or that policies are no longer YAML-first (e.g. Hub's visual editor leads).
3. **Cerbie is equity worth staging larger.** Overturned by: a brand refresh in progress, or the owner seeing Cerbie as a developer-era asset they are moving away from for enterprise buyers.

## Paper pre-check (self-review)
- Only-ness substituted with each cohort name: holds (see table).
- Refusal: no security symbol in the hero. Who misses it: a buyer reading familiarity as safety, and the current chip animation's author.
- Ordinary place chosen in advance: **the 404 / the footer** — the footer's last line keeps one decision line (the site's own "What is Cerbos?" paragraph stays; the decision device marks the copyright row). Second ordinary place: the pricing link row.
