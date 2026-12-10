# Score: Descope home page (unofficial concept, round 4)

Opens with: a promise (headline, and the page's own flow drawn whole as its figure)
Body: story with lists inside (auth methods, frameworks, quotations, customer marks)
Scope: rebuild
Copy: may be rewritten; the owner's own sentences are reused where they carry a fact, quotations verbatim

## 1. Look

`look.js` on https://www.descope.com, 10 Dec 2026: 12.3 screens, 12 sections, centred dark hero (headline offset 0, centred-stack consolidation 0.2), a logo belt, then near-equal sections (height variation 0.27), 11 rows of equal items, frame 11 with 7 left edges, 5 lists with a rule on every row. Grounds: dark, dark, light x2, dark x2 (quotes), light to the end. Hero figure: three flow nodes (Welcome Screen, reCAPTCHA Enterprise / Assess, Sign In / Magic Link / Email) joined by wires across the bottom of the screen.

### Material (ten facts, no adjectives)

1. Descope Flows are drag-and-drop workflows built in the Descope Console; "you draw arrows between blocks on the canvas … the flow *is* the orchestration" (docs, Flows overview).
2. A flow is built from four kinds of block: Screens (the UI layer), Actions (the logic layer), Conditions (the branching layer), Connectors (the integration layer) (docs). The editor's add menu lists exactly these four, each with its own icon colour: Screen blue, Action purple, Condition green, Connector orange (real product image `Bot_check` and the hero nodes).
3. The output of a flow is a Descope session token (JWT), issued at the end of the flow (docs).
4. A flow is embedded in an app by its ID: `<Descope flowId="…" onSuccess … onError … />` in the React SDK (descope-js README).
5. Changes to an authentication flow are made without touching the codebase / without redeploying the app (home page: "Modify with ease", "Future-proof").
6. Four kinds of external identity: users, business customers, partners, AI agents / MCP servers (home page).
7. Eleven sign-in methods on the home page: magic links, passkeys, social login, One Tap, one-time passwords, SSO, OpenID Connect, biometrics, MFA, authenticator apps, passwords.
8. Three ways to build: Descope Flows (no code), SDKs, REST API, each given a first-person sentence on the home page.
9. Nine named customer quotations with case studies (GoFundMe, Databricks, Linktree, GoodRx, Navan, b.well, 6sense, You.com, Branch); one says SSO onboarding was "done in 15 minutes - small talk included!".
10. G2 Spring 2026 badges: Leader, Leader Small Business, High Performer, Momentum Leader, Best Support, Users Love Us.

Native object: the Flow: typed blocks joined by arrows on a canvas, ending in a session.
Its states: a block not yet connected; connected; a Condition branching; a branch taken; an error path; the End, where a session token is issued.
The sentence only they say: "The flow is the orchestration." (docs) — with the home page's own "Identity journeys for customers and AI agents".

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| Descope logo (real SVG from the header, dark and white versions) | carry, header and footer |
| Post-quantum banner above the nav ("See how Descope is moving to post-quantum cryptography. Learn more") | carry |
| Nav: Product, Use Cases, Developers, Customers, Resources, Company, Pricing; Log In; Sign up; Book a demo | carry all; menus become plain links to the same top pages (no mega-menus in a concept) |
| Hero CTAs: Sign up, Video overview | carry |
| The flow nodes in the hero (their own drawing of the product) | amplify: the whole page is built from them |
| Dark navy ground with cyan buttons and the logo's cyan-to-green | carry: dark for opening, turn, ending; cyan for the buttons |
| Customer mark belt "Powering auth for 1000s of organizations from startups to the Fortune 500" (18 marks) | carry as a still grid of the real files, not a belt |
| Four audiences (Users, Business customers, Partners, AI agents / MCP servers) | amplify: the Condition block, the one thing the visitor can work |
| Build / Manage / Secure tab with four Build points | merged into the canvas beat (only the Build tab's text was captured; Manage/Secure not used) |
| Six use cases (B2C, B2B, ATO prevention, orchestration, federation, agentic) | merged under the four audiences and the Connector beat, each keeps its Learn more link |
| Why customers choose: Fast, Flexible, Future-proof | merged: its three claims go into the canvas beat as text |
| Nine quotations with marks and case-study links | amplify: the turn and the peak |
| G2 badges / "Read our reviews on G2" | carry, at the peak beside the quotations |
| Integrations "We play well with others", Explore Integrations, Explore OIDC | carry as the Connector beat |
| Flows / SDKs / API with their first-person lines | carry, with a real SDK snippet |
| Frameworks list (20 names, 4 groups) + View all frameworks | compress into one calm block inside the developer beat |
| Auth methods (11, "Take me there") with "Believe it or not – implementing password auth also got easier." | carry as the Action block's method list, the joke kept |
| "Ready for liftoff?" closing, Speak with us | carry as the End block |
| Chat with Sales (Slack, "Anonymously - no Slack account required"), "Real person here" bubble | carry as a fixed small control, bottom right |
| Footer: Product incl. nine "Descope vs …" pages, App use cases, Auth methods, Developers, Resources, Company, Legal, socials, Leave a review | carry all links |
| Working controls: Log In, Sign up, Book a demo, Video overview, Learn more (banner) | all in the new first screen |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| "Identity journeys for customers and AI agents" and the hero paragraph | home page | 10 Dec 2026 |
| "Powering auth for 1000s of organizations from startups to the Fortune 500" | home page | 10 Dec 2026 |
| 18 customer marks (GoFundMe, Databricks, Linktree, GoodRx, Navan, You.com, b.well, Branch, Formstack, Glow, 6sense, Cequence, Vega, Zafran, WisdomAI, REVO, 7AI, WisdomTree) | home page logo files | 10 Dec 2026 |
| Four audiences and their sentences | home page | 10 Dec 2026 |
| Build points: Drag & drop user journeys; Frontend and backend; Your screens, your brand; Modify with ease | home page | 10 Dec 2026 |
| Six use cases and sentences, incl. "orchestration across 50+ third-party tools" | home page | 10 Dec 2026 |
| Fast / Flexible / Future-proof sentences | home page | 10 Dec 2026 |
| Flow blocks: Screens, Actions, Conditions, Connectors and their layer names; "the flow is the orchestration"; output is a session token (JWT) issued at the end of the flow; Subflows, Scriptlets | docs.descope.com/flows | 10 Dec 2026 |
| React snippet `import { Descope } from '@descope/react-sdk'` / `<Descope flowId=… onSuccess=… onError=… />` | descope-js react-sdk README | 10 Dec 2026 |
| Nine quotations, names, titles; company per quotation (from the card's logo and case-study link): Arnie Katz (GoFundMe), Naveen Zutshi (Databricks), Zachary Lin (Linktree), Nitin Shingate (GoodRx), Ofer Ben-David (Navan), Ross Hosman (b.well), Bryan Wise (6sense), David Li (You.com), Arkadiy Goykhberg (Branch) | home page markup | 10 Dec 2026 |
| G2 Spring 2026 badges (six files) | home page | 10 Dec 2026 |
| Eleven auth methods and their sentences; "Believe it or not – implementing password auth also got easier." | home page | 10 Dec 2026 |
| Flows / SDKs / API first-person lines | home page | 10 Dec 2026 |
| 20 framework names in 4 groups | home page | 10 Dec 2026 |
| Integrations sentence: "Enrich and secure your user journeys with third-party connectors. Go passwordless without changing your primary IdP using OIDC federated authentication." | home page | 10 Dec 2026 |
| Real product views: `Magic_link_-__dark_-_01` and `Bot_check_-_dark_` (flow canvas renders, 720x540), `Widgets_-_small_-_dark.svg` | home page | 10 Dec 2026 |

## 2. The idea

The one fact true here and of no rival: a Descope journey is drawn, not coded: four kinds of block joined by arrows, and "the flow is the orchestration", ending in a session token. (Auth0, Stytch, Clerk sell SDKs and code hooks; Ping's DaVinci also has a canvas, so the page has to use Descope's own four block kinds and its own end state, not "a flowchart".)

| Candidate (truth → what the page does) | Kind | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. The flow is the orchestration → the page is one Descope flow: each section a typed block, wired to the next, ending in a session. | layout + material | "Scrolling the page is walking one sign-in flow: screen, condition, action, connector, and at the bottom the session is issued." | Clerk, Stytch: no. DaVinci: only in outline; the four Descope kinds and their colours make it theirs | 9 (table: block contents list; button: the block's out-port; quotation: a note pinned off the wire; number: output value; empty state: unconnected port; picture: real canvas capture; break: the wire crossing; footer: after End; phone: blocks stacked with short wires; last screen: End node). Weak on price. |
| B. A journey is what the user sees → the page is built from rendered sign-in screens. | material | "The page is made of login screens." | Yes: every CIAM vendor shows a login box | 5 |
| C. One journey branches for each kind of identity → the page splits at a condition and rejoins. | behaviour | "The page splits into four lanes and rejoins in one token." | Partly | 6 (fine at the audience beat, decorative on lists) |

This skill's habits the chosen idea uses: none of the mono file, left dot line or giant word. One risk: lines running between blocks could become "a line down the left with dots" — the wire crosses the page width, entering each block at a different x, never a spine. The dark cut at the turn is used because the old page's quotations already sit on its dark ground (kept), and the Console canvas is dark. No mono labels (Hallmark's Spent list): block kinds are named in the text face with the product's coloured square, as the editor's own menu does.

Two-frame sketches made for: A and C (`sketches/`).
Chosen: A. Its middle frame (the eleven auth methods, the dullest list on the page) became an Action block's method picker wired to a Screen with the owner's joke, and still said "flow". C's middle frame was four columns and a decorative merge; its branching survives as the Condition beat inside A.

## 3. The rules

- Shape: the block: a rounded frame with one coloured kind-square in its corner, an in-port on one side and an out-port on the other; between blocks, one curved wire.
- Behaviour: every section is entered by a wire and leaves by one; it does one job of its kind (shows, decides, acts, connects) and passes on.
- Limit: Inter only, plus JetBrains Mono for code and the token; no cards without a kind, no icons except the four kind-squares, no gradient on type, no glow, no tilted screenshots, no sliding logo belt.
- Signal: cyan (the logo's cyan; #0081B3 on light ground) means "the path being taken": the live wire and the buttons that start it. The four kind colours are the product's own categorical labels and appear only on the kind-square and block border.
- Voice: plain, second person, present tense, the owner's nouns (journey, flow, screen, connector). "Draw the journey once; change it without a redeploy."
- The one place the rules break: the peak, where the nine customers speak: no blocks, no wire, the quotations and real marks cover a full-bleed field.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | headline as the flow's Start; the page's whole flow drawn small beneath it, each node a link to its section |
| Navigation and its smallest control | header buttons are the brand's cyan pills with an out-arrow; a thin progress wire under the header fills cyan as you move down (where you are on the path) |
| Where-you-are marker (long pages) | the progress wire; each block's kind-square and step number |
| Section headings | each sits inside its block, after the block's kind name ("Condition", "Action") |
| Break between sections | the wire leaves the block's out-port and crosses the boundary into the next block's in-port, at a different x each time |
| List or table row | rows are the block's options (the Action's methods, the Condition's branches), set like the editor's menu rows |
| Buttons and links | out-ports: pill + arrow; focus is a cyan ring; links underlined |
| Numbers and data | output values: "50+ third-party tools", "1000s of organizations", the JWT |
| Pictures | real canvas renders from the site at true size, flat, captioned as figures |
| Quotations and proof | the turn: customers take the page; real marks, G2 badges |
| Footer | after the End block; all old links, the unofficial line |
| Phone layout | blocks stack full width; wires become short vertical joins; the first-screen flow map becomes a horizontal scrolling row |
| Last screen | the End block: same size and place as the Start, the flow map again with every node passed and the wire lit to "Session token issued" |

## 4. The score

### The story

1. Once every app that signs people in needs a journey: sign-up, login, MFA, SSO, for users, business customers, partners, and now AI agents.
2. Every day that journey lives in code, so a new method, a tenant's SSO demand or a bot attack means a ticket and a redeploy.
3. Until Descope made the journey something you draw: screens, actions, conditions and connectors joined by arrows; the flow is the orchestration.
4. Because of that one flow can branch for each kind of identity, offer any method, call any outside tool, and run in any framework with as much or as little code as a team wants.
5. Until finally the teams running it say it themselves: done in 15 minutes, small talk included.
6. Ever since, every journey ends the same way, where this page ends: a session issued and a customer, partner or agent signed in.

Source sections cut or merged, and why:
- "One platform for all your external identities" (4 audiences) + "Power endless external identity use cases" (6 use cases) → one Condition beat; each use case sits under the audience it serves (B2C→Users, B2B→Business customers, Identity federation→Partners, Agentic identity→AI agents); ATO prevention and Identity orchestration move to the Connector beat, where outside signals and tools live.
- "Our no-code CIAM platform" (Build tab) + "Why customers choose Descope" → one canvas beat (sentence 3): both describe drawing and changing journeys without code.
- "We play well with others" → Connector beat.
- "Auth that meets devs where they are" + frameworks → one developer beat (sentence 4).
- Old order (audiences → platform → use cases → why → quotes → integrations → devs → methods → CTA) replaced by the order of a flow: Start → canvas → Condition → Action → Connector → code → customers → End.

Reference blocks: auth methods carried as the Action's option list; frameworks compressed to one calm block inside the developer beat; customer wall carried as a still grid in the opening's second half; quotations carried as the turn and peak; G2 badges carried at the peak; footer comparison pages moved below the ending (footer).

### Beats

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | promise | Start: the flow drawn whole and small, only Start lit; wire introduced | headline + flow map | upper right, around the headline | dark | open | wide | 1 | the map's first wire drops off the bottom |
| 2 | 1 | prove | the wire passes through a still grid of 18 marks (who already runs flows) | grid of marks | left third, beside the line | dark | dense | wide | 0.5 | ground turns light; wire continues |
| 3 | 3 | show | Screen block: the canvas itself, four kinds named | real Magic-link flow render at true size | right of the text column, below | light | open | medium | 1.2 | wire leaves its out-port, right |
| 4 | 4 | orient | Condition: the wire splits four ways; the visitor picks one branch, it turns cyan | the four branches | above the branches | light | open | wide | 1.1 | the chosen branch's wire drops on |
| 5 | 4 | show | Action: one block holding eleven methods, one selected | the method list | left half beside the block | light | dense | close | 0.9 | wire out right |
| 6 | 4 | show | Connector: outside tools and risk signals; real Bot-check render | Bot-check render | right | light tint | open | medium | 1 | wire out bottom left |
| 7 | 4 | show | Code: the same flow called from the app by its ID; three ways; frameworks compressed | code block | right of the three ways | light | dense | close | 1.1 | the wire stops at a pause |
| 8 | 5 | turn | silence: one customer sentence alone | the sentence | everything around it | dark | silent | close | 0.8 | hard cut (the turn's one) |
| 9 | 5 | prove (peak) | rules broken: no blocks, no wire; nine voices and their real marks on a full field | the wall of quotations | none: the fullest screen | dark | dense | wide | 1.6 | the wire re-appears from the field's foot |
| 10 | 6 | return | End: the map from beat 1 again, every node passed, wire lit to "Session token issued" | headline + completed map | upper right, as beat 1 | dark | open | wide | 1 | footer |

Turn is beat: 8. Kind of turn: speaker — the page stops talking and its customers do, on the dark ground the old page already gave its quotations.
Peak is beat: 9. Kind of peak: the fullest screen after a run of open ones (the wall of voices), where the block-and-wire rule is broken once.
Silent beat: 8, David Li's line "It usually takes weeks but we were done in 15 minutes - small talk included!" alone.
First frame and last frame, as a pair, at the same weight: beat 1 "Identity journeys for customers and AI agents" over the page's flow map with only Start lit; beat 10 "Ready for liftoff?" at the same size and place over the same map with the path lit to End and the output "session token" shown.

Tempo check: grounds dark, dark, light, light, light, tint, light, dark, dark, dark — three ground changes (old page had three). Density open/dense/open/open/dense/open/dense/silent/dense/open — no two dense neighbours. Heights vary 0.5 to 1.6, growing towards the peak.

### Space

First-screen studies made (three arrangements), and the one chosen: `studies/study-1` (headline upper left, the page's flow map across the bottom), `study-2` (map vertical on the right), `study-3` (map along the top, headline low right). Squints compared in `studies/studies-compare.png`. Chose 1: one figure (the headline), one emptiness (upper right, bounded by the map below; consolidation 0.46 in the study, 0.34 in the build). Study 2 split the screen into two figures; study 3 put the map where the eye lands first and pushed the headline into the bottom right.
Grid: 12 columns in 1312 px; lines at 64 (gutter: headline, block left edges, captions), at the block's right edge / text column (~664 / 760), and at the right half (~760: figures, method block, code). Blocks alternate sides so the wire crosses the page.
Distance tiers (inside a unit / between units / between sections): 8 / 32 / 176 px (desktop), 8 / 24 / 88 px (phone). Section gap is 22x the inner gap.
Type stance (one size / two far apart / calm headline) and the sizes: calm headline. 76 (display, opening and ending only), 44 (section heads), 60 (the silent beat's sentence, once), 18 body, 14-15 small. Inter throughout; JetBrains Mono only in the code and the token.
First screen: figure = headline; emptiness = upper right ~35% of the screen, reaching the right edge; order of seeing: headline, the cyan Sign up, the flow map.


### What the visitor is shown

The one picture only this subject could have: the flow itself — the page's own flow map (drawn in code, in the editor's block vocabulary) plus Descope's own renders of its canvas.
Real views of the thing itself, and where each sits: `Magic_link` canvas render (beat 3, before the midpoint, 720 px, true size); `Bot_check` render showing the editor's add-block menu (beat 6); the React SDK call (beat 7, text).
Proof marks kept (logos, badges, faces), as real files: 18 customer marks (beat 2), marks beside each of nine quotations (beat 9), six G2 badges (beat 9). No portraits existed on the old page.
Medium and line: flat HTML/SVG blocks, 1.5 px borders, 2 px wires, product's four kind colours on squares only.
Palette: ground #0A101A (logo ink) and #F3F6F9; ink; cyan signal; four kind colours.
Crop and frame: real renders uncropped at their own proportion, flat, captioned "Fig."; drawings never imitate the Console's chrome.
Never in them: faces, generated pictures, glow, tilt, invented node names (only node names from the True list or the page's own sections).

No generated pictures: the subject's own material (renders, marks, its block vocabulary) serves the idea better.
