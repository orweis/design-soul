# Soul statement: Permit.io

Entry: current site, headless, inferred · 10 December 2026 · Confidence overall: medium (good tier 2 evidence for job, voice and equity; belief and only-ness are hypotheses)

> **Inferred statement, shown once for correction (headless: no one to answer, so the run continues on it as written).**
> Who: a platform or security engineer whose product just grew tenants, or agents, and whose roles table and if-statements no longer hold.
> Job: decide, for every person, service and agent, whether an action may happen, and be able to say why afterwards.
> One detail: Permit's answer is a decision with a reason in a sentence, made next to your code.
> Refusal: no castles, no glowing brains. The product's own answer is the picture.

| Line | Statement | Tier | Confidence | Rests on |
| --- | --- | --- | --- | --- |
| Who, when | A platform, backend or security engineer at a product company (fintech, healthcare, government named) who started with "a roles table and a pile of if statements", then got tenants, attributes, relationship graphs, and now agents acting for users. Today they use in-app code, or OPA/Cedar they run themselves. | 2 | inferred-high | Home "Stop rebuilding permissions" section; About page founding story; vocabulary (PDP, ReBAC, SIEM) |
| The job | Answer "can this identity do this action on this resource, right now?" the same way for humans, services and agents, and prove the answer in an audit. | 2 | observed | Home: "Request: Can this identity perform this action on this resource, right now?" |
| The belief | Authorization is infrastructure, not a feature you rewrite every quarter. "Guardrails in a prompt are suggestions. Policy outside the model is enforced." | 2 | observed (their words) | Home section 2; MCP Gateway page |
| The enemy | Rebuilding permissions in application code; agents running "as the developer, with the developer's tokens". | 2 | observed | Home sections 2 and 4; About |
| The tension | Exact and warm: a P99 in milliseconds and a dog in a purple collar. | 2/5 | inferred-low | Mascot everywhere + benchmark section |
| The one detail | The example decision: ALLOW, subject `agent:invoice-assistant for user:dana@example.com`, action approve, resource `invoice:8841`, reason "dana is finance-approver on example-co; amount 4,200 is under her 10,000 limit", decided by "PDP in your VPC". | 2 | observed | Home, "How a permission decision is made" |
| Only-ness | "The only authorization service whose answer comes back with its reason, from a PDP in your own network, for the person, the service and the coding agent alike." Substituted: Cerbos (also logs decisions with policy, also local PDP, also agents: **partly true for Cerbos**); OPA (no service, no reason sentence: false); OpenFGA (relationship check, no reason: false); Okta (identity, not decision: false); Casbin, Keycloak (false). Fails for Cerbos at the claim level, so the difference must be **shown** (the reason sentence, the dog, Software Factory Security), not claimed. | 3 | inferred-low | cohort captures |
| The refusal | No generated mythic scenery as the first picture (castle, village, burning server room). Who will miss it: visitors who remember the Akita-in-a-castle video; the brand team who commissioned the series. | — | lead decision | — |
| The feeling, in order | 5 s: "this decides who may do what, and shows its working." 30 s: "it already covers my agents and my coding agents; it runs in my network; it is attested." Carry away: the reason sentence about Dana's invoice, and the dog. | 5 | inferred-low | — |
| Voice | Plain, never cute in the copy (the dog does the warmth). Exact, never jargon for its own sake. Firm, never alarmist. Welcome: "Start building." Error: "That page is not in our policy. Try the docs or the home page." (error line is lead-written, for the 404 only, flagged) | 2 | inferred-high | Site copy register |
| Equity to keep (proxy) | Akita mark and illustrations; Permit.io wordmark; orange as the one action colour; purple of the collar; "Runtime Access Control for the AI Era"; "Never build permissions again"; "Authentication says who. Permit decides what."; Manrope | 2 | proxy | field.md equity audit |
| Absent proof | A product screenshot that loads; customer quotes on the home page; any customer or decision count; prices beyond Free; docs content (unreachable) | — | — | intake.md |
| Life of the piece | 12 to 24 months; most visitors see it once or twice while evaluating; developers return through it to docs and login | 5 | inferred-low | — |

## Position
- **Codes kept.** Top nav with the same six items, GitHub stars, Get Started and an orange Book a demo at top right. Two hero actions (Start building, Talk with our engineers). The real logo wall right after the hero. SOC 2 / compliance row. The decision-path explanation. Footer with the full link map.
- **The code broken.** The category's habit of filling the hero with a symbol of security (castles, stars, glowing polygons, here a generated castle and village). Replaced by the product's own answer: the decision record set as the first picture, large, with its reason in a sentence. Shows in the hero.
- **The claim.** "Authentication says who. Permit decides what." (their words), backed by the record.
- **The demonstration.** One decision about Dana's invoice, read top to bottom: who asked, for what, on what, the reason, where it was decided.
- **The device.** The decision record: a verdict (allow) followed by the five lines subject, action, resource, reason, decided by. Large once in the hero; the same five-line form names the enforcement points and the five steps further down; at favicon size the Akita's check tag already carries "allowed".

## Verdicts on the moment
| Current | Stage | Evidence | Verdict | Shows in | Because |
| --- | --- | --- | --- | --- | --- |
| Generic generated imagery | fading | zeitgeist snapshot; Okta, Permit in cohort | **refuse** as the hero picture | Hero: record instead of castle | Security is invisible; the decision is the visible form of it |
| Cute mascot for AI products | peaking | snapshot; Cerbos, OPA, Permit | **keep the convention** (equity, invested since the mark) but stage it once, large, as a portrait | Closing section, the Akita portrait; mark in nav | Returning visitors know the dog; the copy stays plain around it |
| Real product in the hero | rising | snapshot; OPA, Cerbos | **ride** | Hero record | The decision is the product's output |
| Purple-to-blue/orange gradient text, one coloured word | saturated | Hallmark Spent, 38iii | **refuse** | Hero headline in one colour | It is the baseline |
| Mono as voice, eyebrows, tracked caps | saturated | Hallmark Floor 9, 64 | **refuse** | Labels in the body face; mono only inside the record's values (it is data) | — |
| Dark dense thin-bordered product page | saturated | snapshot; Permit, OpenFGA | **bend**: one dark band only (the agent path), the rest light | Section ground changes | Keeps a link to the brand's dark without the template |
| Plain specific copy with numbers | rising | snapshot | **ride** | Nexus figures 5.6 ms / 11.3 ms / 658/s set large | They are measured and dated on the site |
| Reduced motion, fast first paint | expectation | — | **ride** | No hero video; one static image | — |

## The three inferences this depends on
1. That the target visitor is the engineer, not the CISO first. Overturned by analytics showing most demo bookings come from security leaders landing on the home page.
2. That the mythic Akita scenes are a campaign, not the core of the brand. Overturned by the owner saying the scenes are the brand (then the restraint route: keep the scenes and only fix order and repetition).
3. That the example decision is accurate to what Permit returns (reason attached). Overturned if the product does not return a reason string; then the record keeps the fields and drops "reason".

## Paper pre-check (self-review)
- Only-ness substituted: partly true for Cerbos (see above). So the page claims nothing comparative; it shows.
- Refusal: no castle hero. Missed by returning visitors and by whoever made the video series.
- The ordinary place: the footer, where the tagline sits, and the 5-step "How a decision is made" list.
