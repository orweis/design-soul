# Keycloak home page, redesign: round 1

Strip frames are numbered 1 to 10 as in `strip.png`. The old page is `before/`.

## Answers

**1. The idea.** With frame 1 covered, the page follows one user's session through one realm: your application hands off to a URL, the sign-in page takes over, one session fans out to every app, and one logout crosses them all off. A thin blue rule with a monospace URL under it is the thread. That is an idea, not just a style.

**2. Reach.** The idea is at work in frame 1 (the `your application → …/openid-connect/auth` line), 2 (login forms, users and storage struck through), 3 (the auth URL becomes "Users authenticate with Keycloak"), 4 (`/realms/myrealm, the sign-in page`), 5 and 6 (the session fan-out), and 9 (the logout URL with the apps struck through). It is partly at work in 7: the `localhost:8080/admin` label is there, but the two screenshots are a plain feature block. Frame 8, the 13-row table, could go on any product site unchanged apart from its third column. Frame 10 is a generic footer.

**3. Figure.** In the squint, the only figure is the three-line headline block on the left. The URL thread disappears, and the right 55% is an even grey wash of polygons with nothing in it. Later frames: 2 has one thing (the struck list). 3 has one weak thing (a single sentence) in a lot of nothing. 4 has two things of equal weight (screenshot and list). 5 and 6 have one thing (the fan-out, which is the strongest frame). 7 has three things of equal weight (text and two screenshots). 8 has none, only a table. 9 has one thing (the headline over the struck list and command).

**4. Emptiness.** The first screen has no real empty space. The right side is filled by the polygon texture, which is busy rather than open, and the only calm area is the cream patch behind the headline. Further down, the quiet is too much and in the wrong places. Under the news bar (end of frame 1 into 2) there are about 250px of blank before "your application". Frame 2's whole left half is empty. Between the struck list and the URL line (frames 2 to 3) about 250px more go by, and after "Users authenticate…" (frame 3) about 300px of nothing comes before the dark band. That reads as a section that failed to load, not as a rest. After the fan-out (frame 6) there are another 300px of dead space. Frame 2 earns its quiet. Frame 3 does not.

**5. Grouping.** In frame 4, a rule over each of the five items repeats what the mono label already does, and two items carry the same label, "Identity providers". In frame 8, every one of the 13 rows has a rule, so the table is ruled like a spreadsheet when the spacing already reads as rows. Its rows are not equals either: "Single-Sign On", "Centralized Management", "Social Login" and the rest restate frames 2 to 7, while "High Performance" and "Extensible" are claims, not places. Left edges: frame 2/3 uses 632 for "Your applications" and 560 for the URL line and sentence, a 72px offset that looks like an error. Frame 5 has 72 (headline), 632 (paragraph) and 1080 (labels). Frame 7 is the worst, with four edges: 72 (text), 704 (Fig. 2), 850 (Fig. 3, indented for no reason) and 1080 (the last fan-out label at the top).

**6. Tempo.** The strip does move: loud (1), quiet white (2–3), dark (4), white with a drawing (5–6), catalogue (7–8), loud again (9), out (10). The turn is frame 4, when the page goes dark and the sign-in page appears. The peak is frames 5–6, the fan-out. Frames 7 and 8 can be swapped: both are "here is everything at once" after the story has already made its point, and together they take two full screens. Frames 2 and 3 are one thought split in two by dead space.

**7. The ending.** Yes, it answers the opening. Frame 9 brings back frame 1's polygon field, its strikethrough mirrors frame 2's, and it ends on the one command that starts it all. "Login once" in frame 5 finds its other half in "Logout once." It is the best-structured part of the page. The answer is too quiet, though. The struck app names are 13px grey mono on a pale polygon and nearly vanish, and the Get Started / Download pair is copied exactly from frame 1 instead of being changed by the journey.

