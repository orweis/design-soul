# Keycloak home page (redesign): final review

The strip has seven frames. Frame 1 is the hero and news bar. Frame 2 is "Sign in once" and its three-app diagram. Frame 3 is the identity-provider and federation hub with its three-column caption row. Frame 4 is the account console on a grey band and the admin console sentence. Frame 5 is the admin screenshot and the menu tree. Frame 6 is "Now run it at your own address" with the docker card. Frame 7 is the footer.

## 1. The idea
Keycloak is shown as a server at an address you run: every section is pinned to a real URL pill (`localhost:8080/realms/...`, `/admin/`, `/account`), and the page goes from the sign-in page your apps send users to, out to the apps and providers wired to it, and ends at the command that puts it at your own address. This is an idea, not a style.

## 2. Reach
The idea is at work in frames 1, 2, 3, 4, 5 and 6. Frame 2's diagram routes `shop/wiki/billing.example.com` to `sso.example.com/realms/myrealm`. Frame 3 is a hub on the same realm URL. In frame 4 the account console sits at `/realms/myrealm/account`. In frame 5 the admin menu becomes a tree rooted at `/admin/`. In frame 6, `docker run` lands on `localhost:8080 /admin/`. Three things could be lifted onto any site unchanged: the three-column caption row in frame 3, the protocol badge cluster, and the footer in frame 7.

## 3. Figure
Squint, first screen: the dark browser window holding the white sign-in card is the one figure. The black headline is close behind and nearly matches its weight, and the dark news bar adds a third heavy band at the bottom. Still, one thing wins.
- Frame 2: one figure (the converging-lines diagram). It is light, though, and the bold heading on the left fights it evenly.
- Frame 3: none. The hub is thin cyan lines spread across 1,300px with an empty centre. Below it are three paragraphs and a badge cluster of equal weight.
- Frame 4: one (the account-console screenshot on the grey band).
- Frame 5: two of equal weight. The admin screenshot top right and the tree/table below compete, and a heading is wedged between them.
- Frame 6: one (the docker card on the polygon field).
- Frame 7: none, which is fine for a footer.

## 4. Emptiness
First screen: the empty space is one clean shape, the white column left of the polygon panel, above and below the text block. The text sits low-middle, so the top-left emptiness is large but reads as intended.
- Frame 4 is allowed to be quiet: the grey band with one screenshot and one paragraph.
- There is a gap that frames nothing in frames 2–3. "Users bring the accounts they already have." sits alone at left with the whole right half empty. Then the two diagram labels ("Identity brokering and social login" at x≈150, "User federation" at x≈990) float at different heights, and the hub's middle is ~500px of blank between the two fans. This reads as a diagram still loading.
- There is a second, smaller one in frame 5/6: ~250px of white between the end of the feature table and the ending section, with a lone `/admin/` pill sitting at the bottom left.

## 5. Grouping
- Frame 4 uses a grey band to fence off the account console where distance would do. It is the only banded section, so the account console looks more important than the admin console, which it isn't.
- In frame 3 the three-column caption row ("Identity brokering…", "User federation…", badges) repeats the labels the diagram already carries. It is a row of three equals that are not equals: two explanations and a logo pile.
- In frame 5 the table rows are true equals and well made (menu path → feature → what you set). The tree pills on the left are a good use of a rule.
- Worst frame for left edges is frame 3: 72 (caption paragraphs), ~150 (diagram label), ~215–280 (ragged right-aligned provider pills), 528 (middle column), 985 (badges and the right label). That makes five.

## 6. Tempo
The strip moves. The turn is frame 2, where the hero's single sign-in page becomes a network of apps. The peak is frame 5, the admin menu drawn as a tree with what each item does. This is the most particular thing on the page. Frame 6 is a strong release. The slack run is frames 3–4–5: three sections in a row that each open with a URL pill plus heading plus screenshot or diagram. Frame 4's heading is a light-weight sentence ("Through the admin console, administrators centrally manage…") while every other heading is heavy bold, so the beat stutters just before the peak.

## 7. The ending
Side by side, frame 6 answers frame 1 directly and at the same weight. Frame 1 is "Your apps send their users here" next to a browser at `localhost:8080`. Frame 6 is "Now run it at your own address" with the polygon field and a card that ends at `localhost:8080 /admin/`, plus the same two buttons. The split layout mirrors the hero. This is a real answer, not a note above the footer. It is weakened by the grey small-print capabilities paragraph ("lightweight, fast and scalable; clustering…") and the broken stars badge under the buttons.

## 8. Pictures
The thing itself is shown three times: the real sign-in page, the account console's Device activity, and the admin console's Realm settings. These are genuine product screens, cropped with care. The made pictures (the converging-line diagrams and the menu tree) are all by one hand: hairline cyan curves and rounded pills, the same pill as the URL motif. Each shows something particular (three named apps, named providers, named menu items), not a sticker. Text on busy pictures: the caption pill on the hero's polygon art and the docker card on the polygon field. Both sit on white backing, so they read. The protocol badges in frame 3 (OpenID, SAML, OAuth 2) are a second, foreign style: bitmap logos with orange and blue fills, next to hairline diagrams. There are no generated-image faults.

