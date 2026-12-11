# Experiments

Written, not run. No traffic data; sizes are to be computed by the owner before starting (95% confidence, 80% power, one full business cycle, no peeking).

## Experiment Cards
### EXP-001 — Trust-first hero with the Price Tag (the build in after5/)
- Hypothesis: We believe more first-time visitors will start a deal search if the home page states what LINGsCARS is, shows one deal's full price in text and puts FCA/BVRLA/address proof under the fold line, because public reviews say the current site "looks fake" and "is difficult to navigate".
- Type: A/B (control = live home page).
- Primary metric & threshold (pre-committed): home → finder submit or deal-page click, relative lift ≥ 10%.
- Guardrail metric: phone + WhatsApp contacts per session; quote requests per deal-page view.
- Decision rule: persevere if primary ≥ +10% at 95% and guardrails within −5%; iterate if flat; pivot to EXP-002 if negative.
- Result & verdict: not run.

### EXP-002 — Paisley stage vs. no paisley
- Hypothesis: Keeping the paisley as a framed stage keeps the brand recognisable for repeat customers without the "sketchy" reaction.
- Primary metric: finder submit rate, split new vs. returning visitors. Guardrail: returning-visitor quote rate.
- Result & verdict: not run.

### EXP-003 — "Real person" transitional CTA wording
- Hypothesis: "WhatsApp a real person" beats "Chat to us on WhatsApp" because it names the internal problem (being sold to by a script).
- Primary metric: WhatsApp click-through. Guardrail: finder submit rate.
- Result & verdict: not run.

## Experiment Backlog
| Idea | ICE (impact/confidence/ease) | Status |
|---|---|---|
| EXP-001 trust-first hero + Price Tag + proof strip | 8/7/6 = 7.0 | built as first test |
| Proof strip alone added to current page | 6/7/9 = 7.3 | backlog (cheapest check of the trust finding) |
| EXP-003 "real person" CTA wording | 4/6/10 = 6.7 | backlog |
| EXP-002 paisley stage vs. plain | 5/5/8 = 6.0 | backlog |
| Replace carousel with one static featured deal | 6/6/8 = 6.7 | in EXP-001 |
| Drop "Special offer" label from all cards | 3/5/10 = 6.0 | in EXP-001 |
| Defer chat, reviews and reCAPTCHA scripts until interaction | 5/6/6 = 5.7 | backlog (perf) |
| Exit survey on deal pages (research, not a test) | — | next action |
| Button colour of "Get deals" | 2/2/10 = 4.7 | rejected (meek tweak) |
