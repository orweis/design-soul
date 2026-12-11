# Keycloak home page (redesign) — fresh-eyes review

Strip frames: 1 hero, 2 dark proof band (CERN / BRZ / Hitachi), 3 "Login is the code you're most afraid of getting wrong" with the before/after table and the ownership line, 4 "From nothing to a working login in three steps" with the Admin Console screenshot, 5 "Everything sign-in needs, already built" four-column feature list, 6 dark close: "Run it now. Write your app instead.", blog row and footer.

## 1. The idea
Cover frame 1 and the rest still says it: *one sign-in in front of every app you own, so you stop writing login code yourself.* That is an argument, not a style. It is put as an order ("Stop writing login code"), shown as a picture (one login screen feeding six apps that all read "signed in"), and handed over as a thing to do (the docker command).

## 2. Reach
At work in: 1 (the hero panel: one login, six apps), 2 ("300,000 users. 13,000 applications. One sign-in." is the idea in numbers), 3 (every app on its own vs every app through Keycloak, the idea as a two-column ledger), 4 (three steps ending "point your app at it"), 6 ("Write your app instead" closes the argument the headline opened).
Liftable: 5. The four-column feature list (Sign-in / Connect what you have / Control / Run it your way) is a good spec sheet but it could sit on any IAM vendor's site unchanged; the "one sign-in, many apps" figure is nowhere in it. The proof stats in the right column of 2 are also generic testimonial furniture.

## 3. Figure
Squint of the first screen: two figures of near-equal weight, the black headline block on the left and the black hero panel on the right, with the black code block as a third dark mass under the headline. The headline wins by a little, but the eye ping-pongs. Later frames:
- 2: one dominant thing (the three-line stat headline).
- 3: one (the headline), though the ownership sentence in teal at the bottom is a strong second.
- 4: two of equal weight (headline and screenshot).
- 5: one (headline), then the four columns are an even field.
- 6: one (the "Run it now" headline), the code box second.

## 4. Emptiness
First screen: the empty space is the band under the hero panel at right (about 150px down to the fold) plus the right of the "Or start on…" line. It is one L-shape, but it is leftover, not chosen; the left column is packed (pill, headline, paragraph, code, button, link) while the right ends early.
Quiet frames: the end of 3 (the ownership sentence with a wide open margin to its right) is the one frame allowed to breathe, and it works.
Gaps that frame nothing: in 3 the right column is blank for about 200px beside the headline before the intro paragraph starts low at its baseline; it reads as a column waiting to load. In 4 the area under the Admin Console screenshot (beside steps 02–03 and the button) is a ~450px empty rectangle.

## 5. Grouping
- Hero: six app tiles each wear a full outlined box; on a dark panel, spacing and the cyan dot would group them without six borders. A single orphan vertical line connects the browser to the tiles and points at nothing in particular.
- 2: hairlines above and below every proof item in the right column, plus a full-width rule before the licence line: rules doing distance's job.
- 3 and 5: every list item has an underline rule; 5 adds vertical column rules and a heavy top rule. Distance alone would hold these lists.
- Unequal equals: in 5, "Sign-in" has five items and "Connect what you have" three, but they get identical columns; "Run it your way" (deployment) is not the same kind of thing as the three product capabilities. In the hero, "Internal API" is not an app a user signs into the way "Wiki" is, yet it gets the same "signed in" tile.
- Worst frame for left edges: 3, with four (headline at 120, the left list, the right list at ~761, and the right intro paragraph at ~847 which does not line up with the right list below it). Frame 2's right column (847) also misses frame 3's right list (761).

## 6. Tempo
It moves. The turn is 3: after the dark proof band, the page goes quiet and makes the case (before / after). The peak is 1 itself; nothing later lands as hard as the hero panel. 4 and 5 are interchangeable in rhythm (big two-line headline left, supporting thing right, then a list), and 5 is where the page sags into an inventory. 6 picks it back up with the dark close. Pattern: dark-light dark light light light dark, with the light middle three too similar.

## 7. The ending
Side by side, 6 answers 1 directly and at the same weight: "Stop writing login code." becomes "Run it now. Write your app instead.", with the same command and the same button. That is a real ending. Weakness: it repeats the hero's command word for word rather than showing what you get after running it (the Docker guide's end state, a signed-in test user), and the blog row and footer under it take some air away.

## 8. Pictures
The thing itself is shown, twice: the real Keycloak login page in a browser (hero) and the real Admin Console realm settings screen (4). Both are genuine product screenshots, which is right for this subject. No illustrations, no generated images, no stickers, so no style clash. No text over busy pictures. The hero animation's six tiles are the only made picture, and they are plain. What is missing: the Account Console (the self-service screen users see) and anything showing the "one login, many apps" flow beyond the tiles. The Admin Console shot is cropped through the "Realm settings are settings that control…" line and the right column is cut, which looks like a crop, not a choice.

