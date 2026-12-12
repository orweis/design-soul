# Brief: Open Policy Agent (openpolicyagent.org home page)

Kind of page: mixture. A story (why decouple policy) carrying a tool (four runnable examples, the Playground).

## Material (ten facts)
1. OPA "decouples policy decision-making from policy enforcement": a service sends structured data (JSON) as input, OPA evaluates it against policy and data and returns a decision. (docs intro)
2. Decisions are not only yes/no: policies return arbitrary structured data (the Kubernetes example returns messages). (docs intro, Playground run)
3. "Today policy is often a hard-coded feature of the software service it actually governs." (docs/philosophy)
4. Every homepage example opens `default allow := false`. Rule body lines are joined by AND; separate `allow` rules are OR.
5. Integrates as a sidecar, host-level daemon, or library, co-located with the service; evaluates pre-loaded, in-memory data. (philosophy, home)
6. Every decision can be logged with decision_id, input, result, bundle revision and timestamp, and replayed. (docs/management-decision-logs, home)
7. Homepage examples: API (pets owner), Envoy, Kubernetes admission, Agent Tool Calling; also CI/CD, API gateways. (home)
8. CNCF Graduated project; Apache License 2.0. (home footer)
9. 16 organisations' marks on the home page: Allstate, Atlassian, bankdata, Bloomberg, BNY, Capital One, Cisco, Goldman Sachs, Intuit, Marsh McLennan, Pinterest, SugarCRM, T-Mobile, Tripadvisor, Vodafone, Zalando. (home)
10. OPA is "oh-pa", Rego is "ray-go"; Rego is "purpose-built for expressing policies over complex hierarchical data structures". (docs)
Native object: the policy — a Rego file whose rule lines decide.
Its states: scattered (if-statements inside services) → one file, every line checked against an input → one file, and every service holds only a one-line question to it.
The sentence only they say: "OPA helps you decouple any policy using any context from any software system." (philosophy)

## Keep (amplify or carry; first-screen controls ticked off when built)
- [x] OPA logo + wordmark (carry, header; amplify at ending)
- [x] Orange survey strip "The 2026 OPA Community Survey is open - We need your input" + close (carry)
- [x] Nav: Docs, Resources, Projects, Ecosystem, Play, GitHub, Slack (carry); theme toggle (carry, working); Search (carry, goes to docs); Ask AI (carry, goes to docs)
- [x] "Run your first Rego policy!" payments example (amplify: it becomes the signature object)
- [x] KubeCon NA 2026 notice (carry, compressed to one line)
- [x] 16 customer marks, real files (carry, second screen)
- [x] CNCF Graduated line + CNCF mark (carry)
- [x] Three illustrations: gear (productivity), lightning (performance), magnifier (audit) (carry, each at its objection)
- [x] Four runnable examples + "Open in OPA Playground" links (carry, results verified on the Playground)
- [x] Maintainer Track Session link; Playground / Slack / Contribute cards (carry, into the ending)
- [x] System sans + mono, Docusaurus blue #3578e5 links, orange #ff8c00 (carry)

## True (fact — source)
- All ten facts above — sources given.
- Example outputs, run on play.openpolicyagent.org /v1/evaluate, 12 Dec 2026: pets → allow false; Envoy → allow true; Kubernetes → deny "Costcenter must start `cccode-`; found `engineering`"; agent → deny "Tool Bash is not allowed", "WebFetch can only load from HTTPS URLs"; payments (amount 740) → allow true; (amount 1500) → allow false.
- REST API path `POST /v1/data/<path>` — docs.
- No performance figures, star counts or case-study numbers used.

