# Keycloak home page, redesign: fresh eyes, round 1

Strip frames: 1 is the hero and news band. 2 is "Sign in once" and the "Users bring the accounts" heading. 3 has the two brokering and federation diagrams and the protocol badges. 4 is device activity and the start of the admin console section. 5 is "Every feature has a place" and the start of the feature list. 6 is the rest of the list and "Now run it". 7 is the closing call to action and the footer.

## 1. The idea
Every section is labelled with an address on your own Keycloak server (`localhost:8080/realms/...`, `/admin/`, `/realms/myrealm/account`). The page reads as a tour of the URLs of a server you run, starting at the sign-in page your apps send users to. This is a real idea and not just a style.

## 2. Reach
- **The idea is at work in frames 1, 2, 4, 5, 6 and 7.** These have the URL pills, the three-apps-to-one-realm diagram, the account console at its address, the console breadcrumb pills (`Authentication › Policies`), and the docker command ending in "Then open localhost:8080/admin/".
- **Frame 3 could be lifted onto any site unchanged.** Two diagrams carried over from the old page (grey Keycloak logo boxes, beam gradients, server icons, a Google+ button), then a row of protocol badges with one sentence beside it.
- **The `keycloak.org /` group in frame 6 only imitates the motif.** Its pills (`/guides`, `/downloads`, `/documentation`) don't belong to the rows beside them ("High performance", "Clustering").

## 3. Figure
- **Squint:** the figure is the dark browser window with its white sign-in card, on the right. The headline is a strong second. That's a clean one-two.
- **Frame 2:** one figure, the curved three-into-one diagram.
- **Frame 3:** none. Two diagrams of equal weight sit side by side, and then the badges.
- **Frame 4:** one, the account console screenshot.
- **Frame 5:** two of equal weight, the console screenshot and the start of the list.
- **Frame 6:** list rows of equal weight, then the "Now run" headline wins at the bottom.
- **Frame 7:** one, the code card.

## 4. Emptiness
- **First screen:** the empty space is the left column above the URL pill (about 130px) and below the buttons (about 130px). It is two scraps, not one shape. The polygon field around the browser on the right is the real space, and it works.
- **Quiet frames:** frame 2 is allowed to be quiet, and it is good.
- **Gaps that frame nothing:**
  - Between the news band and "Sign in once" there is about 200px of blank white with only a tiny italic caption at its foot.
  - To the right of and below the badge row in frame 3 there are about 600 × 250px of empty white before the grey band starts.

  Both read as something that failed to load.

## 5. Grouping
- **Bands doing distance's work:** a white-to-grey band change separates the badges from device activity, and a second grey band runs behind the whole feature list. The admin console screenshot straddles a band edge in frame 5, so the band reads as accidental, not as a container.
- **Rows that aren't equals:**
  - In the `/admin/` group some pills carry two rows ("Clients" covers Standard protocols and Authorization services).
  - Some rows are real sentences ("Define exactly the policies you need, on a client's Authorization tab"). Others are tautologies carried over from the old grid ("Easily enable social login." "Customize password policies." "Customize through code.").
  - In the `keycloak.org` group the pill-to-row pairing is false.
- **Left edges:** frame 3 is the worst, with about seven: 72 (caption), ~85 (server icons), ~120 (logo box), ~510 (social buttons), ~765 (right caption), ~768 (second logo box), and ~1190 to 1260 (cylinders, which are staggered). Frame 4 is close behind: the device-activity screenshot bleeds to x=0 while its caption sits at 72 and the right column at 858.

## 6. Tempo
- **Peak:** frame 1.
- **Turn:** frame 2, where the diagram turns the claim into a picture.
- **Sag:** frame 3.
- **Recovery:** frame 4.
- **Interchangeable:** frames 5 and 6 are one long list in two halves; you could swap their rows without anyone noticing.
- **Second peak:** "Now run it at your own address" at the foot of 6 and in 7.

The shape is right at both ends and soft in the middle.

## 7. The ending
- Frame 7 answers frame 1 at the same weight. It uses the same split, the same polygon field and the same two buttons.
- The headline "Now run it at your own address" closes the loop on "Your apps send their users here", and the code card ends on `localhost:8080/admin/`.
- This is the best-made part of the page after the hero.
- One weak point: the GitHub-stars badge "as of 10 December 2026" sits below the buttons as a small afterthought.

## 8. Pictures
- **The thing itself is shown, and it is real:** the sign-in page, the account console's device activity, and the admin console's realm settings.
- **Not one hand:**
  - Frame 2's pill-and-hairline diagram is drawn in the page's own language.
  - Frame 3's two diagrams are the old site's grey-beam drawings, with a Google+ icon on a dead service.
  - The protocol badges are a third style (stickers).
