# Summary: Open Policy Agent home page (round 6)

**Status: draft, critique packet ready.** Packet: `ultimate-6/critique/`. Waiting for an outside review; one revision to follow.

**Idea.** Policy is hard-coded in every service → the page lifts the scattered if-statements into one Rego file that everything asks.

**Signature object: the payments policy from OPA's own hero, three conditions.**
- Opening (first screen): three source files side by side (transfer.go, checks.py, limits.yaml), each with one orange-ticked policy line buried in it. "Your policy is scattered through your code."
- Decisive (peak, about 55% down): the same three lines in one `payments.rego` at display size, each ticked against Maria's input, `{"allow": true}` large; the 1,500 case explained (line 8 fails, the default answers). Pale orange ground under an orange rule: the one place the scale rule breaks.
- Answered (ending): the same three files, same places, same size; each policy line is now a blue question to OPA. "Your policy has one home." The Playground button sits where it sat on the first screen, and the OPA mark fills the space the first screen left as a question.

**One action.** Run your first Rego policy in the Playground (a real Playground link loaded with the payments policy and input). The old first screen had 12 exits; all are still reachable from the header, the menu or the proof line.

**Objections and proof.**
| Objection | Proof used | Rung |
|---|---|---|
| Fit | four real homepage examples (API, Envoy, Kubernetes, agent tool calling), each answer run on the public Rego Playground | 5 |
| Trust | the 16 customer marks as real files; CNCF Graduated with its mark; Apache 2.0 | 3 |
| Performance | sidecar / host daemon / library drawn as short distances; OPA's own "pre-loaded, in-memory data" sentence. No figures published on the home page, none invented | 6 |
| Audit | Maria's decision as a decision-log event, fields from the docs, labelled Example | 5 |
| Effort | Playground, Regal, Slack, contributing, maintainer talk, gathered under the ending | 5 |

**Kept / cut / merged / moved.** Kept: logo and wordmark, orange survey strip with close, every nav item, theme toggle (working), Search and Ask AI (both link to the docs, where they live), the 16 marks, CNCF line and mark, three illustrations (one per objection), four runnable examples with their Playground links, the three resource cards (now a row under the ending), footer legal text whole. Amplified: the hero's payments policy, which became the signature object. Compressed: the KubeCon banner to one link in the proof line; "Context-aware, Expressive, Fast, Portable" into the Fit section's text. Replaced: the YouTube embed became the "Maintainer Track Session" link.

**Pictures.** None generated. Real files from openpolicyagent.org: OPA logo (two sizes), 16 customer marks (extracted from the home page as served), CNCF marks, productivity / performance / audit illustrations, GitHub and Slack icons. Drawn in code: the three placement diagrams and all code panes.

**Derived figures.** None. "3 rules, 3 services, 3 languages" counts the page's own example.

**Critic.** Pending.

**Skills used.** Design Soul: look.js, material.md (Finding the material, Keep, True), idea.md (Finding it, Tests on paper), score.md §2–4, space.md §1–4 and 8, pictures.md (Three things, What to show), builders.md (conflict table). Wondel.ai: cro-methodology (Quick Diagnostic, ONE-action row), obviously-awesome (Step 1), storybrand-messaging (2. Has a Problem), made-to-stick (3. Concrete, 4. Credible), top-design (Design Process 1–2). Hallmark: custom direction (Spent list, "Before the first line of code"), lint run twice (38 FAIL down to 6). Impeccable not used (not an app surface). steve-jobs-design-review and ux-heuristics were used as checks only: phone, failure states, controls, trunk test.

**Overrides.** Hallmark FAIL 20 (no stamp; the scaffold was not used). FAIL 58 (words per screen and three hero blocks: the extra text is code shown as evidence, and the side note is part of the signature object). FAIL 67 ("REST API" is a product term). REFLEX 44c (the hero runs past the fold because the three files *are* the hero; their policy lines sit above the fold). 4px-scale REFLEX findings left as they are. The survey strip keeps the brand orange but uses dark text instead of white for contrast.

**Not checked.** Whether every organisation shown still uses OPA (marks carried from the home page as "In use at"). The Go `sdk.DecisionOptions` and Python `opa.post` (httpx client) lines are example code and were not compiled or run. The decision-log event is an example: field names come from the docs, and the values are samples. Dark mode was checked on the first screen only. The phone menu was checked; the desktop dropdowns are `<details>` elements and were checked by hand only. No screen reader was used.
