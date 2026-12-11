# Experiments

Written, not run. No traffic data; sample sizes must be computed by the owner from real baseline before launch.

## Experiment Cards
### EXP-001 - Verdict hero + one CTA (ship this as the first test; it is after5/index.html)
- Hypothesis: We believe home -> demo-booked rate rises if enterprise visitors see a concrete decision ("Login decides who. Cerbos decides what." + live ALLOW/DENY) and a single named CTA, because the current hero is abstract and splits attention across 9 CTAs (Phase 1, 2).
- Type: A/B (whole page, bold variant).
- Primary metric & threshold (pre-committed): demo bookings / home sessions; ship if +20% relative at 95% confidence after >= 2 full weeks and the pre-computed sample.
- Guardrail metric: Hub sign-ups / home sessions must not drop > 10%.
- Decision rule: persevere if win; if flat, iterate on proof placement (EXP-003); if demo falls and sign-ups rise, audience is developer-led - pivot the ONE action to sign-up.
- Result & verdict: not run.

### EXP-002 - Agreement plan on home
- Hypothesis: Showing "PDP free forever / Hub free to start / go back to open source any time" above the final CTA lifts demo bookings because price and lock-in objections are otherwise answered only on /pricing.
- Type: A/B (section on/off). Primary: demo bookings / home sessions. Guardrail: pricing-page visits (expect drop, acceptable).

### EXP-003 - Proof at friction: named quote directly under hero vs. lower
- Hypothesis: Moving the Utility Warehouse quote ("millions of times a day") next to the CTA lifts clicks because trust is the first enterprise objection.
- Type: A/B. Primary: hero CTA click-through. Guardrail: scroll depth.

## Experiment Backlog
| Idea | ICE (impact/confidence/ease) | Status |
|---|---|---|
| EXP-001 verdict hero + single CTA (P1 findings: abstract hero, 9 CTAs) | 8/6/6 = 6.7 | built as concept |
| EXP-002 agreement plan on home (missing link) | 6/6/9 = 7.0 | built in concept |
| EXP-003 quote at friction point | 5/5/9 = 6.3 | backlog |
| Rename nav "Book a call" -> "Book a demo" (P2 consistency) | 3/7/10 = 6.7 | in concept |
| Remove hero tabs, show content (P2) | 5/6/8 = 6.3 | in concept |
| Plain-verb "how it works" before component names (P2/P5) | 5/5/8 = 6.0 | in concept |
| Font swap Poppins -> Bricolage + Plex (P4) | 2/4/7 = 4.3 | in concept (meek on its own; only tested inside EXP-001) |
| Exit survey on demo page: "What almost stopped you?" (P1 research) | 7/8/9 = 8.0 | owner action |
| "Try it free" microcopy stating $0 + limit (P8) | 4/6/10 = 6.7 | in concept |
