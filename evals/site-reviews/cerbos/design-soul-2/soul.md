# Soul statement and position: Cerbos (round 2)

Round 1's statement (`../design-soul/soul.md`) is reused where it still holds. Every line is tier 2 (Cerbos's own site, captured 9 to 10 December 2026) unless marked. Changes from round 1 are marked **R2**.

| Line | Statement | Tier · confidence |
| --- | --- | --- |
| Who, when | An engineer or security lead whose permission checks are scattered through services, the week AI agents and MCP clients start calling those services. Today: if-statements in each service, or an engine assembled in-house. | 2 · inferred-high |
| The job | Decide in one place what each user, service or agent may do to each thing, and be able to say afterwards why. | 2 · inferred-high |
| The belief | "Authorization is its own layer of the stack." "Policies anyone can read." (about page) | 2 · observed |
| The enemy | "Scattered authorization logic creating blind spots"; "scattered if-statements" (home). | 2 · observed |
| The tension | Small and exact (one call, allow or deny, "< 1 ms decision time", open-source PDP) and also the whole governance record a CISO asks for. | 2 · inferred-high |
| The one detail | **R2:** The company is named for the dog at the gate, and its mascot already *is* the decider: in Cerbos's own hero art the identities (User, AI agent, MCP client, API, Workload) pass Cerbie and get a tick or a cross. Round 1's "one detail" (the sally/expense1 log line) is true and is now the category's default opening; it moves down the page. | 2 · observed |
| Only-ness | "The only authorization platform whose gatekeeper has a face: Cerbie, the dog at the gate, deciding for every identity from policies anyone can read." Substituted: Permit.io (a dog, in front of a castle, not deciding; Rego/Cedar) fails on "deciding" and "anyone can read"; OPA, OpenFGA, Casbin, Okta, Keycloak, Oso, AuthZed have no gatekeeper character. Holds; Permit.io is the near miss. | 2/3 · inferred-high |
| The refusal | **R2:** No decision panel in the first screen, no split. No shield, lock, navy or glow-on-dark. Who misses it: an engineer who wants proof in five seconds (it comes on the second screen and in the audit section, at scale). | lead's decision |
| The feeling, in order | 5 s: "a yellow gate with a little monster in it, letting things through or not." 30 s: "it is authorization for people, services and AI agents, and it shows me who got what." Carry away: Cerbie in the gateway. | 5 · inferred-low (hypothesis) |
| Voice | Plain, never bland. Dry, never cute (Cerbie does the charm). Exact, never jargon for its own sake. Owner's words only on the page. | 2 · inferred-high |
| Equity (proxy) | Cerbie and wordmark as served (December Santa-hat mark kept in the nav, as served on 9 Dec); yellow `#ffc11e`; ink `#1b1c1e`; the headline "Authorize every identity. Govern every action."; Book a demo / Try Cerbos; GitHub 4.7k; announcement bar. | 2 · proxy |
| Absent proof | Hub screenshots (sign-in), live playground (play.cerbos.dev refused in round 1), docs. | — |
| Life | 12 to 24 months; seen a few times per evaluation. | 5 · inferred-low |

## Position

- **Codes kept.** Nav, GitHub count, the two actions, the owner's headline and sentence, every home-page section in the owner's order, real logos, named quotes, compliance list, comparison table, the footer and its "What is Cerbos?" paragraph.
- **The code broken (R2).** The category's opening (round 1's batch): a real allow/deny decision in a panel beside a headline on a light ground. Replaced by **the gate itself, staged**: a full-width scene, Cerbie at the centre of a golden gateway, the identities the page names queued on one side and passing out the other with a tick or a cross, as Cerbos's own hero art already does in miniature.
- **The device.** The gate band: a full-bleed yellow field the page passes through. Each band holds one passage: who comes in, Cerbie, what goes out. It appears three times (hero, "Why Cerbos?", closing) and once small (the footer's sign-off). Between bands the page is warm paper and quiet.
- **The demonstration.** Lower, at scale: the audit-log section shows Cerbos's own sample decision entry large, as a record, not a hero panel.

## The three inferences this depends on
1. **Cerbie can carry an enterprise first screen.** Overturned by: the owner moving away from the mascot for security buyers.
2. **The tick/cross chips in Cerbos's hero art can be shown as illustration, not as claimed decisions.** They carry no reasons or policies and are labelled by nothing; overturned if the owner reads them as implying a specific behaviour (e.g. that AI agents are denied by default).
3. **A generated gateway in the style of Cerbos's own 3D pedestal is acceptable** as an illustrative extension. Overturned by the owner rejecting generated art; the version with Cerbos's own art (Cerbie on the yellow tile, `cerbos-logo.svg`, at the same size, no gateway) is specified in the plan.

## Pre-check (self-review)
- Ordinary places named in advance: **the footer** (Cerbie signs off the copyright row inside a small gate band; the "What is Cerbos?" paragraph stays) and **the comparison table's Cerbos column head** (a yellow column, the gate as a column).
