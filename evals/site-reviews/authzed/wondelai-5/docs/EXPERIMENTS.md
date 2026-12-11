# Experiments

> Written, not run. No traffic data was available; sample sizes must be computed by the owner from the real baseline before launch (95% confidence, 80% power, at least one full business cycle, no peeking).

## Experiment Cards
### EXP-001 — Message-led hero with revocable check (this concept = variant B)
- Hypothesis: We believe home -> demo-submit rises if visitors see "one permissions system for every app and agent" plus a revocation they can trigger, because the current hero states a category, not an outcome, and the main public objection is stale/unsafe permissions.
- Type: A-B (whole-page; bold change).
- Primary metric & threshold: demo-form submits per unique home visitor; ship if +15% relative at 95%.
- Guardrail: run-locally + docs clicks per visitor (no drop > 10%).
- Decision rule: win -> new control; flat -> keep the clearer page and test EXP-002; loss -> revert hero, keep run-options row.
- Result & verdict: not run.

### EXP-002 — Run-options row on home (OSS / Cloud / Dedicated / Self-hosted)
- Hypothesis: Showing the four ways to run SpiceDB on home lifts qualified demos because the missing link is "which offer is mine?"
- Type: A-B. Primary: demo submits; secondary: /pricing visits. Guardrail: OSS clicks.
- Result & verdict: not run.

### EXP-003 — One proof band vs four scattered case-study cards
- Hypothesis: Consolidated proof (OpenAI, Turo, Reddit quotes together) increases scroll-to-CTA and demo submits because proof sits at the trust objection instead of interrupting each section.
- Type: A-B. Primary: demo submits; secondary: scroll depth to final CTA. Guardrail: case-study clicks.
- Result & verdict: not run.

## Experiment Backlog
| Idea | ICE (I/C/E) | Status |
|---|---|---|
| EXP-001 message-led hero + revocable check | 8/6/6 = 6.7 | card |
| EXP-002 run-options row | 7/6/9 = 7.3 | card |
| EXP-003 single proof band | 6/5/8 = 6.3 | card |
| Single filled primary CTA, transitional as link (UX sev 3) | 5/6/10 = 7.0 | in EXP-001 |
| Cut podcast bar from home (UX sev 2) | 3/5/10 = 6.0 | in EXP-001 |
| Before/after if-statement villain block (refactoring copy) | 6/6/9 = 7.0 | in EXP-001 |
| Geist type system + scale (Phase 4) | 2/4/7 = 4.3 | ship, no test (meek) |
| "Revoked means revoked" as headline instead of H1 (Phase 7) | 7/4/10 = 7.0 | backlog, test after 001 |
| Demo panel undo + visible state (Phase 8) | 2/5/9 = 5.3 | ship |
