# Keycloak home page redesign: review

Strip frames: 1 hero, 2 news band and "You set out to build an app", 3 the redirect flow, sign in/out once and "Every part of that page", 4 the annotated sign-in page, 5 federation diagram, feature grid and "Your admins", 6 console screenshots and the start of "13k clients", 7–8 the CERN grid and quote, 9 case studies, 10 the closing sign-in card, 11 footer.

## 1. The idea
With the first frame covered: every app you build sends its users to the same Keycloak sign-in page, so the page shows that sign-in page, with your apps' names wired into it. This is an idea and not just a style. The sign-in card is the figure of the page.

## 2. Reach
The idea is at work in frames 1, 3 (the three-step redirect, `intranet: signed in  payroll-api: signed in`), 4 (the sign-in page taken apart into six numbered parts), 5 (directories on one side, identity providers on the other, the card in the middle), 7–8 (13,000 CERN apps funnelling into one quote card) and 10 (the same card, now "signed in").
Frames that could go on any site unchanged: the six-item feature grid in 5, the admin and account console screenshots in 6, the logo grid in 9, and the news band in 2.

## 3. Figure
Squint: the white card in the middle, with a dark URL bar on top, is the one figure. The pills on the left read as three small dark marks and nothing more.
Later frames:
- 2: two headlines of near-equal weight, one under the other. No one dominant thing.
- 3: the three-box flow is dominant, but the boxes are equal and weak, and "Every part of that page" starts below them.
- 4: one dominant thing, the annotated card.
- 5: the card with its branches dominates the top. The feature grid below is several equal things.
- 6: three screenshots, with the admin console largest. This is several things.
- 7–8: one dominant thing, the grid. It is almost too dominant.
- 9: BRZ and HITACHI lead. That is a clear hierarchy.
- 10: one dominant thing, the card.

## 4. Emptiness
In the hero, the space is the polygon field on either side of the card. Left and right are roughly mirrored, so the space works as one symmetrical shape. The right side holds only a faint "webshop / back, waiting" node, which looks nearly empty.
Frames 4 and 10 are allowed to be quiet, and they earn it.
Three gaps frame nothing:
- 2: the white band (about 160px) between the news strip and "You set out…".
- 6: the hole under the admin-console screenshot on the left, about 300px, while the right column stacks two shots. It reads as a missing third picture.
- 9: the gap between the Apache-licence line and the final band.

## 5. Grouping
- 3: three bordered boxes do work that the hero's own pills and lines already do. Their tops sit at three different heights (the middle box is taller and starts higher).
- 5: a heavy black rule fences off the six-item grid. Distance would have done that.
- 5: in the grid, "Realms" is set in blue and the other five in black. If realms is the exception, it needs more than a colour. If it is not, the colour is noise.
- 9: the 2-up row (BRZ, HITACHI) and the 5-up row share no columns. HITACHI starts at about 740px, and no column below starts there. Counting the licence line, this frame has six left edges in two systems that never meet.
- 4: the left captions are right-aligned and ragged against their connector lines. The OpenID/SAML/OAuth badges then sit in a cluster under caption 1 on yet another edge.

## 6. Tempo
The strip moves.
- The turn: frame 4, where the hero's card is taken apart into parts.
- The peak: frames 7–8, where 13,000 squares funnel into one card.
- The release: frame 10.
- Interchangeable: frames 5 (lower half) and 6. The feature grid and the console screenshots could swap or merge without loss. This is the stacked stretch of the page.
- The grid in 7–8 runs for well over a screen of the same teal texture with a single label, so the peak holds one beat too long.

## 7. The ending
Frame 10 answers frame 1 directly and at the same weight. It is the same card, the same pills and the same polygon field. The dashed "redirecting…" lines have become solid teal "signed in" lines, the URL is now `/account`, and the form has become `docker run … start-dev`. This is the best move on the page. It is a real ending, not a note above the footer.

## 8. Pictures
The thing itself is shown:
- the actual sign-in page (4, 6);
- the admin console and account console (6);
- the command that runs it (10).

The made pictures (pills, connector curves, card, unit grid) look like one hand's work. Each shows something particular: real client names, real endpoints, CERN's real count.
- The polygon background is the old site's and the brand's. Text sits on it only inside white cards, except for the three button pills under the hero card and the URL bar.
- The 13k grid becomes a moiré texture at this density. That is a rendering fault, not a style.
- There are no generated-image faults.
- The OpenID, SAML and OAuth badges and the case-study logos are stickers, though honest ones.

