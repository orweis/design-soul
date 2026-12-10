# Score: Keycloak (keycloak.org home page)

Opens with: a promise, with the real sign-in page as its figure
Body: story (with one reference list inside: the twelve features)
Scope: rebuild
Copy: may be rewritten; the owner's own sentences are reused wherever they carry the beat

## 1. Look

`look.js` on the live page (design-soul-4/before-*): 3.8 screens, 7 sections. Squint shows one mass, centred (x 0.49), largest quiet rectangle 0.03: the low-poly banner fills the first screen edge to edge and the headline, the hex logo and two buttons share it. Strip: banner, dark news band, then three screens of identical "heading + two paragraphs + picture on the right" rows, then a 12-item icon grid and the CNCF footer. Density range 0.16, section height variation 0.22: one texture from the news band down. Phone header 102 px (logo, burger, and the stars badge on a second line).

### Material (ten facts, no adjectives)

1. Applications send their users to Keycloak to sign in; its own screenshot shows that page at `localhost:8080/realms/master/protocol/openid-connect/auth?client_id=myclient`.
2. You run it yourself. One command starts it: `docker run -p 127.0.0.1:8080:8080 -e KC_BOOTSTRAP_ADMIN_USERNAME=admin -e KC_BOOTSTRAP_ADMIN_PASSWORD=admin quay.io/keycloak/keycloak:26.8.2 start-dev`.
3. A realm is its unit of tenancy: "A realm in Keycloak is equivalent to a tenant." It ships with one realm, `master`, kept for administering Keycloak.
4. Every part has an address on your server: the admin console at `http://localhost:8080/admin/`, each user's account console at `server-root/realms/{realm-name}/account`.
5. Single sign-on and single sign-out: "users only have to logout once to be logged-out of all applications that use Keycloak."
6. It brokers other identity providers (OpenID Connect, SAML 2.0, social networks: its diagram shows Google, GitHub, Facebook, Kerberos) and federates LDAP, Active Directory and relational databases.
7. The admin console has a fixed menu: Clients, Client scopes, Realm roles, Users, Groups, Sessions, Authentication, Identity providers, User federation, Realm settings, Events (screenshot and admin guide).
8. The account console lets a user see "Signed in devices" with a "Current session" badge and sign out of unfamiliar devices.
9. Standard protocols: OpenID Connect, OAuth 2.0, SAML 2.0; the home page shows the OpenID Certified, OAuth 2 and SAML marks.
10. Current release 26.8.2 (downloads page). Keycloak is a CNCF incubation project. GitHub badge reads 38.3k stars.

Native object: the sign-in page at your own address, and the path that leads to it.
Its states: signed out / signed in once / signed in everywhere / signed out everywhere; a session that is "Current session" or unfamiliar.
The sentence only they say: "Users authenticate with Keycloak rather than individual applications." (with the `/realms/…/protocol/openid-connect/auth` path, which only Keycloak prints)

### Keep

