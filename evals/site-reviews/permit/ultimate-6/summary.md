# Summary: Permit.io home page (round 6)

Status: **draft, critique packet ready** (`ultimate-6/critique/`). Waiting for the outside review; one revision follows it.

## Idea
Every permission decision is one question with blanks → the page asks one real question (Permit's own example: an agent acting for Dana approving invoice 8841), carries it through every checkpoint, and answers it.

## Signature object: Dana's check
- **Opening (first screen):** "Can invoice-assistant, acting for Dana, approve invoice 8841?" set as the headline with labelled slots, verdict pending ("Asking the policy decision point in your VPC…"), beside the brand's own Akita-at-the-gate video.
- **Decisive (peak, ~65% down):** the same question at the four enforcement points; Dana's access is revoked and the page breaks its rules once: an enormous orange **Deny**, with their sentence "Revoke the human, and every agent acting for them stops." A button lets the visitor restore/revoke Dana; the static state is complete without it.
- **Answered (ending):** same composition and size: "Can you start building on the Community plan?" → **Yes.** with Start building inside the verdict; Akita at the open portal.

## One action
Start building (free Community plan). Old first screen: about 14 exits. Book a demo stays orange in the header; Talk with our engineers is a text link.

## Objections and proof
| Objection | Proof used | Rung |
|---|---|---|
| Why not keep doing it in code | their "roles table and a pile of if statements" line; the if-pile drawn beside one `permit.check()` call | 5/6 |
| Fit with existing IdP | "Authentication says who. Permit decides what."; five published steps; published example decision | 5 |
| Complex models | one question answered three ways (RBAC, ABAC, ReBAC), labelled Example | 5 |
| Latency | Nexus PDP P99 5.6 ms / 11.3 ms, 658 checks/s on one 2 CPU pod (Oct 2026), drawn to scale | 1 |
| Agents need a second system | four enforcement points, same policy; revocation | 5/6 |
| Trust | SOC 2 Type II, HIPAA BAA, GDPR, CCPA, CNCF Silver, OPA/Cedar/OPAL; 14 customers' real marks | 3 |
| Price | Community: free forever, 1,000 MAU, 20 tenants, every feature | 1 |

## Kept, cut, merged, moved
Kept: logo mark (real SVG), Manrope + IBM Plex Mono, navy/purple/orange palette and gradient, announcement bar, full nav, GitHub 5.5k pill, working theme toggle, Get Started, Book a demo, Start building, Talk with our engineers, the agents link, tagline, customers' marks (moved from under the hero into the trust section), badges, four Akita paintings + hero video, full footer.
Merged: "Keep your IdP", "Control, data and enforcement", "Authorization as infrastructure" → section 3; Software Factory cards → one paragraph under the peak; "same policies follow agents" → peak.
Compressed below the ending: Developers first (four teams).
Cut: repeated button pairs after each section; "Watch the decisions" (Monitor/Detect/Recommend); the "Trusted where access control is mission-critical" tag list (its facts are in trust).

## Pictures
All real files from permit.io: `gate.mp4`/`gate.jpg` (from the site's hero video city-loop.mp4, first 12 s, bottom strip with the video-tool mark cropped), `chaos.jpg`, `delegation.jpg`, `portal.jpg` (site section art, resized), `permit-logo.svg`, 14 customer SVGs. No generated pictures. Drawn in code: slot underlines, the check-mark tag, the latency bars.

## Derived figures
- Bar width 49.6% = 5.6 ms ÷ 11.3 ms.

## Lint (Hallmark, run twice)
First run: 20 FAIL. Fixed: colour literals into tokens, vh→svh, skip link, overflowing code box, overlapping Deny line, button height, balance on heads. Confirming run: 9 FAIL left, all deliberate: white-on-orange contrast on Book a demo and NEW (brand's own button; open finding), brand eyebrows in tracked capitals (x3), hero has four text blocks (tagline + question + pending verdict are the signature object), "Learn more →" (brand's own bar), 164 words on the footer screen (reference index).

## Critic
Pending.

## Not checked
- Footer Solutions/Teams sub-page URLs (they point to the home page).
- The resource object form `{type, key, tenant}` in `permit.check()` is from the SDK as I know it, not re-verified; the docs confirm user, action, resource.
- The ReBAC reason line ("member of example-co, which owns invoice 8841") is my example, labelled Example; not on their page.
- Live star count (shown as the old page showed it, 5.5k).
- Screen readers beyond landmarks and heading order.
