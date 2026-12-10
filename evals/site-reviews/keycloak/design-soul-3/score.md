# Score: Keycloak home page (unofficial concept)

Kind of page: narrative
Copy: may be rewritten, but the owner's own sentences are carried where they exist (headline, subline, the feature lines, the SSO and sign-out sentences). New lines are few and plain.

## 1. Look

`look.js` on https://www.keycloak.org, 10 Dec 2026: 3.8 screens, 7 sections. Squint: one mass, centred (x 0.49), quiet rectangle 0.03, consolidation 0.06: a filled first screen. Strip: polygon hero, dark news band, then three near-identical light screens of "heading + paragraph + small diagram/screenshot" alternating sides (height variation 0.22, longest pause 1.3: every gap the same). Ends on a 12-cell icon grid and the CNCF logo. Type: system-ui, six sizes.

### Material (ten facts, no adjectives)

1. Users authenticate with Keycloak rather than with individual applications; applications don't deal with login forms, authenticating users or storing users.
2. Once logged in to Keycloak, users don't log in again for another application; logging out once logs them out of all applications that use Keycloak (single sign-out).
3. The sign-in page lives at a Keycloak address, per realm: `localhost:8080/realms/master/protocol/openid-connect/auth?client_id=myclient` (in Keycloak's own screenshot).
4. A realm is equivalent to a tenant; `master` is only for managing Keycloak; the guide creates `myrealm`, a user `myuser`, a client `myclient`.
5. It starts with one command: `docker run -p 127.0.0.1:8080:8080 -e KC_BOOTSTRAP_ADMIN_USERNAME=admin -e KC_BOOTSTRAP_ADMIN_PASSWORD=admin quay.io/keycloak/keycloak:26.8.2 start-dev`.
6. Social login, OpenID Connect and SAML 2.0 identity providers are added in the admin console under Identity providers, with no change to the application.
7. LDAP and Active Directory are connected under User Federation; custom providers can be written for other stores.
8. Password policies live under Authentication › Policies; themes under Realm settings › Themes; fine-grained authorization on a client's Authorization tab; sessions can be signed out under Sessions › Sign out all active sessions.
9. Users manage their own account in the Account Console: profile, password, two-factor, sessions ("Signed in devices", "Current session"), linked providers.
10. Protocols: OpenID Connect, OAuth 2.0, SAML 2.0. Keycloak is a CNCF incubation project. Latest server release 26.8.2.

Native object: the realm's sign-in page, reached by redirect: "Sign in to your account", at a `/realms/<realm>/protocol/openid-connect/auth` address.
Its states: not signed in (redirected) → signed in (a session) → signed in elsewhere without asking (SSO) → signed out of all at once.
The sentence only they say: "Users authenticate with Keycloak rather than individual applications." (and the URL shape `/realms/…/protocol/openid-connect/auth`, which is Keycloak's alone)

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The logo (hex icon + KEYCLOAK wordmark), top left | carry: the real `logo.svg`, same place |
| The big hexagon mark on the right of the old first screen (missed in the draft's Keep list; the critic caught it) | carry: the real `icon.svg`, large, right half of the first screen; the first path ends at it |
| The low-poly red-to-blue field filling the first screen | amplify: it becomes "Keycloak's ground". It fills the first screen as before and returns at the ending; the rest of the page is the application's white |
| Headline "Open Source / Identity and Access Management" and its subline | carry verbatim |
| Get Started and Download in the first screen | carry, first screen, same order |
| The dark News strip with three dated posts right under the hero | carry: same place, same three posts, dates and links |
| GitHub stars badge in the header (38.3k) | carry as text with the date read |
| The real sign-in screenshot (first picture on the old page) | amplify: it becomes the turn, at large size |
| Admin console and account console screenshots | carry, captioned with the state each shows |
| The 12-cell feature grid | carry every item and its own short line, placed in the beat it belongs to (turn, peak, consoles, ending); retire the icon-card grid. Revision 1: the separate list is cut; the five server-side items sit above the docker command |
| The three line diagrams (brokering, protocols, federation) | retire, replaced by the path lines drawn in type (same job: show what connects to Keycloak) |
| CNCF incubation line + CNCF logo | carry, footer area, real logo file |
| Nav: Guides, Docs, Downloads, Community, Blog | carry, same order |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| "Open Source Identity and Access Management" | keycloak.org home | 10 Dec 2026 |
| "Add authentication to applications and secure services with minimum effort. No need to deal with storing users or authenticating users." | home | 10 Dec 2026 |
| SSO paragraph: "Users authenticate with Keycloak rather than individual applications…", "Once logged-in to Keycloak, users don't have to login again…" | home | 10 Dec 2026 |
| Single sign-out: "users only have to logout once to be logged-out of all applications that use Keycloak" | home | 10 Dec 2026 |
| Brokering, social login "just a matter of selecting", "No code or changes to your application is required" | home | 10 Dec 2026 |
| LDAP / Active Directory, custom providers | home | 10 Dec 2026 |
| Admin console and account console sentences | home | 10 Dec 2026 |
| OpenID Connect, OAuth 2.0, SAML 2.0 | home | 10 Dec 2026 |
| The 12 feature names and lines (Single-Sign On … Password Policies) | home | 10 Dec 2026 |
| News: 08 Dec "Keycloak Node.js Adapter End-of-Life" (/2026/12/node-js-connect-eol); 27 Nov "Keycloak Workflows in Practice, Part 1: Automating Identity Lifecycle" (/2026/11/workflows-part-1-automating-identity-lifecycle); 20 Nov "Meet Keycloak at FOSDEM on Jan 30/31!" (/2026/11/preparing-fosdem-2027) | home | 10 Dec 2026 |
| GitHub stars 38.3k | home header badge (capture) | 10 Dec 2026 |
| Version 26.8.2 | /downloads | 10 Dec 2026 |
| docker run command, `start-dev`, admin/admin bootstrap, port 8080 | /getting-started/getting-started-docker | 10 Dec 2026 |
| "A realm in Keycloak is equivalent to a tenant"; master realm only for managing Keycloak; myrealm/myuser/myclient | getting-started-docker | 10 Dec 2026 |
| Console locations: Identity providers; User Federation; Authentication › Policies; Realm settings › Themes; Sessions › Sign out all active sessions; client Authorization tab; Clients | Server Administration Guide (docs/latest/server_admin) | 10 Dec 2026 |
| Screenshot URL `localhost:8080/realms/master/protocol/openid-connect/auth?client_id=myclient`; "Current session"; "Signed in devices" | Keycloak's own screenshots (screen-login.png, screen-account.png) | 10 Dec 2026 |
| "Keycloak is a Cloud Native Computing Foundation incubation project" | home footer | 10 Dec 2026 |
| Copyright lines | home footer | 10 Dec 2026 |

Not available and not used: user counts, customers, quotations, benchmarks.

## 2. The idea

The one fact true here and of no rival: applications send people away to sign in, to an address that is Keycloak's own (`/realms/myrealm/protocol/openid-connect/auth`), and everything else (providers, directories, policies, themes, sessions) is set at an address in the console, not in code. Rivals are sign-in services too, but the realm path, the self-run `localhost:8080`, and "just a matter of configuring" are Keycloak's.

| Candidate (truth → what the page does) | Kind | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. Apps hand sign-in to one Keycloak address → the page follows one redirect; every part is marked with the address where it happens | material | "The page is the trip a user takes: from your app, to the Keycloak sign-in page, signed in everywhere, signed out everywhere. Every section is labelled with its real Keycloak address." | Auth0 has a hosted login too, but not realms, not localhost:8080, not console paths; mostly no | 9 (table = feature rows with console path; button = a link with its destination path; quotation = none needed, the product's own sentences; number = version and stars with date; empty state = the signed-out ending; picture = real screens captioned by URL and state; section break = the path line handing over; footer = the last address; phone = path labels wrap above; last screen = sign out / start) |
| B. It runs from one command → the page is the first hour: terminal, console, realm, user, client, signed in | layout | "The page is the getting-started guide as a timeline." | Ory, Zitadel, Authentik also start from one command; weak | 6 (middle frame fell flat: features became a numbered list) |
| C. One sign-in lights every app; one sign-out darkens them → sections are applications that switch on as the session passes and off at the end | behaviour | "Sections light up as you sign in and go dark when you sign out." | any SSO product | 5 (no answer for the table, the price, the footer) |

Two-frame sketches made for: A and B (`sketches/a-redirect.png`, `sketches/b-firsthour.png`).
Chosen: A. Its middle frame (the twelve features) became a ruled list where each feature carries the console path where it is configured: "Configured, not coded." B's middle frame was just a list. C is folded into A as the peak (SSO) and the ending (single sign-out).

## 3. The rules

- Shape: the path line: a hairline that starts at a mono address and runs to the right. Every section opens on one; no boxes.
- Behaviour: things are addressed. Every heading, row, picture and link carries the address it lives at, and each section hands over to the address the next one begins on.
- Limit: Red Hat Text and Red Hat Mono only (mono only for addresses, commands and states); no icon cards, no shadows, no rounded cards, no gradients except the carried polygon field; no second decoration; screens flat, at true proportions.
- Signal (colour and its one meaning): Keycloak blue (the sign-in button's #0066cc, oklch ~ 52% 0.17 255) means "this goes through Keycloak": a live path, a signed-in session, the primary action. Signed-out paths go grey and are struck through.
- Voice, with one sentence in it: Keycloak's own plain, second-person sentences, stated as facts and addresses. "Your application sends the user here. Keycloak does the rest."
- The one place the rules break: the peak (single sign-on). The path line, everywhere else a hairline at a section's top-left, runs full-bleed and fans into every client of the realm at once, all lit; the only screen where the signal colour is the ground of a mass of lines.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | the polygon field (Keycloak's ground); headline; under it the first path: `your application ──▶ /realms/myrealm/…/auth`, not yet followed |
| Section headings | each sits under its address in mono (`/realms/myrealm/protocol/openid-connect/auth`, `/admin/master/console/#/myrealm/identity-providers` style; only real paths) |
| Break between sections | the path line: last thing of one section is the address of the next |
| List or table row | feature name · its own line · where it lives (console path) on one hairline |
| Buttons and links | text links carry the destination path; primary button in signal blue; hover underlines and lights the path |
| Numbers and data | version 26.8.2 and 38.3k stars printed as states, with "read 10 Dec 2026" |
| Pictures | Keycloak's real screenshots only, flat, captioned with the URL and the state they show (Sign in · Current session · Realm settings) |
| Quotations and proof | none invented; proof is the real screens and CNCF line |
| Footer | the last address: `localhost:8080` after `docker run`, then nav, CNCF, the unofficial line |
| Phone layout | addresses sit above headings and wrap at slashes; the fan at the peak becomes a vertical list of lit clients |
| Last screen | polygon field again; the same path line as the first screen, now with the sign-out state answered and the command that starts it all |

## 4. The score

### The story

1. Once every application kept its own login form, its own way of checking passwords and its own table of users.
2. Every day developers built those again, for every app.
3. Until they let the user be sent to one Keycloak address to sign in.
4. Because of that the sign-in page can offer every way in (passwords, social networks, other OpenID Connect and SAML providers, LDAP and Active Directory) with no change to the application.
5. Until finally a user who signs in once is signed in to every application of the realm, and an admin configures all of it from one console instead of code.
6. Ever since, signing out once signs out of everything, and the whole thing starts with one command on localhost:8080.

Source sections cut or merged, and why:
- Single-Sign On paragraph split: the "apps don't deal with login" half is beat 2; the "login once" half is the peak; the sign-out half is the ending.
- Identity Brokering and Social Login + User Federation + Standard Protocols merged into beat 4 ("every way in"), placed beside the sign-in screen they feed.
- Admin Console + Account Console merged into beat 6, one pair of screens.
- Authorization Services folded into the feature list (beat 7) with its console path.
- 12-cell grid → beat 7, the addressed list. Its "Single-Sign On", "Standard Protocols", "Social Login", "Identity Brokering", "LDAP" rows repeat earlier beats; they stay because the list is the index a returning visitor scans, and each row now adds its location.
- The three diagrams cut; their job done by path lines in type.
- News kept in its old place (beat 1b). Old order (features in source order) not kept.

### Beats

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 (open) | promise | path introduced, not followed: `your application ──▶ ?` | headline | right half of the polygon (the old logo's place, left quiet) | picture (polygon) | open | wide | 0.85 | news strip as its bottom edge |
| 1b | — | orient | dated items as addresses (/2026/12/…) | three news lines | none (a strip) | dark | dense | close | 0.12 | hard edge (carried) |
| 2 | 1–2 | show | what the app no longer does, struck through: login forms / authenticating users / storing users | the three struck lines, large | left third under the address | light | open | medium | 0.9 | path line runs down and right into the silent beat |
| 3 | 3 | turn-in (silent) | the redirect address alone | one sentence + the address | everything around | light | silent | close | 0.6 | the address becomes the screenshot's address bar |
| 4 | 3–4 | turn | the path arrives: the real sign-in page, large; every way in listed beside it, each with its console address | the sign-in screenshot (largest picture on the page) | below and right of the list | dark (the only full dark section: you are now "inside Keycloak") | medium | close | 1.3 | hard cut in (the turn's one hard cut); out by a lit path line |
| 5 | 5a | peak | rule broken: path runs full-bleed and fans to every client of the realm, all lit blue | the fan of lit lines | the left column above the sentence | light | open | wide | 1.2 | the fan's last line ends at "account-console", which is the next screen |
| 6 | 5b | prove | the console screens, captioned by address and state | admin + account screens | right margin beside the smaller screen | light (tint) | medium | medium | 1.1 | shared left edge into the list |
| 7 | 5c | orient/compare | every row addressed: feature · line · where it lives | the ruled list as one mass | left column above the label | light | dense | close | 1.0 | short compressed section before the release |
| 8 | 6 (end) | return | path from first screen, answered: sign out once, struck through everywhere; then `docker run …` → `localhost:8080` | the command line + Get Started | right half of polygon, as in beat 1 | picture (polygon) | open | wide | 0.9 | footer under it |
| F | — | — | last address: nav, CNCF, unofficial line | — | — | light | dense | — | 0.3 | — |

Turn is beat: 4 (the sign-in page, dark ground, the hard cut). At about 0.38–0.52 of the page; slightly before the third quarter, accepted because the peak must follow the sign-in.
Peak is beat: 5 (single sign-on fan, the one rule break) at about 0.52–0.66.
Silent beat: 3, just before the turn (the address and one sentence).
First frame and last frame, as a pair: first: polygon, headline left, path `your application ──▶ /realms/myrealm/…/auth` waiting, Get Started. Last: polygon, same left column: "Logout once. Logged out of every application." with the same path line now struck through grey for every client, then the command that starts it, `localhost:8080`, and Get Started again.

### Space

Grid: 12 columns in 1440 with 72px gutters. Lines everything hangs from: x=72 (addresses, headings), x=560 (body, list rows, second column), x=1368 right edge.
Distance tiers: inside a unit 8px; between units 32px; between sections 200–280px (about 30x).
Type stance: calm headline. Sizes: 64 (display), 32 (section headings), 18 (body / lead), 14 (mono addresses). Four sizes.
First screen: figure = headline, left five columns; emptiness = right half of the polygon, full height; order: headline, path line, Get Started; then the news strip.

### Pictures

Medium and line: Keycloak's own screenshots, plus path lines drawn as type and 1px SVG lines.
Palette: the page's ink, white and signal blue; the screenshots' own colours.
Crop and frame: true proportions, no tilt, no shadow, a 1px rule frame; each captioned with URL and state.
Never in them: generated imagery, people, redrawn logos, fake product states.
Decision: no generated pictures (pictures.md list stops at item 1: the subject's own material).

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| 1 | one figure: the headline block, left; quiet right half of the field (reading 0.12 quiet rectangle, 0.16 consolidation: the script reads the polygon texture as busy; by eye the right half is calm) | turn findable (frame 4, the only dark frame); first path wrapped; ending headline sat on the dark-red corner of the field (unreadable); index rows' middle column wrapped to four lines; console section on a tint added a ground change | first path set on one line, running to the right gutter; ending field cropped to its pale/blue end (190%, 88% 85%) so the last frame is the blue end of the same field; index head column narrowed, rows widened; console tint removed; fan lines 3px, trunk 8px, fan 560px tall |
| 2 (after Hallmark lint) | unchanged | turn 4, peak 5-6, pair 1/9 visible; frames 7 and 8 (consoles, index) close in texture | lint fixes: svh, tokens for spacing, minmax tracks, focus ring on dark, captions without middle dots, typographic apostrophes, meta description; "signed in" label lifted above the trunk so the line is unbroken; phone nav fitted; lazy loading removed (console screens were blank in full-page capture) |

Readings I did not obey: ground changes 11 (reference 0-5). Real jumps: header → field → news (dark, carried) → white → turn (dark) → white → field (ending) → footer. The news band and the field are Keep items; the turn's dark is the planned hard cut. Recorded as an override.

Self-check (not fresh eyes) on questions 2, 3, 6, 7: the address motif is visible in frames 1-9; frame 8 (index) is the one most like any site, saved only by the blue console paths. Every frame has one dominant except 7, where the two console screens compete. Turn at frame 3-4 is unmistakable; the peak (frame 5-6) is quieter in the strip than the turn, a weakness: it is light, with thin lines. First and last frames pair: same field, same left column, red end to blue end.

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | composed | 1. first screen needs a figure on the right (sign-in page there, path ending at its address bar); 2. merge frames 7 and 8, cut the table, console paths as captions, server items above the command; 3. close the gaps in frames 1-3, one edge, merge 2 and 3, halve space after the fan | the SSO fan-out answered by the struck list at logout | 1: done with the real hexagon icon (Keep item the draft lost), screenshot kept at the turn (declined, see Revision 1); 2: done; 3: done. Also fixed: realm label/picture mismatch, stars date out of the nav, phone URL breaks at slashes, ending names larger, ending action changed to 'Start it on Docker' |


## Revision 1 (after fresh eyes, round 1: "composed")

Score changes, made before the page:
- **Beat 1:** figure is now the real hexagon icon (`icon.svg`, ~440px) in the right half; the first path runs from "your application" to it. The polygon stays at full prominence. Download gets the paper fill it had on the live page so it does not vanish.
- **Beats 2 + 3 merged** into one screen on one edge (x=632): the struck list, then directly the redirect address and "Users authenticate with Keycloak rather than individual applications." The silent beat is cut: the critic read it as a failed load, not a rest. No silent beat remains; recorded as a departure from score.md's four marked rows.
- **Beat 4 (turn):** label made to agree with the picture: `/realms/master/protocol/openid-connect/auth`, with a caption line saying the capture uses the master realm and an application would use its own realm.
- **Beats 6 + 7 merged:** the consoles beat holds both screens, captioned with where things are set (Realm settings tabs, Sessions, Clients › Authorization; Account console Device activity); Authorization Services gets its own sentence back. The 13-row table is cut; rows that repeated the turn and peak go; the five "in the server and your code" items move to the ending, above the command.
- **Ending:** struck client names set at body size in ink; the action is changed by the journey: "Start it on Docker" (the docker guide) with Download beside it.
- Space after the fan halved. Stars date moved out of the nav bar into the footer ("GitHub stars read 10 Dec 2026").

Declined, in writing:
- **Moving the sign-in screenshot into the first screen** (part of change 1). The turn is the reveal of Keycloak's own sign-in page; putting it in frame 1 would empty the turn and give away the redirect before the page follows it. The figure the critic asked for is supplied by the real hexagon mark, which the live page had there and the draft had dropped.
- **Cutting the polygon's saturation behind the figure.** It is Keycloak's own artwork on the Keep list; I did not recolour it. The icon has enough contrast against it.

### Look again after revision 1

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| 3 (revision 1) | two masses: headline left, hexagon right; the quiet is now the band under the path and the pale middle of the field (quiet-rectangle reading fell to 0.08: the script counts the icon as filling the right half, which is the point) | 8 screens instead of 9.6; frame 2 now holds the struck list and the redirect together; turn frame 3; peak 4-5; one console frame (6) instead of two; ending 7-8. Draft vs new strip: the catalogue frame is gone and frame 1 has a figure | Hallmark lint after revision: 0 FAIL, 0 WARN, 4 WAIVED, 1 DISMISSED, 5 NOTE |

Still weak: the ending now runs two screens (logout, server list, command); the peak is still lighter in the strip than the turn.
