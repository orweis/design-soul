# Experiments

Experiments are written, not run. The build in after5/ is the B variant of EXP-001.

## Experiment Cards
### EXP-001 — Live-ledger hero with one CTA
- Hypothesis: We believe more visitors will start the Get Started guide if the hero shows the real model line and policy rows, live, with one primary CTA, because the current hero describes Casbin abstractly and splits attention between two equal buttons.
- Type: A-B (whole hero + page order)
- Primary metric & threshold (pre-committed): home → docs/get-started CTR, +20% relative, 95% confidence, at least 2 full weeks.
- Guardrail: home → editor CTR not down more than 30%; bounce rate not up.
- Decision rule: persevere if primary passes and guardrail holds; iterate copy if ledger interaction is high but CTR flat.
- Result & verdict: not run.

### EXP-002 — "Does not do" block
- Hypothesis: Fewer bounces from authentication-seekers to wrong docs if the home page says plainly Casbin does not do login/passwords.
- Primary: share of get-started visitors who stay > 30 s. Guardrail: CTR.

### EXP-003 — Language-aware install line
- Hypothesis: Visitors who see install for their language copy it more. Primary: copy-button clicks per visit. Guardrail: CTR.

## Experiment Backlog
| Idea | ICE (impact/confidence/ease) | Status |
|---|---|---|
| Live-ledger hero + one CTA (EXP-001) | 8/6/6 = 6.7 | card |
| Headline "Permissions are rows, not code." vs current | 7/6/10 = 7.7 | in EXP-001 |
| "What Casbin does not do" on home (EXP-002) | 5/6/9 = 6.7 | card |
| Language tabs on install line (EXP-003) | 5/5/8 = 6.0 | card |
| Casbin vs OPA mini-table on home | 5/5/8 = 6.0 | backlog |
| Cut decorative illustrations | 3/5/10 = 6.0 | backlog (ships with 001) |
| Exit question on get-started | 4/7/8 = 6.3 | backlog (research, not a test) |
| Button colour / news pill tweaks | 2/2/10 = 4.7 | rejected (meek tweak) |
