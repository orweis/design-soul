# POSITIONING.md — Keycloak (unofficial)

## Positioning Canvas (obviously-awesome)
| Component | Answer |
|---|---|
| Competitive alternatives | (1) Build login into each app (framework auth libs, own user tables). (2) Rent a hosted identity SaaS. (3) Do nothing: each internal tool keeps its own accounts. |
| Unique attributes (true, from public material) | Apache 2.0 open source; self-hosted (container, OpenJDK, Kubernetes Operator); CNCF incubating; OIDC, OAuth 2.0, SAML 2.0; LDAP/AD federation and custom user storage; identity brokering; admin + account consoles; fine-grained authorization; themes/extensions. |
| Value themes | (a) Never write or maintain login code again. (b) Keep identity on your infrastructure and under your control. (c) Plug into what you already have (directories, IdPs, standards). |
| Best-fit customers | Platform/dev teams that must self-host identity: public sector, research, finance, health, regulated industry (every published case study fits). Negative fit: a single small app that wants zero ops. |
| Market category | Subcategory: self-hosted, open-source identity and access management. |
| Relevant trend | Data-sovereignty and on-prem/Kubernetes requirements (OpenTalk, BRZ, IFTM cases cite sovereignty/eGov). Supporting only. |
| Positioning statement | For teams that need identity on their own infrastructure, Keycloak is the open-source identity server that gives every app sign-in and single sign-on over open standards — without writing login code or renting someone else's user database. |
| Key proof points | CERN 300k users / 13k clients; BRZ 2M+ users, 130+ public services; Hitachi FAPI for Japanese banks; CNCF incubating; Apache 2.0. All from keycloak.org/case-studies or the site footer. |
| Messaging | "Stop writing login code." |
Score before: 4/10 (category only, target = everyone). After: 7/10 (all five components set; no customer interviews behind them).

## Brand Script (StoryBrand)
- Hero: a developer or platform team shipping several apps.
- Wants: every app to have secure sign-in without building it.
- Problem — external: each app needs login forms, password storage, resets, 2FA, sessions. Internal: login is the code you're most afraid of getting wrong. Philosophical: your users' identity should belong to you, not be rebuilt in every app or rented. Villain: the login form you copy-paste into app number seven.
- Guide: Keycloak. Empathy: "You didn't start this project to write password-reset emails." Authority: CERN, BRZ, Hitachi, CNCF.
- Plan (process): 1 Run one container. 2 Create a realm and a user. 3 Point your app at it with OIDC or SAML. Agreement: Apache 2.0, runs on your servers.
- Direct CTA: copy the command / open the Docker guide. Transitional CTA: read how CERN runs it.
- Failure: every new app adds another login to secure, patch and audit.
- Success: one place to manage users, one sign-in for every app, one sign-out.

## One-Liner
Keycloak gives every app you run sign-in and single sign-on — on your own servers, over open standards — so you never write login code again.

## Key Messages
| Surface | Message | SUCCESs (S/U/C/C/E/S, 1-10) | Concrete rewrite | Status |
|---|---|---|---|---|
| Hero H1 (before) | "Open Source Identity and Access Management" | 5/2/2/4/1/1 = 15 | → "Stop writing login code." | replaced |
| Hero H1 (after) | "Stop writing login code." | 9/7/7/6/6/2 = 37 (strong) | — | shipped |
| Sub (before) | "Add authentication … with minimum effort. No need to deal with storing users…" | 6/2/4/3/2/1 = 18 | → "Run one server. Every app you own signs in through it…" | replaced |
| Proof | "CERN: 300,000 people. 13,000 applications. One sign-in." | 8/6/9/9/5/4 = 41 | — | shipped |
| Plan | 3 steps from the real guide | 8/2/9/8/3/5 = 35 | — | shipped |
Commander's Intent: **Stop writing login code — run one server and every app signs in through it.**