**8. Pictures.** The product screenshots (frames 4 and 7) are real and particular, and their "Fig. n / State:" captions are a good, careful touch. The polygon field is one hand, but it is a texture, not a picture, and it shows nothing. Text sits on it in frames 1 and 9. The hero's mono URL line and the frame 9 struck list are low-contrast on it, and the ghost "Download" button almost disappears into it in frame 1. One factual mismatch: frame 4's label says `/realms/myrealm`, but the screenshot's address bar and its caption both show `/realms/master`. No generated-image faults.

**9. The mark of a person.** Yes, several. The fan-out targets in frame 5–6 ("account-console, the user's own account", "a service it calls, secured by the same realm"). The "where you set it" column in frame 8 (`Realm settings › Themes`, `Clients › Authorization`). The docker command with `KC_BOOTSTRAP_ADMIN_USERNAME` and the "read 10 Dec 2026" version stamp in frame 9. Only someone who has run Keycloak would write these.

**10. Faults.**
- Phone: the nav has no menu button. It spreads across a full row and the GitHub stars take another row, so the header is about 320px tall before the hero starts.
- Phone: the hero URL breaks mid-word (`…/protocol/ope` / `nid-connect/auth`), and the arrow sits alone on its own line.
- Phone: the URL line's blue rule sits above "your application" on desktop and below it on the phone.
- Desktop: the nav's "(10 Dec 2026)" after the star count is a tic and crowds the bar.
- "Single-Sign On" is hyphenated wrongly in frame 8.
- The fourth fan-out curve runs off the bottom of frame 6, and its label lands alone at the top of frame 7.
- The `/realms/myrealm` and `master` mismatch noted in 8.

**11. Against the old page.** The redesign lost four things. The big hexagon mark, the only bold figure the old first screen had, which made the brand obvious. The protocol trust badges (OpenID Certified, SAML, OAuth 2). The social-login button vignette that showed brokering at a glance. The authorization-services paragraph, which is now a table row. A regular visitor would know where they are: the same polygon field, headline, buttons and news bar survive. The new page looks far more like one person cared about it. It has a story, real captions and real paths, where the old one was a template stack of ruled sections plus an icon grid. The fan-out and the struck-through lists are what you would remember tomorrow. From the old page, you would remember only the logo.

## Three changes, in order of effect

1. **Give the first screen a figure on the right.** Put frame 4's sign-in page there, large, in its browser frame with the `…/openid-connect/auth` address, and end the hero's blue URL rule at that address bar so the thread visibly starts in frame 1. Cut the polygon's saturation behind it so the screenshot carries the squint. Then drop the sign-in screenshot from frame 4 and let its list use the full width.
2. **Merge frames 7 and 8 into one screen and cut the table.** Hang the "where you set it" paths as captions on the two console screenshots, and drop every table row that repeats frames 2–7. Move the five "server and your code" rows (protocols, adapters, clustering, performance, extensible) into a short list just above the docker command in frame 9. Fix Fig. 3's indent to the 704 edge.
3. **Close the gaps in frames 1–3 and put everything on one edge.** Pull "Your applications don't have to deal with" up to about 120px below the news bar, and put the URL line and "Users authenticate…" on the same 632 edge directly under "Each application used to keep its own". Frames 2 and 3 become one screen. Cut the 300px after the fan-out to half.

## One thing to protect

The fan-out in frames 5–6: one thick "signed in / myuser in myrealm" bar splitting into four named sessions, answered by the struck-through list at logout in frame 9. That pair is the idea made visible.

## One word

composed

## Scores

| Measure | Score |
|---|---|
| Idea | 7 |
| Reach of the idea down the page | 6 |
| Use of empty space | 4 |
| Grouping | 5 |
| Tempo | 6 |
| Ending | 7 |
| Pictures | 6 |
| Finish | 5 |
| **Overall** | **6** |

## Against the old page

Better. It has a real idea and sequence where the old page had a stack. It loses points for the empty first screen, the dead space in frames 2–3, the catalogue middle and the phone header.