Old first-screen links and controls: logo (home), Guides, Docs, Downloads, Community, Blog, GitHub Stars badge (38.3k), Get Started (→ /guides), Download (→ /downloads), three news links. All kept (ticked at build, see section 8).

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| Keycloak logo (wordmark + hex) top left | carry, real `logo.svg` |
| The big hex icon filling the right of the hero | retire as hero figure, replaced by the real sign-in page (the thing the hex stands for); the hex `icon.svg` returns as the server-root mark in the address line and at the ending |
| The low-poly red-to-blue banner | carry, real `banner.svg`, as the ground behind the sign-in screenshot in the first screen and behind the command in the last: the old page's colour, now framing the product |
| "Open Source / Identity and Access Management" headline | carry as the category line, owner's words |
| "Add authentication… No need to deal with storing users…" | carry, owner's words |
| Get Started and Download buttons, brand blue | carry, same labels, same targets, site's link blue `#428bca` family |
| Nav: Guides Docs Downloads Community Blog | carry, same order |
| GitHub Stars badge | carry, real `stars-large.svg`, dated in the ending |
| Dark news band with three dated posts | carry directly under the first screen, same dark ground |
| Six feature sections with real screenshots and diagrams | amplify the screenshots (larger, captioned with their address); text compressed to the owner's key sentences |
| Protocol marks (OpenID Certified, SAML, OAuth 2) | carry, real `dia-protocols.png` |
| Twelve-feature icon grid | carry, redrawn as the console map (peak) |
| CNCF mark and line | carry, real `cncf_logo.png` |
| Legal footer (Keycloak Authors, Linux Foundation, trademark link) | carry verbatim |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| "Open Source Identity and Access Management" | home page | 2026-12-10 |
| "Add authentication to applications and secure services with minimum effort. No need to deal with storing users or authenticating users." | home page | 2026-12-10 |
| News: 08 Dec "Keycloak Node.js Adapter End-of-Life"; 27 Nov "Keycloak Workflows in Practice, Part 1: Automating Identity Lifecycle"; 20 Nov "Meet Keycloak at FOSDEM on Jan 30/31!" with their URLs | home page | 2026-12-10 |
| All feature-section sentences (SSO, brokering, federation, admin console, account console, protocols, authorization) | home page | 2026-12-10 |
| Twelve features and their one-line descriptions | home page grid | 2026-12-10 |
| Screenshots: login, admin (realm `master`, tabs General/Login/Email/Themes/Keys/Events/Localization), account (Device activity, Current session), diagrams | home page image files | 2026-12-10 |
| Admin menu items and where features are configured: Identity providers; User Federation; Authentication › Policies tab (password policies); Realm settings › Themes tab; Sessions (sign out all active sessions); Clients › Authorization tab | Server Administration Guide (keycloak.org/docs/latest/server_admin) | 2026-12-10 |
| `http://localhost:8080/admin/` ; `server-root/realms/{realm-name}/account` | Server Administration Guide | 2026-12-10 |
| docker run command with 26.8.2, "starts Keycloak exposed on the local port 8080 and creates an initial admin user" ; "A realm in Keycloak is equivalent to a tenant." ; "Initially, the realm has no users." | Getting started, Docker guide | 2026-12-10 |
| 26.8.2 is the current server release | downloads page | 2026-12-10 |
| 38.3k GitHub stars | stars-large.svg on home page | 2026-12-10 |
| "Keycloak is a Cloud Native Computing Foundation incubation project"; legal lines | home page footer | 2026-12-10 |

## 2. The idea

The one fact true here and of no rival: Keycloak is a server you run, and every part of it, the sign-in page included, lives at a path on your own address (`/realms/myrealm/…`, `/admin/`). Hosted rivals' sign-in lives on their domain; the realm path is Keycloak's own vocabulary.

| Candidate (truth → what the page does) | Kind | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. Apps send users to Keycloak and get them back → the page is one round trip: app, sign-in, back to every app | layout | "The page follows one sign-in, out of your app and back." | Yes: Auth0 Universal Login, Okta, any OIDC provider | 6 (no answer for the feature table, price, empty state, footer) |
| B. Every part of Keycloak lives at an address on your server → each section is a place, entered by its real path | material | "Every section is a page in your own Keycloak, and it tells you the path." | No: the paths `/realms/…/protocol/openid-connect/auth`, `/admin/` and the console menu are Keycloak's | 9 (table: feature → where it lives; button: shows where it goes; number: version in the command; empty state: "Initially, the realm has no users"; picture: captioned with its address; break: the path changes; footer: server root; phone: path truncates from the left; last screen: the command that makes the address exist. Quotation: none on the True list) |
| C. One sign-in, one sign-out, for all apps → each section shows one action changing many things | behaviour | "Do it once; watch it happen everywhere." | Yes, any SSO product | 5 |
| D. Keycloak sits between apps and where users live → one hub drawing gains a spoke per section | one drawing | "A hub diagram that grows down the page." | Yes, and the old page already draws it | 6 (feature list crowds the hub) |