## 9. The mark of a person
The URL bar in frame 1: `localhost:8080/realms/myrealm/protocol/openid-connect/auth?client_id=webshop`. That is the real shape of a Keycloak auth endpoint, and frame 10's `/realms/myrealm/account` and `KC_BOOTSTRAP_ADMIN_USERNAME … start-dev` answer it. Only someone who has run Keycloak writes those. "payroll-api" as a client name is another such detail.

## 10. Faults
- **Hero form:** the hero card is an empty, live-looking form with a grey, disabled-looking "Sign In" button. A visitor will click into it, and the grey button reads as broken. Frame 4 shows the filled version (myuser, dots, blue button), and the hero should match it.
- **Hero right node:** "webshop / back, waiting" on the right is pale and outlined. It reads as an unfinished element, not as the return leg of the trip.
- **Grid moiré:** the 13k grid shimmers into moiré at desktop size.
- **Stray subheading:** "Users authenticate with Keycloak rather than individual applications" (frame 2) is the old page's sentence set as a second headline directly under a better one.
- **Footer disclaimer:** the footer's "Unofficial design concept. Not affiliated with Keycloak." is the maker's note, not something for the visitor. Fine for a concept, but it must not ship.
- **Phone:**
  - The header is one row (logo, Get started, Menu), and all links are reachable through Menu. The first screen says what the page is about.
  - The left-hand pills collapse into a wrapping row of chips with no lines. The diagram's meaning (three apps converge here) is lost, and the chips read as tags.
  - The empty form fields take half the phone's first screen.

## 11. Seen before
- **Typeface:** Red Hat Display and Text, which suits the project's lineage but is the PatternFly house look.
- **Hero:** a centred product card flanked by connected nodes is the developer-tools hero of the last two years (Clerk, Stripe, Auth0-style flow heroes).
- **Annotated UI:** a numbered, annotated UI is a common move too.
- **Unit chart:** the "each square is one" chart is an editorial staple.

What lifts it above the template is that the card is the product's own actual page, not an illustration, and that the ending pays off the opening.

## 12. Against the old page
**What was lost:**
- The big hexagon mark, the old page's only memorable picture. It is now just a 24px glyph.
- The one-line category name "Open Source Identity and Access Management" at headline size. It survives as a small grey kicker.

**What a regular visitor still finds:** they would know where they are, because they get:
- the same polygon field;
- the same nav;
- the news band, kept and calmer;
- the same console screenshots;
- every feature from the old icon grid;
- the standards badges.

**Which one shows care:** the old page is an alternating text-left/picture-right stack with an icon grid, set in a generic sans. The new one looks like one person cared about it, and it is the one I would remember tomorrow (the card, and the 13k grid).

## Three changes, in order of effect
1. **Rebuild frames 2–3 as one beat in the hero's motif.**
   - Delete the second headline ("Users authenticate with Keycloak…") and close the white gap under the news band.
   - Draw the three-step redirect directly under "You set out to build an app, not a password table." Use the hero's own pills, dashed-to-solid lines and a miniature of the card instead of three bordered boxes.
   - Move "Sign in once / Sign out once" onto that drawing as labels on the lines.
2. **Merge frames 5 (lower half) and 6 into one console section with no hole.**
   - Set the admin console full width, with the shipped sign-in page and account console as a pair beneath it.
   - Drop the black rule over the six-item grid. Place realms, authorization services, adapters, clustering, extensibility and management as captions keyed to the admin-console screenshot, in the numbered style of frame 4.
3. **Fit the CERN peak in one screen.**
   - Cut the grid's height so that "13k clients. One sign-in page.", the grid and the funnel into the quote card are all in view together.
   - Render the squares at a size that does not moiré, for example larger cells running full-bleed behind the headline. Keep the count at CERN's real 13,000.
   - The same pass should prefill the hero card the way frame 4 does: myuser, dots and a blue button, so it reads as a picture and not a broken form.

## One thing to protect
The bookends. Frame 1's apps are "redirecting…" into the card, and frame 10's are "signed in" around the same card, which now holds the `docker run` command. Every revision must keep the card, the named clients and that change of state from dashed to solid.

## One word
**Composed.** The idea, the space and the sequence are present, with a stacked stretch in frames 5–6.

## Scores
| Measure | Score |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 7 |
| Use of empty space | 6 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 9 |
| Pictures | 7 |
| Finish | 6 |
| **Overall** | **7** |

## Comparison
This page is much better than the old one. The old page is a competent product-feature stack with one strong logo. The new one has an idea, carries it through most of the page and ends by answering its opening.
