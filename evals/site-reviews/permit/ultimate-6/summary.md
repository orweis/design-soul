# Summary: Permit.io home page (round 6)

Status: **final** (one revision after the outside critique in `ultimate-6/critique/review.md`). Draft captures in `ultimate-6/draft/`.

## Idea
Every permission decision is one question with blanks → the page asks one real question (Permit's own example: an agent acting for Dana approving invoice 8841), carries it through every checkpoint, and answers it.

## Signature object: Dana's check
- **Opening (first screen):** "Can invoice-assistant, acting for Dana, approve invoice 8841?" set as the headline with labelled slots, answered inline: ✓ allow, "dana is finance-approver on example-co; 4,200 is under her 10,000 limit. Decided in your VPC." Beside it, the brand's own Akita-at-the-gate video (phone: question first, Akita below on the same screen).
- **Decisive (peak, ~65% down):** the same question; "Then Dana's access is revoked."; the four enforcement points each flip struck "allow" → "deny"; then the page breaks its rules once: an enormous orange **Deny**, with their sentence "Revoke the human, and every agent acting for them stops." A button lets the visitor restore/revoke Dana; the static state is complete without it.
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
Developers first (four teams): cut in revision, folded into one sentence in section 3 so the page ends on "Yes."
Cut: repeated button pairs after each section; "Watch the decisions" (Monitor/Detect/Recommend); the "Trusted where access control is mission-critical" tag list (its facts are in trust).

## Pictures
All real files from permit.io: `gate.mp4`/`gate.jpg` (from the site's hero video city-loop.mp4, first 12 s, bottom strip with the video-tool mark cropped), `chaos.jpg`, `delegation.jpg`, `portal.jpg` (site section art, resized), `permit-logo.svg`, 14 customer SVGs. No generated pictures. Drawn in code: slot underlines, the check-mark tag, the latency bars.

## Derived figures
- Bar width 49.6% = 5.6 ms ÷ 11.3 ms.

## Lint (Hallmark, run twice, on the draft)
First run: 20 FAIL. Fixed: colour literals into tokens, vh→svh, skip link, overflowing code box, overlapping Deny line, button height, balance on heads. Confirming run: 9 FAIL left, all deliberate: white-on-orange contrast on Book a demo and NEW (brand's own button; open finding), brand eyebrows in tracked capitals (x3), hero has four text blocks (tagline + question + pending verdict are the signature object), "Learn more →" (brand's own bar), 164 words on the footer screen (reference index).

## Critic
Word: **composed** (overall 7; novelty 6, wow 7, cohesion 9, compelling 7; "much better" than the old page). Protect: the tagged question returning in every frame.
1. *Put revocation before the deny at the peak (allow → deny), close the gap above Deny.* Done: event line above the checkpoints, each row shows struck allow → deny, Deny pulled up under them; restore button flips all back.
2. *Answer the question on the first screen; make it outweigh the dog; question above photo on the phone.* Done: pending pill replaced with the allow + reason; text column widened and question enlarged; phone order question → action → Akita (the Akita still shows on the first phone screen, so the mascot is not retired).
3. *End on "Yes."; unbox the logo wall; reconsider the fire scene.* Done for the first two (teams row cut, logos set as one unboxed grid). Fire scene **kept** as Permit's own brand art (honesty.md: mascot/illustrated world kept), but reduced to a side image so the if/else code is the frame's figure.
Declined: removing the footer "Unofficial design concept" line (required by the brief). Also tightened the latency chart (values sit at the end of their bars) and widened the decision record, from the critic's space notes.

## Finish list (final page)
- True: every figure and name on the True list; the one non-published line (ReBAC reason) labelled Example; no generated pictures; no redrawn logo.
- Kept: all first-screen controls reachable (bar link, nav, GitHub, theme toggle, Get Started, Book a demo, Start building, Talk with our engineers; "Securing AI coding agents" hidden on phone but the bar's Learn more goes to the same page). Akita at opening, problem, peak, ending. Footer whole.
- Four measures: object in three states (allow for Dana → deny after revocation → Yes for you, beside the action); first/last frames same grid and size.
- Visitor: text search for maker's notes finds only the footer concept line.
- Phone 390: one-row header, menu opens with 9 links + theme; question and Start building on the first screen; no sideways scroll; tap targets ≥ 44px except the logo link (39px).
- Usable: focus-visible on all controls; reduced motion pauses the video; with scripting off the page is complete (Deny shown). Contrast: white on brand orange (Book a demo, NEW) is 3.03:1, kept as brand, open finding.
- Whole: no missing files; fonts from Google Fonts with system fallback.

## Not checked
- Footer Solutions/Teams sub-page URLs (they point to the home page).
- The resource object form `{type, key, tenant}` in `permit.check()` is from the SDK as I know it, not re-verified; the docs confirm user, action, resource.
- The ReBAC reason line ("member of example-co, which owns invoice 8841") is my example, labelled Example; not on their page.
- Live star count (shown as the old page showed it, 5.5k).
- Screen readers beyond landmarks and heading order.
