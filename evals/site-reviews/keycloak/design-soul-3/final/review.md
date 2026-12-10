# Keycloak home page (redesign): fresh-eyes review

Strip frames are numbered 1–8 (full page 7233 px, about 900 px a frame). The old page's strip has 4 frames.

## 1. The idea
The page follows one sign-in from start to finish. Your application sends the user to a single Keycloak URL. They sign in once, that session reaches every client in the realm, and one logout ends all of them. The realm paths set in monospace are the thread that runs through it. This is an idea, not just a style.

## 2. Reach
The idea is visibly at work in frames 2 (the struck-through "login forms, authenticating users, storing users" under the `client_id=myclient` URL), 3 (the sign-in page shown with its `/realms/master/protocol/openid-connect/auth` path), 5 (one "signed in" line fanning out to myclient, account-console, your next application and a service it calls), 7 (the logout endpoint above the same four clients, now struck through) and 1 (the "your application → localhost:8080/…/auth" line).
Some content could sit on any other site unchanged. In frame 3, the right-hand feature list (Social login, Identity brokering, LDAP, Password policies, Themes) is generic, though it has console-path eyebrows. In frame 6, the console text is old copy beside screenshots. In frame 8, the five-row definition list (Standard Protocols, Adapters, Clustering, High Performance, Extensible) is pure leftover.

## 3. Figure
In the squint, the figure is the hexagon logo on the right, with the bold headline a close second. They compete a little, but the logo wins.
- Frame 2: one thing, the struck-through list.
- Frame 3: two of equal weight, the sign-in screenshot and the heading-plus-list column.
- Frame 4: no figure. It is the tail of the dark band, a gap, then the "Login once" heading starting at the bottom.
- Frame 5: one thing, the fan. This is the strongest frame.
- Frame 6: two things, the console text and the admin screenshot, then the account screenshot hanging alone.
- Frame 7: one thing, "Logout once."
- Frame 8: several of equal weight: the definition list, the docker block, the buttons and the footer.

## 4. Emptiness
On the first screen, the empty space is the band between the buttons and the news bar, plus the polygon field. It works as one shape, but the polygons keep it from ever being quiet. Frame 2 is allowed to be quiet, and it works.
There are gaps that frame nothing:
- In frame 2, the whole left half (x 0–630) is blank while the text hangs right. It reads as a missing column.
- In frame 4, about 200 px of dark band sits empty under the "Based on standard protocols" line, then another about 200 px of light before "Login once".
- In frame 6, under Fig. 3, there is an empty left column and a further about 250 px of nothing before the logout band.
The frame 4 and frame 6 gaps read as sections that failed to load.

## 5. Grouping
- **Rules doing distance's work:** a hairline rule sits above every mono eyebrow, about a dozen times down the page. Distance alone would group these. In frame 3, five more rules separate the feature rows. In frame 7, four rules separate the struck client names. The dark band in frames 3–4 is a box doing grouping that the heading already does.
- **Rows that are not really equals:**
  - In frame 3, Identity brokering and User Federation are major capabilities, while "Themes" and "Password policies" are settings, yet all get the same row.
  - In frame 8, "High Performance: Lightweight, fast and scalable" is filler, set level with Standard Protocols.