This skill's habits the chosen idea uses, and the subject's reason for each: none of the mono file/log (paths are set in the text face, as a browser's address bar sets them); no left line with dots; no giant word. One near-habit: a dark column at the peak. Reason: it is the admin console's own dark sidebar, shown as the console shows it, not a cut of the page's ground. Hallmark's Spent list names "a hue picked for the category, such as blue for software": the cyan and blue are Keycloak's own logo and link colours, kept under the Keep list.

Two-frame sketches made for: B (address) and D (hub), in `sketches/` (b-address-*, d-hub-*).
Chosen, and what it did with the middle frame: B. Its middle frame took the dullest content, the twelve-feature grid, and made it a map: each feature beside the place in the console (or the guide) where you switch it on, against the real console menu. D's middle frame was a generic hub any identity product could draw, and with twelve features it crowds.

## 3. The rules

- Shape: the address line, one rounded bar holding a server root and a path. Every section is entered through one.
- Behaviour: things point to where they live. Each screenshot, feature and link carries its path.
- Limit: one family (Red Hat Text, the product console's own face); no monospace; no cards, no icon grid, no new gradients (the kept banner is the only one); no new pictures; no shadows except the screenshots' own window chrome.
- Signal (colour and its one meaning): Keycloak cyan (`#00b8e3` mark, `#00759a` as text) means "a path in your own Keycloak", and nothing else is cyan. The buttons keep the site's link blue (`#326d9f`) by convention.
- Voice, with one sentence in it: plain second person, the owner's sentences where they exist, every claim tied to a place. "Your apps send users here. It runs at your address."
- The one place the rules break: the peak. The address line, everywhere else a single line, branches: one server root, twelve paths, the whole console at once.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | headline beside the real sign-in page, whose own address bar shows `/realms/master/protocol/openid-connect/auth`; the path in that bar is repeated, set in our address line above the headline |
| Navigation and its smallest control | nav sits as `keycloak.org/` followed by its sections; hover and focus draw the cyan path underline; the stars badge is the real file |
| Where-you-are marker (long pages) | a thin sticky address line under the nav shows the current section's path (`/realms/myrealm/account`, `/admin/` …) and updates on scroll |
| Section headings | each preceded by its address line chip; heading is a plain sentence |
| Break between sections | the path changes; the chip of the next section is the hand-over |
| List or table row | feature name → the place it lives (console menu › tab, or guide) |
| Buttons and links | primary button keeps brand blue; under each, its destination path in small cyan (`/guides`, `/downloads`) |
| Numbers and data | version 26.8.2 inside the real command; stars 38.3k dated; news dates |
| Pictures | real screenshots and diagrams at true proportion, each captioned with the address where you'd see it |
| Quotations and proof | no quotations exist; protocol marks (real file) sit in the protocols beat; CNCF mark at the ending |
| Footer | server root `keycloak.org/` with its paths, legal lines verbatim, unofficial line |
| Phone layout | address line truncates from the left and keeps the last segment; header one row |
| Last screen | the command that makes `localhost:8080` exist, on the kept banner ground, paired with the first screen |

## 4. The score

### The story

1. Once every application you built kept its own login form, its own user table and its own password reset.
2. Every day users signed in to each one separately, and each one had to be secured again.
3. Until Keycloak: your applications send users to one sign-in page that runs at your own address.
4. Because of that, users sign in once and are in everywhere, and sign out once and are out everywhere; because of that, they can bring the identities they already have (Google, GitHub, SAML and OpenID providers, LDAP, Active Directory); because of that, each user has a page of their own to see their sessions.
5. Until finally, behind the counter, one console holds every part of it, and every feature has a place in it.
6. Ever since, the address in that first screenshot can be yours: one command starts it.

Source sections cut or merged, and why:
- Single-Sign On → beat 3 (sentence 4a), text compressed to the owner's two key sentences.
- Identity Brokering + User Federation + Standard Protocols → merged into beat 4 ("where users already are"): all three answer "bring the identities you have"; swapping them lost nothing.
- Account Management Console → beat 5, before the turn (the user's side).
- Admin Console → the turn (beat 6, silent) and the peak (beat 7).
- Authorization Services → folded into the peak as one feature row ("Fine-grained authorization → Clients › Authorization").
- Feature grid → carried as the peak's map.
- Hero icon → retired, replaced by the real sign-in page.

Reference blocks: the twelve-feature grid is carried in the idea's shape (each feature → its place) at the peak. Protocol marks carried as one row of real files in beat 4.

### Beats

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | — | orient | nav as `keycloak.org/` + sections | logo | — | light | — | — | 64px | sticky |
| 1 | 3 | promise | the path introduced: our address line repeats the screenshot's own `/realms/master/protocol/openid-connect/auth` | real sign-in page on the banner | upper-left above headline, and right margin | light + banner panel | open | medium | 1.0 | banner panel's bottom edge sits on the news band |
| 2 | — | orient | news, dated | three post titles | — | dark (old page's own) | dense, short | — | 0.12 | hard edge (kept ground) |
| 3 | 4a | show | the path repeated: three example app addresses all resolve to the same auth path; sign out once | the redirect drawing (three addresses → one) | right half below | light | open | wide | 0.9 | shared left edge |
| 4 | 4b | show | the path receives: other providers and directories plug into the server | two real diagrams + protocol marks | between the diagrams, around the marks | light | medium | wide | 1.1 | caption line |
| 5 | 4c | show | the path personal: `/realms/myrealm/account` | account screenshot, "Current session" | left third | pale grey | open | close | 0.9 | chip of next path |
| 6 | 5 | turn | the path changes owner: `/admin/` | one sentence, the owner's: "Through the admin console administrators can centrally manage all aspects of the Keycloak server." | everything around it | light | silent | — | 0.6 | sentence sits at the top edge of the console |
| 7 | 5 | peak | the path branches: server root → every menu item → every feature | admin screenshot above the console map (dark menu column of the console + twelve feature rows pointing into it) | right margin beside rows | light with the console's dark column | dense | close | 1.5 | the map's last row ("…and it all starts with") leads into the command |
| 8 | 6 | return | the path made real: the command that creates `localhost:8080` | the docker command on the banner panel, same size and position as the first screen's screenshot | left, around the headline | light + banner panel | open | medium | 1.0 | footer |
| 9 | — | — | server root with paths; legal | — | — | light grey | dense | — | 0.35 | — |

Turn is beat: 6. Kind of turn: viewpoint, from the user's side of Keycloak (sign in, providers, their own sessions) to the administrator's side behind the counter.
Peak is beat: 7. Kind of peak: the fullest screen after a run of open ones: the whole feature table, as a map of the console.
Silent beat: 6, one sentence alone before the peak.
First frame and last frame, as a pair, at the same weight: first, headline left / real sign-in page at `localhost:8080/realms/master/…` on the low-poly banner right; last, "Run it at your own address" left / the command that starts `localhost:8080` on the same banner panel right, same size, with Get Started and Download again.

Tempo check: grounds light / dark strip / light / light / pale grey / light / light+dark column / light+banner / grey. Density open / dense / open / medium / open / silent / dense / open. Heights 1.0 0.12 0.9 1.1 0.9 0.6 1.5 1.0 vary. Hard cuts: only the kept news band.

### Space

First-screen studies made (three arrangements), and the one chosen: `studies/study-1-right` (headline left, sign-in page on the banner panel bleeding off the right edge), `study-2-left` (mirrored), `study-3-bottom` (headline across the top, screenshot rising from the bottom edge). Squints: study 1 and 2 each read as one figure (the dark browser window on the banner) with the text column as support; study 3 read as three masses (headline, paragraph block, window). Chose study 1: the headline faces into the figure, reading order left to right matches headline then proof, and the banner panel runs to the screen edge as the old banner did.
Grid: 12 columns in a 1440 container; three lines: x = 72 (everything's left edge), x = 620 (figure column / second text column), right edge 1368 (or the bleed).
Distance tiers (inside a unit / between units / between sections): 8 / 28 / 168 px (ratio 1 : 3.5 : 21).
Type stance (one size / two far apart / calm headline) and the sizes: calm headline, 64 px display over 17–19 px body; section heads 44; one silent sentence at 40; captions 15; the address line 14.5 (19 in its large state). Red Hat Text only; Red Hat Mono only inside the one command.
First screen: figure is the sign-in page in its dark browser window on the low-poly banner (right 57 %, bleeding off). Emptiness: the white band above the address chip and below the buttons in the left column, and the banner around the window. Order of seeing: the window, the headline, the address chip / buttons.

### What the visitor is shown

The one picture only this subject could have: the real sign-in page at `localhost:8080/realms/master/protocol/openid-connect/auth?client_id=myclient` (screen-login.png from keycloak.org).
Real views of the thing itself, and where each sits: login (first screen), brokering and federation diagrams (beat 4), account console (beat 5), admin console realm settings (beat 7). All before or at the midpoint except the admin view, which is the peak.
Proof marks kept (logos, badges, faces), as real files: OpenID Certified / SAML / OAuth 2 (dia-protocols.png), GitHub Stars badge (stars-large.svg), CNCF mark (cncf_logo.png).
Medium and line: what I make is drawn in HTML/CSS only, as the address line: rounded bar, 1px border, text face. The redirect drawing in beat 3 and the map in beat 7 are built from the same address line.
Palette: page ground white and `#f4f6f8`, ink `#1b1f24`, cyan signal, the console's dark `#212427` only inside the console map.
Crop and frame: real screenshots at true proportion, no tilt, their own window chrome, each with a one-line caption giving the address where you see it.
Never in them: generated pictures, people, redrawn logos, fake screens. No pictures are generated for this page: the subject's own material serves the idea better.

## 5. Build

Rough pass (whole page, real headings, blocks at true size): `studies/rough-*`. To be honest: the rough pass was a first full draft with its copy, not a headings-and-blocks pass. What the strip showed:
- (a) on the phone the hero column overflowed;
- (b) the hero chip was truncated on desktop;
- (c) the redirect drawing was too small to be its screen's figure;
- (d) a 304 px gap framed nothing before the silent beat;
- (e) the tree's pills floated above their rows.

What moved: hero column widened to 620 px with minmax(0, …); redirect drawing enlarged; turn padding cut; tree rows aligned; the nav address pill hidden until the first screen has scrolled away.

Builder, and its findings that were overridden: Hallmark 2.0.0, custom route (`theme.mjs scaffold --custom`, tokens filled from the score, stamp and critique lines at the top of the CSS). The Hallmark log was not written, to keep everything inside the site folder.

| Builder finding | Why the subject wins |
|---|---|
| FAIL 58: too many words on one screen | Owner's copy (the SSO sentences; in the draft, the feature tree's one-liners). |
| FAIL 58: hero carries 3 text blocks before its actions | The address chip states the idea, "Open Source Identity and Access Management" is the old headline (Keep), and the lead is the owner's sentence. |
| WARN 58: about 700 visible words (450 max); hero paragraph 20 words | Owner's own copy, compressed from about 900 words. |
| FAIL 44d at 1920: hero taller than 1080 | Not fixed; noted. |
| REFLEX 59: small gap between sections | In the draft, a deliberate crossing; after revision, 96 px from the silent beat to the peak. |
| REFLEX 80: drawn illustration (after revision) | It is a labelled diagram showing the owner's own diagram nodes, in the page's motif. |
| REFLEX 24b: 38 px and 307 px off-scale (after revision) | They tie the pills to the SVG wire coordinates. |
| WARN 19: "All rights reserved" | Legal text, verbatim. |
| WARN F15: three column gaps | 40 is the kept news band and 24 the gap inside a row; 72 is used for every section-level split. |
| REFLEX 26b: no :disabled styling | No control on the page can be disabled. |
| Spent: "a hue picked for the category" | The cyan and blue are Keycloak's own (Keep). |

Fixed rather than overridden (draft): pure #fff tinted, colour literals moved to tokens, spacing moved onto the scale and its tokens, glass header made solid, focus ring on the dark band, bare 1fr tracks, buttons wrapping at 320, straight quotes, meta description.

Draft lint: run 1, 51 FAIL, 35 REFLEX, 7 WARN; run 2, 12 / 2 / 4; run 3, 4 / 2 / 4.

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| rough | two masses; the nav pill doubled the hero chip | moves; 304 px dead gap before the turn; redirect drawing read as small text | see section 5 |
| draft (`draft/`) | one mass, the window on the banner; quiet rectangle 0.06, consolidation 0.09 | 7.0 screens; first and last frames paired; the turn is visible; the peak is calm, not full; frames 2 and 3 alike | phone: caption pill wraps, peak heading scales, command scrolls sideways |
| revision (`after4/after4-*`) | one mass; the quiet area is now one top-left shape (0.09 / 0.15) | 6.7 screens. Frame 3 is now the cyan wire drawing; the peak list is half as long, with no grey band; worst frame has 3 left edges; no gaps | see revision notes |

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | composed (only just); overall 6.5; better than the old page, not much better | 1. Redraw frame 3 in frame 2's hand (providers and directories as pills wired into one realm; protocol labels on the hairlines; drop the stranded badge row). 2. Cut the list to /admin/ rows, each with its own console address and a real sentence; move the keycloak.org four under the ending. 3. Close the gap after news; put the example caption at the drawing's top; pull the account screenshot back to the 72 px line; truncate the phone pill in the middle | the hero and the address-pill motif | all three taken; two parts declined (below) |

### Revision after round 1

Draft captures are kept in `design-soul-4/draft/`.

- **First screen (protected, touched lightly).**
  - The text column now sits at the bottom of its column, so the quiet area is one top-left shape running up to the nav (consolidation 0.09 → 0.15).
  - The `/guides` and `/downloads` captions under the buttons are removed; the critic read them as the maker's notes.
  - The phone pill now reads `/realms/master/…/auth`, and the phone headline is 38 px.
- **Change 1.** The two old grey-beam diagrams and the Google+ button art are replaced by one drawing in frame 2's hand. It shows exactly the owner's nodes:
  - Google, GitHub, Facebook, OpenID Connect, SAML 2.0 and Kerberos, under "Identity brokering and social login";
  - Active Directory, LDAP and a relational database via your own provider, under "User federation";
  - all wired into one `sso.example.com/realms/myrealm` pill.

  The owner's captions and the protocol badges sit as three notes below the drawing.
- **Change 2.** The peak is now seven rows, each with its own console place, and every one is taken from the Server Administration Guide:
  - Sessions (sign out all active sessions);
  - Clients (client type OpenID Connect or SAML);
  - Clients › Authorization (a client's Authorization tab);
  - Identity providers (select a provider and complete the fields);
  - User federation (add an LDAP or Kerberos provider);
  - Authentication › Policies (the Add policy list);
  - Realm settings › Themes (login, account, admin console and email themes).

  The keycloak.org group is gone. Its four claims are one line in the owner's words under the ending's lead. The grey band behind the peak is removed, along with the screenshot overlapping its edge.
- **Change 3.**
  - The gap after the news band is cut to 120 px.
  - The example caption now heads the drawing.
  - The account screenshot is back on the 72 px line.
  - The stars badge has its own line under the closing buttons.

Declined, with reasons:
- **Protocol labels on each hairline.** No source I read says which protocol each social provider uses, so I would be guessing. The owner's diagram shows OpenID Connect, SAML 2.0 and Kerberos as nodes, and they stay as nodes.
- **Dropping the badge row.** The badges are proof on the Keep list, kept as real files. I moved them under the drawing instead.
- **Restoring the giant hex** (noted by the critic as a loss). The sign-in page is its named replacement as the figure; the hex is on every address pill.
- **The admin screenshot clipped at its right edge.** That is the owner's own image file, and a real screenshot is not altered.

Lint after revision: run 4, 11 FAIL, 8 REFLEX, 5 WARN; run 5, 7 / 6 / 4; run 6 (confirming a token-only fix), 3 FAIL, 6 REFLEX, 4 WARN. All remaining items are in the table in section 5.

## 8. Finish and summary

True / Kept / Readable / Whole, with what was found:
- **True.** Every sentence on the page is the owner's or restates a source on the True list. Example application addresses (`shop.example.com` …) are labelled "For example". Stars 38.3k carry "as of 10 December 2026". No drawing imitates a screenshot; the only drawings are the address-line pills and lines. No logo redrawn; all marks are the real files. No pictures generated. After revision, every console place and every feature sentence in the peak comes from the Server Administration Guide (Sessions, Clients, the Authorization tab, Identity providers, User Federation, the Authentication Policies tab, the Realm settings Themes tab with login, account, admin console and email themes). The beat-4 drawing shows exactly the nodes of the owner's two diagrams.
- **Kept.** All old first-screen links present: logo, Guides, Docs, Downloads, Community, Blog, GitHub stars, Get Started, Download, three news items (news directly under the fold as before). Protocol marks, CNCF mark, legal lines verbatim. Big hex icon retired as figure, replaced by the real sign-in page; the hex returns as the address-line mark. Banner kept as ground of first and last screens.
- **Readable.** Body ink #3d4550 and #1b1f24 on #fcfdfe; muted #5b6470 = 6.0:1; cyan text #00759a = 5.2:1 (4.8 on the grey ground); button white on #326d9f = 5.5:1; news links #7cc7ec on #212529 = 8.2:1. Focus outline on every link and control, recoloured on the dark band and the banner. Headings in order (h1, h2s; the turn has a visually hidden h2). Phone: header 61 px, one row, Menu disclosure reaches all six links; no sideways overflow; buttons 48 px. Reduced motion: only two short transitions, both removed.
- **Whole.** Renders from `after4/` (assets local; fonts from Google Fonts, look.js reports Red Hat Text and Red Hat Mono rendered). No notes to self on the page. The command is the guide's command, reflowed with backslashes; the copy button strips the line breaks. Worst frame has 3 left edges after revision. No dead gaps.

The idea in one sentence: Keycloak is a server you run, so every part of it lives at an address of your own, and every section of the page is entered by its real path, ending with the command that makes the address exist.

Rules: shape, the address line; behaviour, everything points to where it lives; limit, one family, no mono except the command, no cards or icon grid, no new pictures; signal, cyan means "a path in your own Keycloak"; voice, the owner's sentences, plain second person. Break: at the peak the address line branches into the whole console.

Story: see section 4. Turn at beat 6 (viewpoint, user side to admin side), peak at beat 7 (the full feature map), silent beat 6, ending beat 8 paired with beat 1.

Kept, cut or merged, and why: (revision) the old brokering and federation diagram images are replaced by a code drawing of the same nodes, and the keycloak.org feature group is cut into one line under the ending. Draft: kept every link, mark and screenshot; merged brokering, federation and protocols into one beat (they answered the same sentence); turned the twelve-icon grid into the console map; folded Authorization Services into the map; retired the hero hex as a figure in favour of the sign-in page it stands for.

What fresh eyes said, and what changed: round 1 said composed (only just), 6.5 overall, better than the old page but not much. All three changes were taken, with two parts declined (protocol labels on the hairlines; dropping the badges). No second critic yet.

Made pictures and their prompts: none. All pictures are real files from keycloak.org.

Not checked, placeholders, and what I am unsure of:
- One fresh-eyes round has been run and revised; the second critic has not looked yet.
- Lint FAIL 44d at 1920 (hero taller than the screen) left unfixed; the last phone-only CSS fixes are not covered by a lint sweep.
- The hero's quiet area is weaker than the skill asks (quiet rectangle 0.06); the banner fills the right side, and I chose to keep it.
- The peak is calm rather than full; it may not read as the page's peak.
- Keyboard walk-through and screen-reader pass not done by hand; the nav address pill is aria-hidden.
- The admin console path `/admin/` and account path `/realms/myrealm/account` are from the admin guide; the `myrealm` name comes from the getting-started guide.
- Behaviour at widths between 900 and 1180 px checked only by reading the CSS.
