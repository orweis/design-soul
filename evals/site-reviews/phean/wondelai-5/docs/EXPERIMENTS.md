# Experiments

> Written, not run. No traffic data exists; sample sizes must be computed by the owner from the real baseline before launch (80% power, 95% significance, at least one full business cycle, no peeking).

## Experiment Cards
### EXP-001 — Focused page vs live page (the build in `after5/`)
- Hypothesis: We believe more visitors will get an agent approved if the home page has one action, names the familiar category ("the task tracker your agents keep") and puts trust facts at the CTA, because the live page offers seven exits, an invented category and no proof near the button.
- Type: A/B (bold, whole page).
- Primary metric & threshold (pre-committed): home → agent approved within 24 h; ship if ≥ +20% relative at 95%.
- Guardrail metric: sign-up → workspace completion; docs click-through must not fall below 70% of control (developers who need docs first).
- Decision rule: persevere if primary wins; iterate on copy if CTR rises but activation does not; pivot to EXP-002 if flat.
- Result & verdict: —

### EXP-002 — Hero CTA: "Connect your first agent" (web) vs command-first hero
- Hypothesis: Developer visitors activate faster if the hero leads with the `claude mcp add` line and the button is secondary, because the approve-in-browser flow is one step shorter.
- Primary metric: agent approved within 24 h. Guardrail: non-Claude-Code sign-ups.
- Result & verdict: —

### EXP-003 — Interactive hero decision vs static hero image
- Hypothesis: Letting the visitor answer a sample decision in the hero raises scroll depth and CTA clicks because they perform the product's core act before reading about it.
- Primary metric: hero → Direct CTA click-through. Guardrail: LCP (must stay < 2.5 s p75).
- Result & verdict: —

## Experiment Backlog
| Idea | ICE (impact/confidence/ease) | Status |
|---|---|---|
| Focused one-action page (EXP-001) | 8/6/6 = 6.7 | card written, built |
| Category reframe in subhead A/B ("decision center" vs "task tracker your agents keep") | 7/6/9 = 7.3 | folded into EXP-001; split later |
| Proof line at CTA (MIT · browser approval · revoke) | 6/6/10 = 7.3 | built |
| Command-first hero for developers (EXP-002) | 7/5/8 = 6.7 | card written |
| Interactive hero decision (EXP-003) | 6/4/7 = 5.7 | card written, built |
| Publish hosted pricing / free statement | 7/7/8 = 7.3 | owner action |
| Exit question on /sign-up | 5/8/9 = 7.3 | owner action |
| Separate page for personal-assistant users | 6/4/5 = 5.0 | backlog |
| Cut handoff theatre and timetable sections | 4/5/10 = 6.3 | built |
| Body type to 17 px / 62ch | 3/7/10 = 6.7 | built |
| Static page, < 450 KB | 4/6/7 = 5.7 | built |
| Undo on sample decision, Copied feedback | 2/7/10 = 6.3 | built |