## 9. The mark of a person
Yes: the docker command binds to `127.0.0.1:8080` and sets `KC_BOOTSTRAP_ADMIN_USERNAME` with `start-dev`, current to the real 26.x bootstrap variables, and the step copy "A realm is a tenant: its own users, apps and settings." Someone who has run Keycloak wrote those. "Offboarding means hunting accounts app by app" is also a line from experience. The CERN / BRZ / Hitachi FAPI references are specific rather than logo-wall.

## 10. Faults
- Phone header: one row, but it holds only the logo and GitHub. Guides, Docs, Downloads, Case studies, Community and Blog are not reachable from the phone header at all; there is no menu. The old page had a menu button. This is the most serious fault.
- Phone first screen: shows what the page is about (headline and paragraph), but the hero panel with the login picture is pushed far below; the phone never sees the idea's picture on first screen.
- Footer: "Unofficial design concept. Not affiliated with Keycloak or the Cloud Native Computing Foundation." is the maker's note, not for a visitor.
- Hero: the "Copy command" pill and the "Start it locally · needs Docker" label are tiny next to the 18px command; "Replay" link floats unanchored top-right of the panel.
- Admin Console screenshot: text clipped at the right edge ("roles, and g").
- Frame 2: the second stat line "13,000 applications." in grey reads as disabled rather than as emphasis.
- No broken or colliding elements on desktop.

## 11. Seen before
Yes. Warm off-white ground, very heavy tight grotesk headlines, a mono eyebrow in tracked caps, a dark code card with "Copy" button, alternating dark bands, a four-column spec grid with hairlines: this is the 2024–26 developer-tool landing template (Vercel/Linear/Resend/Supabase lineage). The hero panel with tiles lighting up "signed in" is the one move that is this product's own.

## 12. Against the old page
The old page had: the big Keycloak mark as hero (instant brand recognition), the news strip at the top, separate pictures for identity brokering (social buttons), user federation (LDAP/AD/database diagram), the Account Console screenshot, the protocol certification badges (OpenID Certified, OAuth 2, SAML), the GitHub star count, a working phone menu, and a CNCF logo at the end. The redesign dropped the Account Console screenshot, the federation and brokering diagrams, and the OpenID Certified badge (a real credential, now just a mono line "Speaks OpenID Connect · OAuth 2.0 · SAML 2.0").
A regular visitor would know where they are: same logo, same nav, same blog headlines, same login screenshot. The new page is the one where somebody cared and had an argument; the old one is a feature brochure. Tomorrow I would remember "Stop writing login code" and the six tiles signing in; I would remember the old one only for its polygon gradient.

## Three changes, in order of effect
1. **Put the phone navigation back**: add a menu button to the phone header that opens Guides, Docs, Downloads, Case studies, Community, Blog, and move the "Sign in once" panel up so the phone's first scroll shows the login-to-six-apps picture right after the headline, before the code block.
2. **Turn frame 5 into the motif**: redraw the four-column feature list as the hero panel's figure, one Keycloak sign-in with the capabilities grouped around it (sign-in methods on the way in; LDAP/AD, OIDC/SAML brokers and custom user stores feeding it; Admin and Account Console controlling it), using the old page's real Account Console screenshot and the old federation diagram's sources, and drop the column rules. Put the OpenID Certified badge (a real certification the old page showed) next to the protocols line.
3. **Fix the empty columns and edges in 3 and 4**: in 3 lift the intro paragraph to sit beside the top of the headline and align it and the "every app through Keycloak" list on one right edge (same x as frame 2's right column); in 4 fill the hole under the Admin Console screenshot with the step-3 result (the Account Console screenshot or the client settings page) so each step has a picture, or end the section at the screenshot's bottom. Delete the "Unofficial design concept" footer line while there.

## One thing to protect
The hero's "Sign in once" panel: the real login screen feeding six apps that each turn "signed in", with the sentence "Sign out once and you are signed out of all of them." It is the idea drawn, and it is the only thing on the page nobody else's site has.

## One word
**composed** (just; the middle sags toward stack at frame 5)

## Scores
| | |
|---|---|
| Idea | 8 |
| Reach of the idea | 6 |
| Use of empty space | 6 |
| Grouping | 6 |
| Tempo | 6 |
| Ending | 7 |
| Pictures | 6 |
| Finish | 6 |
| **Overall** | **7** |

## Old vs new
New is **better** than the old page (not much better: it lost the phone menu, the Account Console and federation pictures and the certification badge, but it gained an argument, a real first step and an ending).