## Art (the brand's own pictures, and where each appears)
Opening: logo + wordmark; the orange strip.   Peak: the payments policy itself, at display size (the brand's own hero example).   Ending: large logo mark beside the answered composition.  Middle: gear, lightning, magnifier at their objections.

## Three lines
The one action (old first screen: 12 exits — survey, Docs, Resources, Projects, Ecosystem, Play, GitHub, Slack, Search, Ask AI, KubeCon, CNCF): **Run your first policy in the Rego Playground.** Docs is the text-link second.
The alternative / villain: policy hard-coded as if-statements, config limits and YAML inside each service, in each team's language.
The problem — external: rules scattered across services. Internal (as copy): "When policy hides in code, nobody can say for sure who is allowed to do what." Philosophical: the people responsible for policy should be able to read it.

## Idea
Three candidates (truth → what the page does):
A. (material) Policy is hard-coded in every service → the page lifts the scattered if-statements into one Rego file that everything asks.
B. (behaviour) Rego rule lines are ANDed → the page is one `allow if {}`; each objection is a line that turns true as you read; allow flips at the end.
C. (layout) Every decision is logged and replayable → the page is a decision log, the visitor's decision the last entry.
Tests: C fails swap (any audit product) and is the ledger habit. B passes swap but the middle frame (logo wall as `input.trust == true`) is a costume. A passes phone ("three rules hidden in three services get pulled into one file that all three ask"), swap (Cedar is app-only; four non-app askers are OPA's), 9/10 questions.
Chosen: A, by the middle frame — the four askers (API, Envoy, Kubernetes, agent) each ask the same engine with their own JSON; works without strain.
Rules — shape: a policy line, marked by an orange tick at its left edge.   behaviour: lines leave the services and gather in one file; services ask, the file answers.   limit: no cards grid, no stat band, no dark band, no icons but the brand's three; mono only for code.   signal: orange = a policy line (and only that); blue = links and the action.   voice: engineer to engineer, Rego's own words. "Write the rule once. Let everything ask."

## Signature object
What it is: the payments policy from OPA's own hero — three conditions.
Opening state: three source files side by side (transfer.go, checks.py, limits.yaml), each with one orange-ticked policy line buried in it. Headline + Playground button above.
Decisive state (peak): the three lines pulled together into payments.rego at display size, full width, each line ticked against a real input, decision `allow: true`; the 1500 case shows line 3 failing → false.
Answered state (ending): the same three files, same places, same size; each policy line is now one question, `POST /v1/data/payments/allow`; the Playground button sits inside the composition where the headline's was.
Sameness check: considered "text left / dark code right ending true" — rejected: the first screen is three light files of *other* languages with the policy hidden inside them; no verdict on the first screen. "Page as file in monospace" — rejected: mono only inside code. "Closing CTA band" — replaced by the answered composition. "Row of three boxed cards" — the three files are a row of three; kept because the scatter across three services *is* the subject's problem; they share edges like editor panes, not cards.

## Plan
Six sentences:
Once, every service decided for itself who could do what.
Every day the rules sink deeper into if-statements, configs and YAML, and nobody can say for sure who is allowed to do what.
Until OPA: a service asks a question in JSON, and a policy answers.
Because of that, an API, Envoy, Kubernetes and an AI agent can all ask the same engine, which sits right beside them and remembers every answer.
Until finally the policy is one file anyone can read, every line accountable for the answer.
Ever since, each service holds only a question, and the policy has one home.
Objections and published counters:
| Objection | Counter (published) | Rung |
|---|---|---|
| Fit: works for my stack? | four real examples run (API, Envoy, K8s, agent) | 5 |
| Trust: who relies on it? | 16 marks from the home page; CNCF Graduated; Apache 2.0 | 3 |
| Performance: a hop on every request? | sidecar / daemon / library, in-memory data (their words) | 6 |
| Audit: can we prove it? | decision log fields from the docs; replay | 5 |
| Effort: another language? | Playground, Regal linter, Slack, docs | 5 |
Beat table:
| # | Section | Sentence | Objection | Object/motif state | Figure | Ground/density | H |
|---|---|---|---|---|---|---|---|
| 0 | survey strip + header | — | — | — | logo | orange / — | .1 |
| 1 | First screen | Once / Every day | — | scattered, 3 ticks in 3 files | the three files | white / open | 1 |
| 2 | Proof | Every day (who) | Trust | ticks become a mark row | 16 marks | white / calm | .4 |
| 3 | "Everything asks" | Until / Because | Fit | 4 askers; ticked lines lit in each | tabbed example | pale grey / dense | 1.2 |
| 4 | "Right beside it" | Because | Performance | the ask drawn as a short distance | lightning + 3 placements | white / open | .6 |
| 5 | PEAK: one file | Until finally | (all) | decisive, display-size, every line ticked | payments.rego huge | pale orange / full | 1.1 |
| 6 | "Every answer, kept" | Because | Audit | the decision becomes a log line | magnifier + log entry | white / open | .6 |
| 7 | Ending | Ever since | Effort | answered: 3 files hold questions | 3 files + button | white / open | 1 |
| 8 | Footer | — | — | — | CNCF | grey | .3 |
Turn: viewpoint, at 5 — from the services' side to the policy's side; peak kind: scale (one thing at full size after many small).
First and last frames, as a pair: "Your policy is scattered through your code." over three files each hiding an orange line ↔ "Your policy has one home." over the same three files, each line now a question to OPA, Playground button in place.
Reference blocks — carried: examples (in shape), marks (calm mass), cards (merged into ending links). Compressed: KubeCon notice, "Context-aware, Expressive, Fast, Portable" paragraph (one line in §3). Moved below the ending: Docs/Slack/Contribute/Regal/maintainer talk link row.

## Revision after the outside critique (critic: composed, 7)
New order: 1 first screen → 5 PEAK (now second, about 15% down; the critic's change 1 wins over the 50-75% rule) → 6 audit log → 3 "Everything else asks" (four compressed rows, decisive lines marked, real answers, Playground links; the pets tab screen is gone) → 4 beside the service → 2 proof (marks, CNCF, Apache, KubeCon) → 7 ending.
Peak: each of lines 6-8 carries its origin at code size in orange ("← transfer.go:41"); Maria's amount is editable and line 8 / the verdict flip in place.
Middle copy rewritten in the page's voice about Maria's example. Illustrations kept (brand art on the Keep list).

## Pre-build check (eight lines)
1. Idea: the rules hidden in each service are pulled into one policy file that every service asks.
2. Object: the payments policy — scattered in three files; one file, each line checked, answer `true`; three files holding only questions.
3. Action: "Run it in the Playground" — first screen under the headline; last screen in the same place under "Your policy has one home."
4. Internal line: "When policy hides in code, nobody can say for sure who is allowed to do what."
5. Middle: Trust → marks set as one row under the files; Fit → four askers each send their JSON to the same file (lines lit); Performance → the ask as a short distance beside the service; Audit → the peak's decision written as a log entry.
6. First/last: scattered ↔ one home, same three files, same size.
7. Art: logo + orange strip (opening); the hero policy itself at display size (peak); large logo mark (ending); illustrations at three objections.
8. Unlike a rival's page: a rival (Cedar, OpenFGA) would stage its own verdict panel; this page's figure is other languages' code with the policy hidden in it, and its askers are a proxy, a cluster and an agent, not just an app.

## Status
final
