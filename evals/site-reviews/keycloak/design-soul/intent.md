# Intent card: Keycloak home page (unofficial concept)

## The round (stage 4)
Sketches: `directions/A` (The first run: demonstrate), `directions/B` (The front desk: state), `directions/C` (Routes in: invite). Each has `index.html`, `[A|B|C]-desktop-fold.png`, `[A|B|C]-mobile-fold.png`, `note.md`.

**Blind judge (lead in the judge role, self-review: the lead wrote the sketches, so this is not blind).** Cohort list given to myself shuffled: OpenFGA, Keycloak, Cerbos, Okta, Casbin, Permit.io, OPA.
- A: an open-source login server for developers; mistaken for: nobody in the list shows a sign-in page (closest OpenFGA for the docker line). Eye lands on the condensed headline, then the sign-in window; right order. Remember: the dark command rule under a real login page. Habit: the split hero (text left, picture right) is the commonest shape; the headline overflowed its column at 1440 ("authenticatio").
- B: an SSO product, generic; could be Okta's campaign page. Eye: "Login once". Remember: the narrow/wide type. Habit: poster headline on pale ground; no product.
- C: an open-source tool's getting-started page; could be OpenFGA or Casbin (Casbin also invites with an editor on a colour field). Eye: the white headline on the facets, then the tabs. Remember: the facet field. Habit: tabbed install snippet is a dev-tool convention; contrast on the facets is weak.
- Current site (fourth option): a category label over facets with a giant logo; product four screens down. Recognisable but undecided.
- Ranking on "which would a design lead fight for": **A**, then C, then B. A made safer would lose the screenshot to an abstract graphic and become the baseline.

**Lead's own look, in order.** Thumbnail: A and C have shapes; B is a word. At 390: A holds (headline, actions, the login window, the command); C's command wraps into an unreadable block; B leaves a dead band. Headline aloud: A "Add authentication to applications" is flat; B could be Okta's; C is generic. Remove the subject's material: A loses a fact (the actual page and command), B loses nothing, C loses the commands. Next screen obvious: A.

**Chosen: A, The first run.** Changes on the way to the build: the headline becomes the subject's own sentence cut to four words, "Users authenticate with Keycloak", so it carries the stance; the condensed face is sized so the longest word fits.
**Taken from the losers (tested pieces only):** from C, the five real routes to a running Keycloak, moved to the close as a plain table (not tabs). From B, nothing in the hero; its big-type statement survives once, as the section "Login once to multiple applications".
**Given up:** B's poster scale and the narrow/wide family play; C's interactive control in the first frame and the full colour field; the current site's big hex graphic.
**Restraint considered and rejected:** the current first screen does not show the product, and its headline is the category; for a developer audience A beats it.

---

```
Subject · surface · life     Keycloak · public home page · years; news rotates weekly
The idea                     The page your users sign in on is the product: show the command and the sign-in page it starts, first.
For whom, when               A developer or platform engineer about to write another login form for another app.
Kept                         Nav (Guides, Docs, Downloads, Community, Blog) and GitHub stars; Get Started → /guides and
                             Download → /downloads; the dated news strip under the hero; the mark as supplied; the facet banner;
                             the real screenshots; every feature fact; CNCF line and legal text verbatim; all links.
Broken                       The category-label hero over decoration. Replaced by the product's first run: the headline from their
                             own SSO sentence, the captured sign-in page on the facet block, the docker command beneath.
Fixed set                    1. the facet block appears only at the open and the close
                             2. code is only ever real commands from the guides, in mono, on ink
                             3. real captures only, never a drawn interface
                             4. headings are the subject's own words
Device                       The sign-in page as the threshold: large in the hero, on the facets. Small form: the command line on
                             an ink rule with the image tag 26.8.2 lit in cyan; returns in the closing routes table.
Type                         Display: Antonio 700, condensed grotesque, for h1 and h2 only (big, sentence case).
                             Body: Red Hat Text, the face of Keycloak's own login and console screens (as rendered in its
                             screenshots; tier 2 inferred-high). Outlier: Red Hat Mono, for commands only.
Colour                       Paper: near-white tinted cool. Ink: blue-grey from the mark's dark grey. Accent: the mark's cyan,
                             only on ink (the image tag, focus on dark) and as a 4px rule. Links: a deep cyan-blue that passes AA.
                             The facet banner: the site's own red-to-blue, only in two blocks.
Image                        screen-login, screen-admin, screen-account, dia-identity-brokering, dia-user-fed, dia-protocols,
                             cncf_logo, logo: all captured from keycloak.org. No generated images. No library photos.
Motion                       None authored. Hover and focus states only; reduced motion honoured by the base.
Voice                        Plain, never salesy. Practical, never curt. Candid, never alarmist.
                             Welcome (theirs): "Add authentication to applications and secure services with minimum effort."
                             Error (404, hypothesis): "This page is not here. The guides and docs are."
The exception                The close repeats the facet block and the command, once, to end on the first run.
Goes quiet                   The feature index and the footer: plain type on paper, hairlines, no facets, no cyan.
Never                        AI or agents anywhere (headline, sub-line, features). No logo wall or figures band (between hero
                             and features: the news strip sits there instead). No padlock or shield icon (the 12 features carry
                             no icons). No mono outside commands (labels, dates, nav in Red Hat Text). No dark page (paper ground).
Targets                      WCAG 2.2 AA; first screen under 300 KB; 320, 390, 1280x800, 1440, 1920.
Hypotheses                   Visitor is a developer who will run it; the login page is the product's face; the facet banner is
                             equity; Red Hat Text is the product UI's face; the 404 line.
```
