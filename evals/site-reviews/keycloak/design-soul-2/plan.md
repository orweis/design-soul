# Plan: Keycloak home page, round 2

Builder: Hallmark 2.0.0, custom route (`direction.md`), headless: the user's agreement to a bespoke page is the commission itself. Stage 4 of Design Soul is Hallmark's divergence step; nothing is dealt. Copy stamped `copy: verbatim` (the owner's text is kept as found; the copy gates report as notes).

## Storyboard

| # | Question the reader has now | Answer | Evidence shown | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | What is this? | Open Source Identity and Access Management, from a project with a world of its own | the faceted country, the mark on its horizon, the owner's headline and sentence, Get Started, Download | full-bleed scene, type in the sky | loud | the dark band at the foot of the land |
| 2 | Is it alive? | Yes: dated news, led by an end-of-life notice | three news items with dates | dark strip, three columns | quiet | "Single-Sign On" |
| 3 | What does it actually do? | Users authenticate with Keycloak rather than individual applications | the real sign-in page at localhost:8080 on the product's dark facets, large; the owner's two SSO paragraphs; the docker command that starts it, with Copy | dark facet ground, one large picture, text beneath in two columns | loud | "my users have Google accounts and an LDAP" |
| 4 | Can it use the logins people already have? | Identity Brokering and Social Login | the site's brokering diagram; the owner's two paragraphs | paper, text left, diagram right (offset, not the hero split: section-level, diagram bleeds) | medium | the existing directory |
| 5 | And my LDAP or Active Directory? | User Federation | the federation diagram; owner's paragraph | paper, mirrored: diagram left, text right | medium | who runs it |
| 6 | Who manages it? | Admin Console, and the Account Management Console for users | both real screenshots, overlapped at large size; owner's paragraphs in two columns beneath | tinted well, two pictures | loud | standards |
| 7 | Does it speak the protocols my apps use? | Standard Protocols; Authorization Services | the protocols diagram (OpenID Certified, SAML, OAuth 2 marks); the owner's two paragraphs | paper, statement-sized sentence left, diagram right; authorization paragraph below | medium | the full list |
| 8 | What else is in it? | The twelve features | twelve titles with their lines | a two- or three-column list, no icons, hairlines | quiet | how to start |
| 9 | How do I start? | Start Keycloak: the five routes, Download 26.8.2 | the real banner.svg at full colour as the ground; route links; CNCF line and logo | the facet field returns at full strength, a white sheet of links on it | loud | footer |
| 10 | (footer) | legal | the owner's legal text verbatim | ink band | quiet | |

Ending: row 9 returns to the idea: the subject's own facet art, unextended, at full colour, carrying the routes in.

## Copy

All headings and body are the owner's, verbatim from `before/before-text.txt`, except:

| Where | Text | Source |
| --- | --- | --- |
| H1 | "Open Source" / "Identity and Access Management" | owner, verbatim (round 1 had dropped "Open Source") |
| Hero sentence | "Add authentication to applications and secure services with minimum effort." | owner, verbatim; the second sentence ("No need to deal with storing users or authenticating users.") moves to open row 3 as its lead line, verbatim |
| Row 3 small head under the shot | "Start Keycloak on Docker" + the command | Docker guide, verbatim; link to the guide |
| Row 3 caption | "This command starts Keycloak exposed on the local port 8080 and creates an initial admin user with the username admin and password admin." | Docker guide, verbatim |
| Row 8 heading | "Features" | new (one word; the owner's grid had no heading) |
| Row 9 heading | "Start Keycloak" | new, from the guides' own vocabulary ("Start Keycloak" is the step name in every getting-started guide) |
| Row 9 route labels | OpenJDK, Docker, Podman, Kubernetes, OpenShift | Guides page, verbatim |
| Row 9 download line | "Download Keycloak 26.8.2" | the Downloads page's version |
| 404 | "This page is not here. The guides and docs are." | new, hypothesis, listed |
| Copy button | "Copy" / "Copied" (only after the clipboard call succeeds) | new, functional |

Headings read alone, in order: Open Source Identity and Access Management · News · Single-Sign On · Identity Brokering and Social Login · User Federation · Admin Console · Account Management Console · Standard Protocols · Authorization Services · Features · Start Keycloak. They are the owner's own story.

## Images

| Image | Source | Where |
| --- | --- | --- |
| `land-wide.webp`, `land-tall.webp` | generated (`genimage.py`), illustrative, the banner's style extended into a landscape; owner approval needed | hero (wide at ≥ 700 px, tall below), 404 |
| `icon.svg` | keycloak.org, as supplied | hero monument |
| `logo.svg`, `favicon.svg` | keycloak.org | nav, tab |
| `banner.svg` (cleaned to one path per facet, geometry and colours unchanged) | keycloak.org | close (full colour); row 3 ground (greyscale filter, matching the product's sign-in ground) |
| `screen-login.png`, `screen-admin.png`, `screen-account.png` | keycloak.org | rows 3, 6 |
| `dia-identity-brokering.png`, `dia-user-fed.png`, `dia-protocols.png` | keycloak.org | rows 4, 5, 7 |
| `cncf_logo.png`, `stars-large.svg` | keycloak.org | row 9, nav |

**Fallback with the owner's own art:** `<html class="own-art">` swaps the hero picture for `banner.svg` (cover, same scrim). Rendered and checked at stage 7.

## States and ordinary places

- Copy button: idle, hover, focus, active, success ("Copied", only on resolved clipboard promise), failure (selects the command text and says "Press Ctrl+C to copy"). No JS: the button is hidden and the command stays selectable.
- 404 (`404.html`): the faceted country, the mark, the error line, links to Guides and Docs.
- Favicon: the supplied favicon. Share card: none exists (absent, listed).
- Missing hero image: the land's own average colour as the background colour, so the headline keeps its contrast.

## Motion

One: the mark rises 24 px out of the horizon and fades in on load, 900 ms ease-out, once. `prefers-reduced-motion`: none. Content is visible without script (the motion is CSS-only from a visible end state via a keyframe).
