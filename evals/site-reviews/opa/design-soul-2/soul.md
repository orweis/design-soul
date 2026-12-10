# Soul statement and position: Open Policy Agent (round 2)

Entry: current site, headless, inferred. 10 December 2026. Unofficial concept. Evidence is round 1's capture of the live site (9 and 10 December 2026) reread for this round: `field-r1.md`, `intake-r1.md`, `../before/`, `../design-soul/captures/subject/home.html`.

Round 1's statement was mostly right about the job and the belief and wrong about the feeling. Lines carried unchanged are marked (r1). Changed lines are marked (r2) with the reason.

| Line | Statement | Tier | Confidence |
| --- | --- | --- | --- |
| Who, when (r1) | A platform or security engineer who has found the same authorization check in a third service, or has been asked who could do what last quarter, arriving from a CNCF listing, a Kubernetes doc or a colleague's link. Many visitors already use OPA and come back for Docs and the Playground. | 2 + 5 | audience inferred-high; episode inferred-low |
| The job (r1) | Take the rule out of the code, write it once where the people responsible for it can read it, and have every service ask for the answer. | 2 | inferred-high (Philosophy page) |
| The belief (r1) | "OPA decouples policy decision-making from policy enforcement." Decisions are not limited to yes or no. | 2 | observed (docs intro) |
| The enemy (r1) | Policy hard-coded into the service it governs. | 2 | observed (Philosophy) |
| The tension (r2) | A tool trusted by Goldman Sachs, BNY and Capital One that still talks like a few maintainers asking for your input. Big-institution trust, small-community warmth. Round 1 named "general yet exact", which is true and is the product's tension; this one is the page's. | 2 | inferred-high (logo wall + "We need your input", "Talk to other users and maintainers") |
| The one detail (r1, re-ranked) | The helmet: two flat slate halves split down the middle. Second: every example ships with its input and prints the decision. Round 1 led with the second. | 2 | observed |
| Only-ness | The only policy engine whose home is a CNCF Graduated community project with its own emblem and a place to stand, not a vendor's product page. Substitution: Cerbos (company, demo button, mascot), OpenFGA (CNCF incubating, dot pattern), Casbin (Apache project, no emblem world), Permit.io (company, built partly on OPA), Keycloak (identity, CNCF incubating), Okta (vendor). Holds for OPA only on the combination graduated + community voice + helmet. Weakest substitution: Casbin, also open and community-run; the helmet and "Graduated" separate them. | 2/3 | inferred-high |
| The refusal (r2) | No decision panel in the first screen; no slogan written for the page; no demo, no sign-up. Missed by: a visitor who wants to see Rego before scrolling (mitigated: it starts at the fold edge and the Playground is the first action). | lead | decision |
| The feeling, in order (r2) | 5 s: "a sturdy, open project with a helmet for a mark, and it has a place". 30 s: the real Rego with its input, then sixteen companies and CNCF Graduated, then four places it runs. Carry away: the lit longhouse under the helmet, and "Play with Rego". | lead | hypothesis |
| Voice (r1) | Plain, never salesy. Exact, never cold. A maintainer's warmth, never cute. Welcome line (owner's): "Run your first Rego policy!" Error line (404, new): "Nothing at this address. The docs and the Playground are where they always were." | 2 | inferred-high |
| Equity (proxy) | The helmet and its split; Rego shown in full; the logo wall; CNCF Graduated; nav order (Docs first, Play external); survey and event banners; legal footer. | 2 | proxy, not measured |
| Absent proof | No metric (no latency, stars, downloads, adopter count beyond the 16 shown), no quote, no per-company use, the Maintainer Track video (YouTube blocked), the Playground (host refused in round 1). | 2 | observed |
| Life of the piece | Years; banners change per event; most visitors return often. | 5 | inferred-low |

## Position (r2)

- **The code broken.** The category's first screen is either a slogan beside a picture that is not the product (6 of 6 cohort sites) or, after round 1, the authorization decision in a panel (5 of 5 authorization runs). OPA's first screen is the project's own place: the helmet at full presence, standing over a lit longhouse drawn in the helmet's own two-tone construction, with the maintainers' own sentence and two doors (Play, Docs).
- **The claim.** The owner's: "OPA is a policy engine that streamlines policy management across your stack for improved development, security and audit capability." Kept verbatim.
- **The demonstration.** Moved to the second screen and restored whole: the payments policy with its input and comments, then all four tabs with every line.
- **The device.** The split. Light half left, dark half right, from the mark: mountains, stones, buttons' pressed state, the section seams. Amber is the second colour and means "people here": lit windows, the announcement bar, the community doors.
- **Codes kept.** Nav order, code shown as code, the logo wall, CNCF line, legal footer verbatim, dismissible announcement bar.

## Verdicts on the moment (r2 changes only)

| Current | Verdict | Shows in |
| --- | --- | --- |
| Authorization decision as the hero (round 1's own new code) | refuse in the hero; ride lower down | section 2 |
| Illustrated worlds removed across the category | refuse the removal: generate a world in the subject's style | hero, values, community |
| Dark product page with one neon | refuse; the dark here is a night sky lit warm, not near-black and neon | hero |
| Mono as voice | refuse; mono only in code | everywhere |

## The three inferences this depends on

1. The owners will accept an illustrated world extended from the helmet. Overturned by: the maintainers or the CNCF brand guidance saying the mark must stand alone. Fallback built: the mark alone on the night colour.
2. "Plain, trusted, community" is the character returning visitors recognise. Overturned by: the maintainers wanting OPA read as enterprise infrastructure first.
3. Moving the Rego snippet from the first screen to the second does not cost the returning developer. Overturned by: analytics showing most home visits act on the hero snippet. Mitigation: the first action is "Play with Rego" and the snippet's top edge shows at 1440 x 900.

## Paper pre-check (self-review)

- Only-ness substitution: holds for OPA only on the combination; Casbin is the nearest.
- Ordinary place named in advance: the footer (the helmet small on the night colour, amber line "Talk to other users and maintainers") and the 404.
