# Summary: Descope home page, round 6 (ultimate-design)

**Status:** draft, critique packet ready (`ultimate-6/critique/`). Not yet revised.

**Idea.** Descope's own docs say "the flow *is* the orchestration" → the page is one Descope flow, from Start to a session token, and every section is a block on its wire.

**Signature object.** A Descope flow drawn in code in the console's block style (typed chip, output rows, ports, orthogonal wires).
- Opening (first screen): START → **Welcome Screen** block holding the headline; its output rows are Sign up / video / demo; from Sign up a dim, dashed chain runs off to the right (Magic Link, reCAPTCHA Assess, Is risky?).
- Decisive (peak, ~62% down): the whole `sign-up-or-in` flow full-bleed; "Is risky?" sends one sign-in down the Yes branch through a one-time code to End; the lit wire draws once when scrolled into view (static and lit with motion or JS off). Headline: the docs' "There is no separate orchestration layer. The flow is the orchestration."
- Answered (ending): mirrored composition; the lit chain arrives from the left down the No branch into the **End, session issued** block, which holds "Ready for liftoff?", Sign up and an example of the session claims.

**One action.** Sign up (free). Old first screen had 14 exits; Book a demo, video and Log In stay, ranked below.

**Objections and proof.** Trust: 18 real customer marks + "1000s of organizations". Effort/migration: Linktree (flows replaced custom rules, tens of millions of users, zero downtime) and Navan (magic links live in four days). No-code worry: Zachary Lin's quote alone, as a Flow Note at the turn. Fit: eleven methods as one Action block's outputs; users / business customers / partners / AI agents as four START nodes. Developer effort: the real React quickstart snippet with `flowId="sign-up-or-in"`, three paths, frameworks. Security and price: settings panels with SOC 2 Type 2, ISO 27001, FedRAMP High, HIPAA, PCI DSS, CSA STAR L2, seven regions; Free Forever $0 / 7,500 MAUs, Pro from $249, Growth $799 (pricing read 11 Dec 2026).

**Kept / cut / merged / moved.** Kept: logo (real SVG from the header), navy/cyan/blue palette, the flow-block art (amplified to the whole page), Inter and Source Code Pro, announcement bar, all nav and first-screen controls, 18 marks, nine quotations, "Ready for liftoff?", footer index incl. nine "Descope vs" pages. Merged: six use-case cards into the four START nodes' links; "Why customers choose Descope" into the custom-rules section and its proofs; Build/Manage/Secure tabs into the real console screenshot with its four-block key. Moved below the ending: eight quotations (as Flow Notes), integrations, G2. Cut: quote carousel, floating Slack widget (kept as footer "Chat with Sales"), icon tiles. Replaced: Roobert display face → Inter (Roobert is not on a public font host).

**Pictures.** No generated pictures. Real: Descope logo (inline SVG from the descope.com header, letters filled white as the site's dark header shows it), 18 customer marks from descope.com, `flows-editor.png` (the Sign Up or In flow screenshot from docs.descope.com/flows). Drawn in code: every flow block and wire (SVG/HTML; "Example" labels at the peak and token).

**Derived figures.** None. "7 regions" is the count of regions the security page lists.

**Critic.** Pending.

**Skills used.** Design Soul (look.js; material.md Finding/Keep/True; idea.md; score.md 1–4; space.md 1–4, 8; pictures.md; builders.md conflict table). Wondel.ai: cro-methodology (ONE-action row), obviously-awesome (Step 1), storybrand-messaging (2. Has a Problem), made-to-stick (3, 4), top-design (Design Process 1–2). Hallmark: custom route, floor, lint ×2. Impeccable not used (public page).

**Not checked.** Screen readers; full keyboard pass beyond focus styles; font loading on slow networks; destination URLs beyond the hrefs the old page itself used; whether the console still matches the docs screenshot; the 0.5 risk threshold is an example value, not a Descope default.