- **The polygon field:** it is the old hero texture, reused as a backdrop. It is not particular to anything, but it carries the brand across.
- **Text on busy pictures:** none. The caption under the hero browser sits in a white pill.
- **Clipping:** the admin screenshot clips its own text at the right edge ("roles, and g").

## 9. The mark of a person
These details could only come from someone who knows Keycloak:
- "A realm is Keycloak's word for a tenant."
- "A new realm starts with no users."
- The breadcrumb pills that say where each feature lives (`Authentication › Policies`, `Realm settings › Themes`).
- The real authorization endpoint path, and `KC_BOOTSTRAP_ADMIN_USERNAME` in the docker command.

## 10. Faults
- **Feature list:**
  - The `keycloak.org /` group pairs `/guides` with "High performance" and `/downloads` with "Adapters", and the pills mean nothing against their rows.
  - "Authorization services" has no pill of its own.
- **Old copy kept:** "Easily enable social login." "Customize through code."
- **Legacy art:** the Google+ "Sign in with Google" button is an old asset showing a dead brand.
- **Clipping:** the admin screenshot text is cut at the right edge, and its sidebar is cut at "Groups".
- **Edges:** the device-activity screenshot bleeds off the left edge in frame 4. No other element on the page does this, so it reads as a slip, not a decision.
- **The `/guides` and `/downloads` captions under the hero buttons:**
  - At this size they read like the maker's notes on where the links go, not as something written for a visitor.
  - They repeat below the closing buttons.
- **Phone:**
  - The header is one row (logo and Menu).
  - The first screen says what the page is.
  - The URL pill is truncated from the start ("…otocol/openid-connect/auth"), which throws away the `realms/master` part the motif depends on.
  - The sign-in screenshot is pushed fully below the first screen.
- **The 200px dead gap after the news band** (see 4).

## 11. Seen before
- **Layout:** the split hero, with headline left and product screenshot in a browser frame on a gradient field right, is this year's developer-tool hero.
- **Typeface:** Red Hat Display is right for a Red Hat project, but it is the house face and not a choice.
- **Fresh:** the URL-pill-as-section-address motif and the console breadcrumb pills are not common, and they are what keeps the page from being a template.

## 12. Against the old page
- **What was lost:**
  - The old page had the giant hex mark in the hero. A first-time visitor met the brand at poster size.
  - The old page also had brevity: 3,431px against 6,259px. Its 12-item icon grid said in one screen what frames 5 and 6 now take two to say.
- **Would a regular visitor know where they are?** Yes. The nav, the news band, the polygon texture and the logo all survive.
- **Which looks cared for?** The new page clearly looks like one person cared about it. The old page is a stack of identical "Heading / paragraph / picture" rows divided by rules.
- **Which would I remember?** The new one: "Your apps send their users here" next to the actual sign-in page.

## Verdict

### Three changes, in order of effect
1. **Redraw frame 3 in frame 2's hand.**
   - Replace the two grey-beam diagrams and the Google+ buttons with the same pill-and-hairline drawing. Use identity-provider pills (Google, GitHub, a corporate SAML IdP) and directory pills (Active Directory, LDAP, `your own provider`) flowing into one `sso.example.com /realms/myrealm` pill.
   - Label the hairlines with the protocol each one speaks (OpenID Connect, SAML 2.0, Kerberos, LDAP).
   - Drop the stranded badge row; the protocols are then shown where they are used.
   - This uses only facts already on the page.
2. **Cut the feature list (frames 5 to 6) to the `/admin/` group, and give every row its own console address and a sentence that says what you set there.**
   - Give "Authorization services" its own `Clients › Authorization` pill.
   - Rewrite the tautologies the way "on a client's Authorization tab" is written.
   - Delete the `keycloak.org /` group. Move its four claims (high performance, clustering, adapters, extensible) into one line under "Now run it at your own address", where the guides they point to are the next step.
   - This removes the interchangeable run and about one frame of height.
3. **Close the gaps and settle the edges.**
   - Take the 200px dead space after the news band down to the page's normal section gap, and put the italic "three applications in one realm" caption at the diagram's top, not floating above it.
   - Pull the device-activity screenshot back to the 72px edge, like every other picture.
   - On the phone, truncate the hero URL pill from the middle (`localhost:8080/realms/master/…/auth`), not from the start.

### One thing to protect
The hero: "Your apps send their users here." next to the real Keycloak sign-in page at its real `localhost:8080/realms/master/protocol/openid-connect/auth` address. This, and the URL-pill motif it starts, is the page.

### One word
**composed** (only just: the idea, the ending and frame 2 carry it; frames 3, 5 and 6 are still a pile).

## Scores
| | |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 6 |
| Use of empty space | 5 |
| Grouping | 5 |
| Tempo | 6 |
| Ending | 8 |
| Pictures | 6 |
| Finish | 6 |
| Overall | 6.5 |

**Old against new:** the new page is **better** than the old one. It isn't much better yet, because its middle still behaves like the old page's stack and it is nearly twice as long.
