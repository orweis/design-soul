# Character ledger: Apache Casbin (round 2)

Written at stage 3, after rereading round 1's equity audit (`../design-soul/field.md`) and looking again at `../before/before-desktop-fold.png` and the full page. Lead's reading, self-review.

Round 1 kept the discrete assets (the mark, `#443d80`, the lockup, the logos) and lost the character. Its page was pale lavender with a split. The reviewer's word was "less presence than the purple original". This ledger is meant to stop that happening again.

## The signature

What makes the current home page feel like somebody's, rather than a Docusaurus default:

### 1. The purple night (texture and temperature)
The hero is a real picture, not a flat colour: `/img/background.png`, a dark "plexus" field of violet facets and fine node-and-line constellations, under the overlay `linear-gradient(135deg, #443d80cc, #6450a0bf)` (read from the site's CSS). Measured on the capture it sits around rgb(56,48,103) to rgb(74,59,123): a saturated, slightly smoky violet. It fills the whole first screen edge to edge, nav excepted. Nothing in the cohort has this colour at this size (Permit is a painted photo, OpenFGA near-black and green, Keycloak coral, Okta navy).
- **Verdict: amplify.** The violet fills the first screen again, more saturated than round 1 and more deliberate than the original. The plexus is extended, not dropped: a new, sharper field of facets and connected nodes is generated in the same style (`genimage.py`), at a resolution that can be shown large, and composed so its nodes sit where the model's sections are. The original `background.png` remains the fallback in the same slot.
- **Shows in:** the hero ground (full bleed at 1440 and 390), the editor section ground, the footer seam, the 404.

### 2. The blank that keeps filling (temperature: eager, plural)
Two of the page's headings are unfinished sentences that the page completes for you: "Open-source authorization for ___", where the blank types through *applications, clouds, web apps, AI gateway, MCP* with a hand-drawn wavy underline (from the site's JS), and "Use Apache Casbin with ___", which fills with a language name as you hover one of 17 marks. It is a little homemade and very keen. It is also true to the project: one library, many places, many languages.
- **Verdict: amplify.** The rotating word stays in the headline with its wavy underline, set larger, and the hover sentence becomes a working switch: the 9 languages whose enforcer line is published on Get Started each show their real one-line `NewEnforcer(...)` call, and every one of them points at the same two files.
- **Shows in:** hero headline; the "Use Apache Casbin with" section; the wavy underline reused once as the 404's mark.

### 3. The gopher with the shield (a cast of one)
The mark is a blue Go-style gopher holding a green shield with a tick, as a 200 by 200 raster inside an SVG. It appears only at 32 px in the nav and as the favicon. It is invested in (custom, used on every page) but it is small and cannot be scaled up cleanly, and it may not be redrawn or generated.
- **Verdict: carry.** Same role (nav, favicon, footer), used as captured, never generated. One added appearance at its native resolution (at most 200 px) where the page ends, so it is seen once at a size where its face reads.
- **Shows in:** nav, favicon, the closing section, the 404.

### 4. The flat clip-art figures (a world, weakly)
Six flat illustrations in grey-blue line and pale blue fill: a monitor with a node graph (models), a server cloud (storage), speech bubbles "あ A" (languages), stacked database cylinders (persistence), scales (enforcement), a tree of people and coins (role manager). They are generic stock-style art and belong to no one; they are the only illustration the site has.
- **Verdict: retire, replaced by** the model file drawn as architecture: the four bracketed sections of a real Casbin model, `[request_definition]` `[policy_definition]` `[policy_effect]` `[matchers]`, set as storeys of a structure in the purple night, at a size where each section is a floor and each line is a lintel; a fifth storey, `[role_definition]`, appears when the visitor switches the model from ACL to RBAC. This is the subject's own object at ten times the expected size (character.md, spectacle). It is not a panel. The clip art's subjects (storage, enforcement at scale, role manager) keep their sections and text; their pictures are replaced by the real thing each one names: the adapter and role-manager links, the editor capture.
- **Why this is of equal force:** the clip art made the page friendly but anonymous; the storeys make it unmistakably Casbin's and carry the purple world. A code panel alone would not count (character.md); the file only counts because it is the frame and the structure, staged in the world.

## What is not signature
- The Docusaurus chrome (nav, search with Ctrl K, theme toggle, language menu with 17 locales). Not character, but wiring a returning visitor uses. Round 1 dropped the search, the theme toggle and the language menu. **All three return**, with the real 17 locale links.
- The adopter logo wall. Equity (proof), kept as captured, not character.

## Check against the batch
Round 1's five authorization runs all opened on one decision or model file in a panel. Staging the model as the frame's structure, in the subject's own violet plexus, with a switch that adds a storey, is a move only Casbin can make: no peer has a four-section model file, and none has this violet. The allow/deny answer, the category's convention, is moved lower (the editor capture, section 3) and is not the hero.