## 9. The mark of a person
"Realm settings for the master realm. A realm is Keycloak's word for a tenant." Also the real endpoint `/realms/master/protocol/openid-connect/auth` in the hero pill, and "Then open localhost:8080/admin/ and sign in as admin. A new realm starts with no users." Only someone who has installed Keycloak writes those lines. The frame 5 tree mapping features to actual menu paths ("Authentication › Policies", "Realm settings › Themes") is the same hand.

## 10. Faults
- Frame 6: the GitHub Stars badge under the buttons is a raster image stretched horizontally. Its letterforms are smeared and wide, clearly distorted. It is the worst finish fault on the page. The header already has a crisp stars button. This one should match or go.
- Frame 3: the provider pills on the left fan are right-aligned against the lines, so their left edges are ragged (Google/GitHub at ~282, OpenID Connect at ~213, Kerberos at ~270). This reads as unaligned rather than as a deliberate fan.
- Frame 5: the admin screenshot is cropped off at the right edge of the card ("roles, and g…", the tab row). This is acceptable as a crop, but the HTML Display name field shows raw `<div class="kc-logo-text">` markup, which reads as noise in a marketing view.
- Frame 4/5: the light-weight sentence heading is inconsistent with every other heading.
- Phone: the header is one row (logo + Menu), and Menu reaches the links. The first screen shows the URL pill, the headline, the lede and both buttons, so the page is clear. The product screenshot starts just below the fold. On the phone the URL pill is truncated to `/realms/master/…/auth`, which is fine.
- The footer line "Unofficial design concept. Not affiliated with Keycloak or the Cloud Native Computing Foundation." is the maker's note, not something written for a Keycloak visitor. It is understandable for a concept, but it is not page copy.
- "as of 10 Dec 2026" under the stars badge is honest but reads as a maker's footnote.

## 11. Seen before
The split hero (left headline + two buttons, right a product screenshot in a browser chrome on a colour field) is the standard dev-tool hero of the last five years, from Vercel, Supabase and Clerk. The heavy grotesque headline in sentence case with a full stop ("Your apps send their users here.") is this year's voice. The URL-pill-as-section-label motif and the menu-tree-as-feature-list are less common and belong to this page. The polygon art is inherited from Keycloak itself, which keeps it from looking like a template.

## 12. Against the old page
Lost:
- The big hexagon logo mark in the hero, the strongest brand image the old page had.
- The explicit "Authorization Services" paragraph, though it survives as one table row.
- The 12-item capability grid (Clustering, High Performance, Adapters, Extensible). This is now one grey paragraph in the ending, and the old page gave those claims more presence.

Would a regular visitor know where they are? Yes. The polygon field, the news bar with the same three items, the nav, the stars count and the same screenshots all carry over.

The new page looks more like one person cared about it. The old one is a template stack of title/paragraph/picture rows separated by rules, ending in an icon grid. The new page is also the one I'd remember tomorrow, for "Your apps send their users here." and the admin menu drawn as a tree.

## Three changes, in order of effect
1. **Close the dead field in frames 2–3.**
   - Set "Users bring the accounts they already have." in the left column beside the hub, as "Sign in once" is set beside its diagram.
   - Tighten the hub so the two fans sit close to the realm pill.
   - Put the two side labels on the same baseline above each fan.
   - Delete the three-column caption row that repeats the diagram, folding its one extra fact ("implement your own provider") into the existing "Relational database › your own provider" pill.
   - Redraw the protocol badges as plain pills (OpenID Connect · OAuth 2.0 · SAML 2.0) in the diagram's hand, or drop them.
2. **Make frames 4–5 one admin section.**
   - Remove the light-weight "Through the admin console…" sentence and its separate `/admin/` pill.
   - Run the feature tree directly out of the admin screenshot, so the screenshot is the tree's root, under the single bold heading "Every feature has a place in the console."
   - Drop the grey band on the account console so the two consoles sit on equal footing.
3. **Finish the ending.**
   - Replace the stretched GitHub Stars image under the buttons with the crisp stars button from the header, and remove the "as of" footnote.
   - Turn the grey capabilities paragraph into a short labelled line inside the docker card ("Then: clustering, adapters, custom providers — in the guides").
   - Remove the stray `/admin/` pill floating above the section, so the ending opens on its headline.

## One thing to protect
The hero's real Keycloak sign-in page in a browser at `localhost:8080/realms/master/protocol/openid-connect/auth`, captioned "Keycloak's own sign-in page, served by the server you run". Keep the URL-pill motif that grows out of it through the page.

## One word
**composed** (narrowly: idea and sequence are there; the space in frames 2–3 is not yet).

## Scores
| | Score |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 7 |
| Use of empty space | 5 |
| Grouping | 6 |
| Tempo | 6 |
| Ending | 8 |
| Pictures | 7 |
| Finish | 5 |
| **Overall** | **7** |

**Old vs new:** the new page is **better** than the old one. It has a real idea carried down the page and an ending that answers the hero. It is held back from "much better" by the dead field in frames 2–3, the split admin section and the stretched badge.