- **Left edges:** the worst frame is 5/6, with five: 0 (the fan's line), 72 (labels and console text), 632 (body text), 704 (figures and captions) and 1080 (fan labels). Frame 4 has three (858, 72, 632).

## 6. Tempo
The strip moves.
- **The turn:** frame 2, a quiet typographic beat after the loud hero.
- **The peak:** frame 5, the fan.
- **The answer:** frame 7, logout on the hero's polygons.
- **The near-interchangeable pair:** frames 3 and 6. Both are a product screenshot beside a column of text and lists.
- **The dip:** frame 4 is a dead transition.

## 7. The ending
Set frames 1 and 7–8 side by side and the last answers the first. The same polygon field returns, now under "Logout once." The struck list of the same clients closes the loop the fan opened. The hero's Get Started/Download becomes a real `docker run` command with "Start it on Docker". The ending carries the same weight as the opening, not a small note above the footer. It is weakened by the five-row definition list wedged between the logout and the command.

## 8. Pictures
- **The thing itself:** the product is shown three times as real screenshots: the sign-in page, the admin console and the account console's Device activity.
- **Made pictures:** the one made picture, the fan, is by the same hand as the rules and mono labels. It shows something particular (one session, four named clients) and is not a sticker.
- **Sticker:** the giant hexagon logo in the hero is a brand sticker.
- **Text on busy pictures:** in frame 1, the "your application →" mono line sits on pink polygons at small size and low contrast. In frame 7, the struck client names (small, grey, struck) sit on polygons and are hard to read.
- **Generated-image faults:** none.

## 9. The mark of a person
The logout endpoint `/realms/myrealm/protocol/openid-connect/logout` sits above a struck-through list of exactly the four clients the fan signed in. Only someone who understands single sign-out would draw that echo. The figure captions naming the real console paths ("Realm settings › Themes", "Account security › Signing in") are the same mark.

## 10. Faults
- **Docker command:** the line breaks inside a flag ("…=admin -" / "e KC_BOOTSTRAP_ADMIN_PASSWORD…"), so it reads as broken.
- **Maker's notes:** several captions read as notes to self, not text for a visitor:
  - Fig. 1: "State: not signed in. Realm: master, as captured; your applications use a realm of their own…"
  - Under the command: "→ localhost:8080. Version 26.8.2, read 10 Dec 2026"
  - In the footer: "GitHub star count (38.3k) and version 26.8.2 read on 10 Dec 2026."
- **Duplicated copy:** the hero subtitle "No need to deal with storing users or authenticating users" is repeated immediately by frame 2's struck list.
- **Phone:** the header is two rows (logo + GitHub, then the nav), not one. Every main link is visible and reachable. The first screen does say what the page is.

## 11. Seen before
- **Typeface:** Red Hat Display, kept from the old page.
- **Layout:** mono eyebrow-over-hairline captions, big bold sans heads and a dark product band. This is the current technical-editorial template seen on many developer-tool sites (Vercel/Linear-adjacent).
- **Big move:** the large struck-through list is a familiar landing-page move.
- **What is its own:** the fan and the logout echo.

## 12. Against the old page
**What the new page lost:**
- the protocol marks (OpenID Certified, OAuth 2, SAML)
- the small brokering and federation diagrams (OpenID Connect / SAML / Kerberos, AD / LDAP / relational database)
- Authorization Services as its own heading (now one sentence inside the console section)
- the scannable 12-item feature grid, which survives only as five leftover rows

**Would a regular visitor know where they are?** Yes. The hero is almost identical, with the same polygons, logo, headline and news bar.

**Which looks cared about, and which would I remember?** The new page looks like one person cared about it, and it is the one I would remember tomorrow, for the fan and the struck logout list. The old page is a Bootstrap stack of heading-text-image rows.

## Three changes, in order of effect
1. **Close the dead gaps in frames 4 and 6.** End the dark band directly after the protocols line and pull "Login once to multiple applications" up to meet it. Set Fig. 3 (account console) beside the account-console paragraph at x 72, not hanging alone at x 704 with an empty column and a 250 px gap below it.
2. **Make frame 2 span the page.** Start the struck list at the main left edge (x 72) and set it wide enough to fill the frame. Then cut the hero subtitle's second sentence, so the list is the first time the visitor hears "no login forms, no storing users". The turn should be a full-width statement, not a right-hand column beside nothing.
3. **Rewrite the provenance captions as visitor captions, and fix the command.**
   - Fig. 1 should read something like "The sign-in page every app in the realm sends users to."
   - Drop the "read 10 Dec 2026" lines from the command caption and the footer.
   - Break the `docker run` command one flag per line with trailing backslashes, so no flag is split.
   - Fold the five-row definition list into the frame 3 list, or remove it, so nothing stands between "Logout once" and the command.

## One thing to protect
The fan in frame 5 and its answer in frame 7: one "signed in" line reaching four named clients, then the logout endpoint above those same four clients struck through.

## One word
**composed**

## Scores
| | |
|---|---|
| Idea | 7 |
| Reach of the idea | 7 |
| Use of empty space | 5 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 7 |
| Pictures | 7 |
| Finish | 6 |
| Overall | 7 |

**Old versus new:** the new page is **much better**.
