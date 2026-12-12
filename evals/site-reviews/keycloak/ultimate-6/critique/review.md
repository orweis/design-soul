# Keycloak home page: fresh eyes

Strip frames are numbered 1 to 10 as in `strip.png`. I looked at the whole page in eight crops, the phone screen, the squint, and the old page in `before/`.

## 1. The idea
The page itself is the Keycloak sign-in page. Your apps (`webshop`, `intranet`, `payroll-api`) are all "redirecting…" to it in the first frame, and in the last frame they are all "signed in". This is an idea and not just a style: the first screen is a realm login form with a real auth URL above it, and the page tells a story of being sent to it and coming back.

## 2. Reach
- **The idea is at work in:** 1 (the hero login card with apps converging on it), 2 (the three-box flow "Your app → Keycloak's sign-in page → Back, signed in", plus the inline `intranet: signed in  payroll-api: signed in`), 3 (the sign-in page taken apart into six numbered callouts), 6–7 (13,000 squares funnelling into one card) and 9 (the same apps, now "signed in", feeding the `docker run` card).
- **Could sit on any site unchanged:** the nine-feature text grid at the top of 4; the bottom half of 4 (the old site's spotlight diagrams and a browser screenshot); 5 (the two console screenshots with a bold left headline and right paragraph); 8 (the logo grid with "Read the case study", then "Free to run / Built in the open").

## 3. Figure
- **Squint:** the white card is the one figure, and it is strong. The three dark pills on the left are a clear second.
- 2: the three-box flow diagram dominates, although the two stacked headlines above it compete for weight.
- 3: one figure, the exploded sign-in card. This is the best-composed frame.
- 4: none. A text grid, a small screenshot floating mid-height and two grey diagrams all have equal weight.
- 5: two screenshots of unequal size and unequal top edge, with no dominant thing.
- 6–7: one figure, the teal field of squares with its funnel.
- 8: several equal logos.
- 9: one figure, the card.

## 4. Emptiness
- **First screen:** the empty space is the right third of the polygon background. It is one shape, but it holds nothing. The card is pushed right of centre to make room for the pills, so the right side reads as leftover rather than chosen.
- **Quiet frames:** 2 is allowed to be quiet, with generous air around "You set out to build an app, not a password table." That works.
- **Gaps that read as a failed section:** the bottom of 4. There is a grey band, then roughly 100 px of white, then 5's paragraph starting *above* its headline. There is also a dead band under the footer in the strip.

## 5. Grouping
- **Boxes doing what distance could do:**
  - In 2, the third box ("Back, signed in") gets a teal outline while the first gets grey and the middle gets a shadow and blue rule. That is three box treatments for one row.
  - In 4, the two old diagrams sit in hairline frames for no reason.
- **Rows of equals that are not equal:**
  - In 8, BRZ (2M+ users, 130+ services) sits level with a video-conferencing service.
  - The eighth cell ("Running Keycloak in production? Add your story") has no logo, so the row ends ragged.
  - In 4, the nine features are set as equals even though "Realms" is the concept the whole page leans on (`/realms/myrealm/`).
- **Worst frame for left edges:** 4, with about five: the grid columns at 90, 360 and 630; the screenshot at 90 but vertically adrift; the diagrams at 437.

## 6. Tempo
- **The strip moves.** The turn is 2→3: "Every part of that page is code you don't write." takes the hero card apart.
- **The peak** is 6–7: the 13k grid collapsing into the CERN quote.
- **Interchangeable run:** 4 and 5 could swap with each other, or with any SaaS page.

## 7. The ending
Frames 1 and 9 side by side make a true answer at the same weight:
- the same polygon field, card and three pills;
- the dashed grey lines are now solid teal;
- "redirecting…" has become "signed in";
- the URL has moved from `/protocol/openid-connect/auth?client_id=webshop` to `/realms/myrealm/account`;
- the headline is now "Run your own in one command."

This is the best thing on the page.

## 8. Pictures
- **The product is shown:** the sign-in page three times (1, 3, 4) and both consoles (5). These are real screens, not illustrations.
- **Not one hand:** the diagrams in 4 are lifted from the old site in a different hand. They are grey 3D-ish servers and a spotlight cone, and they include a "Sign in with Google" button with the **Google+ logo**, a product dead since 2019. That is a sticker, and a stale one.
- **The CERN grid** is the one made picture that says something particular. But at this size the 13,000 squares fuse into a woven teal mesh with the orange background showing through. It reads as texture, not as "applications".
- **The CERN quote card** puts the Keycloak hexagon next to the word "CERN", so it reads as if the quote is from Keycloak.
- **No text sits on a busy picture.** The card always isolates it.

## 9. The mark of a person
These could only come from someone who runs Keycloak:
- the auth URL `localhost:8080/realms/myrealm/protocol/openid-connect/auth?client_id=webshop`;
- `payroll-api` as the third client;
- `KC_BOOTSTRAP_ADMIN_USERNAME` and `start-dev` in the closing command;
- the closing URL moving to `/realms/myrealm/account`;
- "The sign-in page as it ships, before you theme it."

## 10. Faults
- **Hero form looks real.** It shows a filled username and a masked password, and its submit button is "Get started". A visitor will either try to log in or wonder whose login this is. The tiny "Example" caption under the password field does not fix it. Two identical "Get started" buttons also share the first screen.
- **Frame 5 misalignment:** the right paragraph starts above the headline's cap height. The account-console screenshot sits about 60 px lower than, and at half the width of, the admin one.
- **Frame 3 heading wrap:** "Social login and identity brokering" breaks onto two lines when the other five callout heads are one line.
- **Phone:**
  - The header is one row (logo, Get started, Menu), main links are reachable behind Menu, and the first screen says what Keycloak is. Good.
  - But the pills lose their lines and their "redirecting…" state, so the motif's first state is gone on phone, and the closing has nothing to answer.
- **Footer line:** "Unofficial design concept. Not affiliated with Keycloak." reads as a note from the maker, not something for a Keycloak visitor.

## 11. Seen before
- **Template parts:**
  - The bold, tight Red Hat Display headline on the left with a grey paragraph on the right (2, 5) is this year's developer-tool template.
  - So is the logo grid with "Read the case study" (8).
  - So is the nine-item feature grid (4).
- **Specific to Keycloak:** the big move of making the hero *be* a login page with clients converging on it. I have seen product UI as the hero (Stripe, Linear), but not the product's own sign-in page as the page's frame.

## 12. Against the old page
- **What was lost:**
  - the big hexagon mark as the hero figure;
  - the OpenID Certified / SAML / OAuth 2 badges (a real credential that is now only text in callout 1);
  - the full-width icon grid's quick scan.
- **Would a regular visitor know where they are?** Yes. The polygon background, the logo, the news bar under the hero, the nav and the GitHub stars are all kept.
- **Care and memory:** the new page clearly looks more like one person cared, and it is the one I would remember tomorrow (the login-as-hero and the 13k funnel). The old page is a stack of left-text/right-image rows.

## Brief questions

1. **Novelty.** The overall shape (hero, problem headline, features, consoles, social proof, closing CTA) is familiar, and frames 4, 5 and 8 are this year's template. Frames 1, 2's flow diagram, 3, 6–7 and 9 could only belong to an identity server: the login card as the stage, the realm URL, the apps redirecting, the exploded form and 13,000 clients funnelling into one page.
2. **Wow.** I would show a colleague frame 3: the sign-in page dismantled into six annotated parts under "Every part of that page is code you don't write." It is clear, particular and beautifully calm. The first screen is a close second, and it does count. It is a genuinely new hero, held back only by the doubt over whether the form is live.
3. **Cohesion.** Yes. Two objects return in changed states:
   - **The sign-in card:**
     - 1: live-looking card with a URL tab;
     - 2: the middle box of the flow, with the same blue top rule;
     - 3: dissected with numbered callouts;
     - 4: the unthemed browser screenshot;
     - 7: the CERN quote card, with the same blue rule;
     - 9: the card now showing a command.
   - **The three app pills:** dashed "redirecting…" in 1; inline `intranet: signed in  payroll-api: signed in` in 2; solid teal "signed in" in 9.
   - **What could go without loss:** the lower half of 4 (old diagrams and the duplicate screenshot), and most of 5. The "Free to run / Built in the open" pair in 8 repeats the footer's CNCF line.
4. **Compelling.** The page wants me to run Keycloak (Get started / `docker run`). I feel a reason at "You set out to build an app, not a password table." (2). The feeling turns into conviction at 3, where each part of the form maps to a feature I would otherwise build. The CERN funnel adds scale but reads more as decoration than proof, because the squares do not read as apps. The closing `docker run … start-dev` with "Signed in everywhere." is a concrete, low-cost action. This page is persuasive, not merely cool.

## Three changes, in order of effect

1. **Redraw the lower half of frame 4 in the hero's language, and cut the old diagrams.**
   - Show identity brokering and user federation as pills feeding the sign-in card, drawn in the same dashed-then-solid lines: `GitHub`, `Google`, `Company SAML IdP` on one side and `Active Directory`, `LDAP` on the other.
   - These are the same names already used in callouts 2 and 5 of frame 3, so nothing is invented.
   - Delete the Google+ spotlight diagram, the server icons and the duplicate "as it ships" browser shot. Fold the nine-feature list into a tight two-row band beneath the drawing.
2. **Make the hero's form read unmistakably as a picture of a login page, and use the empty right third.**
   - Set the fields as inert (no filled username or masked password; show the placeholders `Username or email` / `Password` greyed). Give the card's own button a label that cannot be mistaken for a submit, or drop it and keep "Download 26.8.2 · Read the docs" under the card. Only the nav's "Get started" should remain a button.
   - Move the card to true centre and place the URL bar's destination on the right as a faint "→ back to webshop" stub. The right third then frames the return trip instead of holding nothing.
   - On phone, keep the "redirecting…" labels under the pills so the first state survives.
3. **Make the CERN grid read as 13,000 separate applications, and give the quote its own mark.**
   - Enlarge the cells so they visibly separate, and let the grid run longer if it must. Light three cells in the pill style labelled `webshop`, `intranet`, `payroll-api` so the viewer sees the squares are apps.
   - Draw the funnel's edges as the same lines that converge in frames 1 and 9.
   - Replace the Keycloak hexagon at the top of the quote card with the CERN logo already used lower in the card.

## One thing to protect
The pairing of frame 1 and frame 9: the same card and the same three pills, from dashed grey "redirecting…" to solid teal "signed in", with the URL going from `/auth?client_id=webshop` to `/account`. That loop is the page's idea made visible. No revision should break the match between them.

## One word
**composed**, with a stacked middle (frames 4, 5, 8).

## Scores

| | Score |
|---|---|
| Idea | 8 |
| Reach | 6 |
| Space | 6 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 9 |
| Pictures | 6 |
| Finish | 7 |
| **Overall** | **7** |
| Novelty | 7 |
| Wow | 7 |
| Cohesion | 8 |
| Compelling | 7 |

**Against the old page:** much better.
