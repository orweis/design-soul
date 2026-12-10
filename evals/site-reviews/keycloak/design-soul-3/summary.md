# Keycloak, round 3: summary

**Status: draft. Fresh eyes: not run, packet ready** (`design-soul-3/critique/`: fold, full, mobile, squint, strip for the new page; the same five for the live page in `before/`; a one-line brief in `brief.txt`).

## The idea

Applications send people to one Keycloak address to sign in → the page follows that redirect, from your application to the sign-in page and back, and labels every part with the real address where it happens.

Rules:
- **Shape:** the path line: a hairline starting at a mono address and running right. Every section opens on one; no boxes.
- **Behaviour:** everything is addressed: headings, rows, screenshots and the ending all carry the Keycloak URL or console path where they live.
- **Limit:** Red Hat Text and Red Hat Mono (mono only for addresses, commands and states); no icon cards, shadows or rounded cards; no gradients except Keycloak's own polygon field; Keycloak's real screenshots only.
- **Signal:** Keycloak blue (the sign-in button's blue) means "this goes through Keycloak": a live path, a signed-in session, the primary action. Signed out is grey and struck through.
- **Voice:** Keycloak's own plain sentences, stated as facts and addresses. "Your application sends the user here. Keycloak does the rest."

## Story and beats

1. Once every application kept its own login form, its own password checks and its own table of users. *(opening on the polygon field; first path `your application → localhost:8080/realms/myrealm/protocol/openid-connect/auth`, waiting)*
2. Every day developers built those again. *("Your applications don't have to deal with" + login forms, authenticating users, storing users, struck through)*
3. Until the user is sent to one Keycloak address to sign in. *(silent beat: the address and one sentence)*
4. Because of that, the sign-in page offers every way in with no change to the application. **Turn:** the only dark section; Keycloak's real sign-in screen, large, beside every way in, each with its console path.
5. Until finally one sign-in reaches every application. **Peak:** "Login once to multiple applications." The one place the path runs full-bleed and fans into every client of the realm, lit blue. Then the admin and account consoles, and every feature with where you set it.
6. Ever since, signing out once signs out of everything. **Ending:** the polygon field again (cropped to its blue end), "Logout once.", the same path struck through for every client, and the one `docker run` command that starts it.

Turn at about 0.4 of the page (a little early; the peak has to follow the sign-in). Peak at about 0.5 to 0.6.

## Kept, cut, merged

Kept: the real logo; the polygon field (ground of the first and last screens); headline and subline verbatim; Get Started and Download in the first screen; the dark News strip with the same three dated posts in the same place; GitHub stars (text, dated); the sign-in screenshot (amplified to the turn); admin and account screenshots (captioned with their state); all twelve feature lines; CNCF line and logo; nav; legal footer verbatim.

Cut or merged: the three line diagrams (job done by path lines in type); the 12-cell icon grid (replaced by a ruled list naming where each feature is configured, grouped "in the admin console" / "in the server and your code"); the Single-Sign On section split across beats 2, 5 and the ending; Identity Brokering + Social Login + User Federation + Standard Protocols merged into the turn; Admin + Account Console merged; Authorization Services folded into the list.

## Pictures

None generated. Keycloak's own screenshots (screen-login, screen-admin, screen-account) and logo files from keycloak.org. The fan at the peak is a labelled SVG diagram in the page's own line and colour.

## Builder

Hallmark 2.0.0, custom route (scaffolded tokens and base; stamp at the top of `after3/style.css`). Final lint: `0 FAIL, 0 WARN, 4 WAIVED, 2 DISMISSED, 5 NOTE`. Waived: 64 (mono labels: the addresses are the material), 38iii (two-weight headline carried from the live page), 77 (planned narrow beats), 78 (four-size type stance), 80 (the fan is a labelled diagram of the product's behaviour). Dismissed: 59 (ten sections is the score), F15 (distance tiers). Notes under `copy: verbatim`: 58 (word counts; the feature index is the owner's text), 19 (legal line). First run had 27 FAIL (raw spacing, bare 1fr tracks, vh, focus ring on the dark band, middle-dot captions); all fixed.

## Fresh eyes

Not run, packet ready. Self-check only (not evidence): the motif shows in frames 1 to 9; frame 7 (two console screens) has no single dominant; the peak is quieter in the strip than the dark turn; frames 7 and 8 are close in texture.

## Not checked

- Fresh-eyes critique (step 7): pending.
- Contrast checked by the lint's render tier and by eye; text on the polygon field by eye only.
- No screen-reader pass. No motion beyond hover colour transitions.
- Console paths from the Server Administration Guide (latest); "Clients › Authorization" shortens "a client's Authorization tab"; "Guides › Server" for Clustering and High Performance points at the guides index.
- Fan labels "your next application" and "a service it calls" are illustrative; `myclient` and `account-console` are real names from Keycloak's guide and docs.
- GitHub stars (38.3k) and version 26.8.2 read 10 Dec 2026; will go stale.
- Fonts from Google Fonts; offline the page falls back to system sans and mono.
