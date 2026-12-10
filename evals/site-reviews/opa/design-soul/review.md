# Review and delivery: Open Policy Agent (unofficial concept)

## The statement, as delivered (headless; for the owner to correct)
- **Who, when:** a platform or security engineer deciding whether to take policy out of their services' code (tier 2 vocabulary + tier 5 episode; inferred-low on the episode).
- **The job / belief:** decouple policy decision-making from enforcement; a decision need not be yes or no (tier 2, observed in the docs).
- **The one detail:** the site's own examples print real decisions: `{"allow": false}` and `["Tool Bash is not allowed", "WebFetch can only load from HTTPS URLs"]` (tier 2, observed).
- **Only-ness:** the only policy project whose home page can answer a real request with a readable decision in one language across API, proxy, cluster and agent (tier 2/3, inferred-high).

Three inferences this rests on, and what would overturn each: evaluators outnumber returning users on the home page (analytics); the pets example is acceptable as OPA's face (maintainers); the mark's split may carry meaning (the mark's designer).

## Route and agents
No Agent or Task tool was available. Every role was done by the lead in sequence and is **self-review**: field scout, three sketchers (each written to disk before the next; earlier ones were not reread before writing the next), blind judge, blind reader, task walker, and Hallmark's hero and finish reviews (`in-thread`, as Hallmark prescribes when no subagent exists). The blind read-back is not blind and is reported as such.

## Hallmark record
**Picks block (custom)**
- Idea: show a real request and the decision OPA returns, before saying anything about OPA.
- Look: ground pale slate paper and the mark's light slate (input) and dark slate (decision), sampled from the site's logo file; ink near-black slate; no other hue. Besley (heads), Public Sans (text and controls), IBM Plex Mono (code only).
- Chrome: nav, wordmark left, Docs / Resources / Projects / Ecosystem / Play / GitHub / Slack, a menu under 60rem; footer, mark, links, legal verbatim, CNCF mark.
- Hero: headline row over a three-part strip (input.json, policy.rego, decision).
- Signature: `{"allow": false}` at display size.
- Sections: hero · decision band (agent tool calls) · Envoy and Kubernetes rows · the docs' question list · values · adopters · three doors · footer.
- Material: real: four examples and two printed decisions, 16 adopter marks, CNCF status, all links · pictures: none; the product shown as its own code · absent: any number, quote, case study, photograph.
- Sweep: `sloplint --render --genre modern-minimal`: **Floor 0 FAIL · Reflex 0 open (1 waived: 79) · 3 DISMISSED (23 posture; 58 page total and one window at 94 words, counted with Rego/JSON tokens)** · hero-review: in-thread · fix · 3 findings · 3 resolved · finish-review: in-thread · fix · 4 findings · 4 resolved.

**Hero review (in-thread):** fix. (1) decision rendered at code size because `.panel pre` outranked `.decision`: resolved. (2) the mark's light half disappeared on the light-slate nav: resolved, nav moved to paper. (3) 58: 145 words in the first window: resolved by omitting the policy's three comment lines (caption says so) and dropping the "why" line. 79 waived.
**Finish review (in-thread):** fix. (1) agent policy strings invisible (white on paper): resolved. (2) Kubernetes `sprintf` line overflowed at 375 (gate 34 FAIL): resolved with wrapping code. (3) 58 FAIL in band and pair windows: resolved by moving the agent input and policy into a disclosure, splitting Envoy and Kubernetes into rows and adding section space. (4) contrast 3.84:1 on the Play door caption and banner close at 30px: resolved. Idea line describes the page: yes; largest gap: the device (light / dark slate) is loud in the hero and band and thins out below, where it survives only in the question list's field and the Play door. Must not be diluted: the decision panel.

## Blind read-back (self-review, not blind)
Masked renders: `work/masked/masked-desktop-fold.png`, `-desktop-full.png`, `-mobile-fold.png` (wordmark, mark, "OPA", "Open Policy Agent", "Rego" replaced; the logo wall and Rego syntax remain, so masking is partial). Name list given to myself: Cerbos, OpenFGA, Apache Casbin, Permit.io, Keycloak, Okta, Open Policy Agent.
1. "A policy engine your service calls with a JSON request; it returns a decision. For engineers wiring authorization into services, proxies and clusters. Next: try it in the Playground."
2. Open Policy Agent: the `package` / `default allow := false` / `allow if` syntax, `AdmissionReview`, Envoy External Authorization. (Correct, but the reader knew the answer; the syntax alone would tell any OPA user.)
3. Believes the decision should live outside the app; left out a slogan, feature cards, a demo button, a hero picture.
4. Eye: `{"allow": false}`, then the headline, then the Playground button. Right order.
5. Remembered: the big `{"allow": false}` in a dark slate box.
6. Habit: the "Context-aware, Expressive, Fast, Portable" section is the most generic screen. No doubted fact.
Second pass against intent.md: idea found in the first screen, in the ordinary place named in advance (panel captions carry input/decision colours), and in the footer only weakly (the footer is plain; the device is absent there, which the card allows under "goes quiet", so the footer half of the deep check is a miss). Refusals found: no slogan, no clip-art, mono only in code, no padlock, no number. What the old site did better: live Evaluate in four tabs, Search, Ask AI and dark mode, all absent from this static concept.

## Task walk (Playwright, scripted; not a person)
Task: "What does OPA do with my request, and how do I try it?"
- 1440 keyboard: skip link first, then banner link, Close, wordmark, nav, both disclosures, hero actions; focus ring 2px solid, instant, ink on light grounds and paper on dark (`work/walk-focus.png`). Pass.
- 390: headline, sentence, both actions and the decision in the first screen. Menu disclosure opens. Pass. Inline text links under 24px tall (inline exception in WCAG 2.5.8); footer links given 24px.
- 320: no horizontal scroll (scrollWidth 320). Pass.
- 200% text (root font-size): nav first overlapped the wordmark; fixed by letting the nav wrap; rechecked, no overflow (`work/walk-200.png`). The hero decision then breaks inside `"allow"`; readable, not pretty.
- Images blocked: the page reads; the OPA mark shows a broken-image glyph beside the wordmark (`work/walk-noimg.png`). Not fixed.
- Reduced motion: transitions collapse. No-JS: content visible; the banner's Close button stays hidden (harmless).
- Console: no errors, no failed requests from file://. 54 links, none empty. External links not followed (most hosts unreachable here).

## Changed copy (before → after)
1. "The 2026 OPA Community Survey is open - We need your input" → "The 2026 OPA Community Survey is open. We need your input"
2. Hero "OPA is a policy engine that streamlines policy management across your stack for improved development, security and audit capability." → H1 "OPA decides; your software enforces." + "Your software queries OPA with JSON and gets a decision back." (both from docs sentences)
3. Hero code "# Run your first Rego policy!" (payments) → the API (pets) example with its input and printed decision; comment lines omitted, noted in the caption.
4. "Applications can directly integrate with OPA using the SDKs or REST API. This is great when your application needs to make domain specific runtime decisions." → removed; SDKs and REST API links moved to the footer.
5. "OPA lets you enforce fine-grained policies over which tools an AI agent can call, what parameters are permitted, and how those tools can be used." → "OPA lets you enforce policies over which tools an AI agent can call and what parameters are permitted."
6. Envoy: "...External Authorization API. This example shows a simple policy using the input document supplied from that API to authorize requests." → first sentence only. "Browse more Envoy Examples on the playground." → "Envoy Examples".
7. Kubernetes: "OPA can be used to control which Kubernetes resources can be created in a given cluster. By configuring the Kubernetes API to send admission requests to OPA, you can create custom policies to enforce your organization's rules." → "OPA can control which Kubernetes resources can be created in a given cluster."
8. "OPA is a general-purpose policy engine that unifies policy enforcement across the stack. OPA provides a high-level declarative language ... and more." → first sentence kept, under "Almost any kind of rule." with the docs' five example questions ("The System Calls" → "The system calls").
9. "The examples below are interactive! Use the Evaluate button ..." → removed (nothing evaluates in the concept).
10. Developer Productivity → "OPA decouples policy from application logic. Security and platform teams centrally manage shared policies; developer teams extend them as needed."
11. Performance → "Rego, our domain-specific policy language, is built for speed. Operating on pre-loaded, in-memory data, OPA acts as a fast policy decision point."
12. Audit & Compliance → "OPA generates comprehensive audit trails for every policy decision, so decisions can be replayed for analysis or debugging."
13. "Interested to see more? Checkout the Maintainer Track Session from KubeCon." → "Interested to see more? Watch the Maintainer Track Session from KubeCon."
14. Cards → "Write your first Rego policy." with doors "Play with Rego / Rego Playground", "Join us on Slack / Talk to other users and maintainers", "Get started" → "Get involved / Contribute to OPA".
15. "OPA at KubeCon + CloudNativeCon North America 2026 - See the schedule" → moved to the ending; dash → full stop.
16. New headings from docs phrases: "Decisions are not only yes or no.", "The same Rego at the proxy and the cluster.", "Almost any kind of rule."
17. Footer: duplicate CNCF sentence removed (kept beside the logo band and as the CNCF mark).

## Absent, and the one thing that would most improve it
Absent: any measured number (speed, adoption, stars), any quote or case study, what the 16 organisations use OPA for, the KubeCon video, the Playground itself (unreachable here). Most useful real material: permission to embed the live evaluator in the hero, so the decision is computed in the page rather than quoted.

## Hypotheses awaiting the owner
- The visitor episode in "who, when".
- That evaluators, not returning users, are the home page's main audience.
- That the pets example may be OPA's face.
- That the mark's two halves may stand for input and decision.
