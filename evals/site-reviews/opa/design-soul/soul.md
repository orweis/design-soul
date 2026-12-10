# Soul statement: Open Policy Agent

Entry: current site (headless, inferred) · 10 December 2026 · Confidence overall: medium. Unofficial concept.

| Line | Statement | Tier | Confidence | Rests on |
| --- | --- | --- | --- | --- |
| Who, when | A platform or security engineer who has just found the same authorization `if` copied into a third service, or has been asked to prove who could do what last quarter, and opens openpolicyagent.org from a CNCF listing, a Kubernetes admission doc or a colleague's link. Today the policy lives inside each service. | 2 docs vocabulary + 5 prior | inferred-low (the episode is a prior; the audience is inferred-high) | Docs vocabulary ("AdmissionReview", "decision logs", "bundles"); Philosophy: "policy is often a hard-coded feature of the software service it actually governs" |
| The job | Take the rule out of the code, write it once where the people responsible for it can read it, and have every service ask for the answer. | 2 | inferred-high | Philosophy: "so that the people responsible for policy can read, write, analyze, version, distribute, and in general manage policy separate from the service itself" |
| The belief | Policy decision-making should be decoupled from policy enforcement, and a decision need not be a yes or no. | 2 | observed | Docs intro: "OPA decouples policy decision-making from policy enforcement." "Policy decisions are not limited to simple yes/no or allow/deny answers." |
| The enemy | Policy hard-coded into the service it governs. | 2 | observed | Philosophy page, verbatim above. Not a competitor. |
| The tension | General enough for anything (Kubernetes, Envoy, Terraform, SSH, agents) yet exact enough to print one specific decision. | 2 | inferred-high | the four tabs; docs use-case list |
| The one detail | Every example ships with its input, and two print the decision the policy returns: `{"allow": false}` for Alice editing Bob's pet, and `["Tool Bash is not allowed", "WebFetch can only load from HTTPS URLs"]` for an agent's tool calls. Three of five open on `default allow := false`. | 2 | observed | home page HTML |
| Only-ness | The only policy project whose home page can answer a real request with a real, readable decision, in a language (Rego) that works the same for an API, a cluster and an agent. Substitution: Cerbos (YAML policies, sells a platform), OpenFGA (relationship model, no general input), Casbin (a library with a CONF model), Permit (a service built on OPA among others), Keycloak (authentication), Okta (identity suite): none can print a Rego decision from arbitrary JSON. Holds. | 2/3 | inferred-high | cohort captures |
| The refusal | No slogan headline, no picture that is not the product, no feature-card triplet with clip-art icons, no "AI era" line. Missed by: an evaluator who scans for a category word; the people who chose the 3D icons. | lead | decision | sameness map |
| The feeling, in order | 5 s: "this is a thing I send a request to and it answers". 30 s: "the same language decides an API call, a pod and an agent's tool call; big regulated companies run it; it is CNCF graduated". Carry away: `default allow := false`, and where the Playground is. | lead | hypothesis | |
| Voice | Plain, never salesy. Exact, never cold. A maintainer's warmth ("We need your input"), never cute. Welcome: "Send OPA some input. Read the decision." Error: "That input is not valid JSON, so OPA has nothing to decide on. Check the brace on line 3." | 2 (from the site's least polished lines) | inferred-high | "The examples below are interactive!", "We need your input" |
| Equity to keep (proxy) | The helmet mark and its split slate halves; Rego as the first object; the logo wall; CNCF Graduated line; nav order (Docs first, Play external). | 2 | proxy, not measured | equity audit in field.md |
| Absent proof | No metric (no latency figure for "built for speed", no adoption count, no star count), no quote, no per-company use case, no photograph, the Maintainer Track video (blocked), the Playground (not seen). | 2 | observed | intake |
| Life of the piece | Years; a project home revised a few times a year (banner per event). Most visitors return often and go straight to Docs or Play. | 5 | inferred-low | nav order |

## Position
- **Codes kept.** Nav in its order with Docs first and Play as an external link; GitHub and Slack marks; code shown as code, highlighted; the adopter logo wall; CNCF Graduated in the footer; legal footer text verbatim; a dismissible event banner.
- **The code broken.** The category's first screen is a slogan beside a picture that is not the product (6 of 6 cohort sites). Here the first screen is one real request and the decision OPA returns, set larger than any headline. Shows in: the hero.
- **The claim.** OPA answers your software's policy questions with a decision you can read. (Built from docs sentences; no new claim.)
- **The demonstration.** Alice tries to `PUT` Bob's pet; the policy reads `input.user == input.owner`; OPA returns `{"allow": false}`. Then the same engine, same language, returns two deny messages for an AI agent's tool calls.
- **The device.** The split from the helmet mark: a light slate half holds what the service sends (input), a dark slate half holds what OPA returns (the decision). It is the mark's own construction, it is the project's architecture (decision decoupled from enforcement), it works in monochrome and at favicon size because it is the favicon.

Claim, demonstration and device are one idea: the decision, separated from the service and shown.

## Verdicts on the moment
| Current | Stage | Evidence | Verdict | Shows in | Because |
| --- | --- | --- | --- | --- | --- |
| Real product running in the hero | rising | cohort 0 of 6; Design Soul snapshot (summary) | ride, hard | hero: the real decision | it is the product; OPA already half-does it |
| Dark dense dev page, near-black + neon | saturated | baseline; Hallmark Spent | refuse | ground is light slate paper and white; dark slate only for the decision half | the dark half means "OPA's answer", it is not a mood |
| Mono as brand voice | saturated | on two lists | refuse | labels, nav, heads in the humanist body face; mono only inside code and decisions | code is mono because it is code |
| Security cues: padlocks, shields, navy | fading in security | snapshot category note | refuse | no icon of a lock or shield anywhere; the three clip-art icons are dropped | calm specificity: show the policy and the decision |
| "AI agents" lead | peak in cohort (3 of 6) | captures | keep the subject's own scale: the agent example stays as one of four, second in the demonstration, not the headline | section 3 | it is on the site as one tab; making it the headline would be the season talking |
| Logo wall as proof | load-bearing | 3+ of 6 | keep | one quiet band | real, on the site |
| Honour reduced motion, fast first paint | expectation | | ride | no hero image; no motion except one | |
| One accented word in a headline | saturated | Hallmark 38iii | refuse | headlines one colour | |

## The three inferences this depends on
1. Visitors come to understand what OPA does and try it, not to be persuaded. Overturned by: analytics showing most home visits from people already using OPA who leave at once for Docs (then the page should become an index; sketch A's move).
2. The pets and agent examples are acceptable as the canonical demonstration. Overturned by: maintainers preferring the payments snippet or Kubernetes as the face of OPA.
3. The helmet's split is read as two halves, not as decoration. Overturned by: the mark's designer or the owners saying the split is only shading.

## Paper pre-check (self-review)
- Only-ness substituted with each cohort name: fails for all six (see table). Holds for OPA.
- The refusal and who misses it: the slogan headline and clip-art icons; missed by scanners looking for a category word. Mitigation: the category sentence stays as the hero's one line.
- The ordinary place chosen in advance: the footer, and the evaluation error line in the interactive example.
