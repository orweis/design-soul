# Character ledger: Keycloak (round 2)

Lead: one agent, no subagents. Written at stage 3, after rereading round 1's `intake.md`, `field.md` and `soul.md` (reused as the evidence base) and looking at `before/before-desktop-fold.png`, `before/before-mobile-fold.png` and round 1's `after/after-desktop-fold.png` side by side.

## What makes the current page feel like somebody's

Read from the before captures (tier 2, observed unless marked).

1. **The facet field.** A low-poly field of roughly three hundred flat triangles, crimson at the top left, coral and peach through the middle, powder and slate blue at the right (`banner.svg`, served by keycloak.org). It fills the home hero and recurs as the hero of Guides and Blog. It is also, in grey, the ground of the product's own sign-in page: the captured `screen-login.png` shows the "Sign in to your account" card on a dark faceted field. So the facets are not only a marketing texture: they are the surface a Keycloak user stands on when they sign in. No peer in the cohort uses facets (OpenFGA has a dot grid, Casbin flat purple, Okta a violet glow, Permit a painted dog). *Texture and world.*
2. **The mark as a monument.** The hexagon with the cyan chevrons is shown a second time at hero scale, about 550 px tall, beside the headline: the project's mark treated as the picture. *A habit: the project shows itself, not a customer, not a person, not a product shot.*
3. **The temperature: a plain, earnest project page.** "Open Source" in a light weight over "Identity and Access Management" in a heavy one; Bootstrap-blue and white buttons; a dark news strip with grey date pills directly under the hero, led by an end-of-life notice. Nothing sold, no AI, no logos, no figures. Earnest, community-run, a little dated, candid. *Temperature: plain, sincere, slightly old-fashioned.*

The equity list in round 1 named the facet banner as an asset. It did not name 2 and 3. Round 1 then moved the facet field into a half-width panel behind a screenshot, dropped the hero mark, and removed "Open Source" from visible copy. Each was defensible; together they took most of the character out of the first screen and left a split that could belong to anyone.

## Verdicts

| Signature | Verdict | Replacement | Shows in |
| --- | --- | --- | --- |
| The facet field | **Amplify** | n/a | The whole first screen, edge to edge, at least twice the scale of today's facets so a triangle reads as a shape, not a texture. It is staged as a place, not a wallpaper (see the chosen direction). It returns, dark, as the ground of the sign-in section (the product's own ground), and at the close. It reaches one ordinary place: the 404. |
| The mark as a monument | **Carry** | n/a | The supplied hexagon icon at hero scale in the first screen, unaltered, at about the same strength as today's (today ~550 px; kept in that range at 1440, never redrawn). On the phone it shrinks rather than leaving. |
| The temperature (plain, earnest, "Open Source" first) | **Carry** | n/a | The headline is the site's own words, "Open Source" in a light weight over "Identity and Access Management" heavy, exactly as the owner set it. The dated news strip stays directly under the hero. No sales register is added: no AI, no logos, no figures, no demo booking. |

Retired: nothing. Round 1's Bootstrap-blue button and system-UI type are not signature (generic, shared with every Bootstrap site); they change without being counted as a retirement, and the product's own face (Red Hat Display and Text, as seen in the sign-in and admin screens; inferred-high) takes their place.

## The category's obvious demonstration

In this batch five authorization sites opened on one decision or a model file in a panel. For an identity product the equivalent convention is "the sign-in screen in a panel beside the headline", which is exactly what round 1 did here. It is true and it moves lower: the sign-in screen is the subject of the second screen, staged on its own dark facets, at a size that lets a visitor read the URL `localhost:8080/realms/master/...`.

## The spectacle (what the cohort does not have)

A first screen that is a faceted country: the site's own low-poly field opened out into a landscape with a horizon, filling the frame, with the project's mark standing in it at monument scale and the owner's two-weight headline in its sky. Nobody in the cohort shows a place. Nobody shows facets. Okta's illustration and Permit's dog are the nearest, and both are figurative scenes with characters; this one has no figures and is built from the subject's own geometry and palette.

## Making pictures

The facet banner is a texture, and it does not fit a full-height frame with a horizon. It was extended with `scripts/genimage.py` into a low-poly landscape in the same palette (crimson top left, peach centre, slate blue right, flat facets, no gradients inside a facet). It shows no product, person, customer, logo or fact. It is listed in the delivery as generated and needing the owner's approval, and a version with the subject's own `banner.svg` in the slot exists and is one class away (see `plan.md`, "Fallback").

## The human pass (filled at stage 7)

See `review.md`.
