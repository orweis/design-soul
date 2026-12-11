# Keycloak home page (redesign): fresh-eyes review

Frames, as numbered in the strip: 1 hero; 2 news bar and dark Single-Sign On band with the browser login; 3 SSO copy and the Docker command; 4 Identity Brokering diagram; 5 User Federation diagram and Admin Console; 6 Account Management Console; 7 Standard Protocols and Authorization Services; 8 Features grid; 9 Start Keycloak card on the polygon field, then the footer.

## 1. The idea
Covering frame 1, the page says: "an open-source server that handles sign-in for your apps, so you can run it in one command." That is a description of the product, though, and not a design idea. As a design it is a style: the low-poly red-to-blue gradient, big Red Hat-style display type, and alternating feature sections. The new page does have one half-idea, which is that it opens with the actual sign-in screen (frame 2) and closes with "Start Keycloak" on the same polygon field (frame 9).

## 2. Reach
The idea (sign-in, made real, then "run it") shows in frames 1, 2, 3 (the docker command) and 9. Frames 4 to 8 could go on any IAM or dev-tool site without changes: alternating heading/paragraph/screenshot blocks and then a 12-cell feature grid. The polygon motif is missing from frames 3b to 8 entirely. It drops out after the dark band and only comes back in the closer.

## 3. Figure
In the squint, the one figure is the three-line headline "Identity and Access Management". The clipped 3D mark on the right is a weak second figure. Frame 2: one dominant thing, the browser window holding the login form. This is good. Frame 3: the code block, but it has to share weight with two equal text columns. Frame 4: the brokering diagram box. Frame 5: there are two things of equal weight, the federation diagram and the Admin Console heading/screenshot, sliced across the frame. Frame 6: the console screenshot and a big three-line heading, with equal weight on each. Frame 7: the large light "Keycloak is based on standard protocols" sentence. This is a good, quiet frame. Frame 8: nothing dominates (a grid of 12 equals). Frame 9: the Start Keycloak card.

## 4. Emptiness
On the first screen, the empty space is the polygon field around a centred type block. It reads as one shape, though the busy triangles fill it rather than leave it empty. Frame 7 is the one quiet frame, and it earns that. In frames 5 and 6 there is a lot of space left beside the zig-zag blocks: the account console screenshot sits low next to an empty top-left, and between the end of frame 6 and "Standard Protocols" there is a pale band about 250px tall. That band frames nothing and nearly reads as a missing section.

## 5. Grouping
In frame 4, a tinted box holds the brokering diagram where distance alone would do, and in frame 5 a second band colour change marks Admin/Account against the lighter federation section. That is three background tones in four frames for one subject. In frame 8, rules sit over every feature cell. The 12 features are not equals: Single-Sign On, Standard Protocols, Social Login, LDAP and Identity Brokering are already full sections above, while Themes, Clustering, High Performance, Extensible, Password Policies and Adapters appear only here. The worst frame is frame 5/6, which has about five left edges: the heading at 104, the diagram card at 144, the federation drums at ~670, the federation copy at 972, and the Admin screenshot at 587. Headings also swap sides on each section (left, right, left, right).

## 6. Tempo
The strip does move at first. The turn is frame 1 to 2, from warm polygon to dark band with a real login screen. That is the peak, too, and it arrives in the second frame. After that, frames 4, 5 and 6 can be swapped: each is heading, paragraph and a picture on the other side. Frame 7 slows down nicely, then frame 8 is a flat list, and frame 9 gives a second, smaller lift.

## 7. The ending
Side by side, frame 9 does answer frame 1: the same polygon field, a card titled "Start Keycloak" listing the real runtimes (OpenJDK, Docker, Podman, Kubernetes, OpenShift), and a versioned "Download Keycloak 26.8.2". It is close to the same weight. It is a real closing frame and not a note above the footer. It is let down a little by sitting left in a field that reads like a wallpaper sample, and the runtimes are plain rows with no hint of what's behind each.

## 8. Pictures
The thing itself is shown, and that is the page's strength: the real login screen (frame 2) and real admin and account console screenshots (frames 5 and 6), with plausible data ("master" realm, Linux/Chrome/139.0.0, 127.0.0.1). The made pictures are by different hands, though. The brokering and federation diagrams (frames 4 and 5) are an older grey-gradient illustration style, with a raster wordmark and a dated "Sign in with Google" button that still uses the Google+ "g+" glyph. The protocol badges (frame 7) are third-party stickers. The 3D hero mark is a fourth style. No text sits on a busy picture except the hero headline over the polygons, which holds up because the type is so heavy. There are no generated-image faults, but the hero mark's lower half is cut off by the mountain layer with a ragged, smeared edge (frame 1, right). It looks like a rendering error.

## 9. The mark of a person
The Docker line in frame 3: `docker run -p 127.0.0.1:8080:8080 -e KC_BOOTSTRAP_ADMIN_USERNAME=admin ... quay.io/keycloak/keycloak:26.8.2 start-dev`, with its note that it opens port 8080 with admin/admin. Binding to 127.0.0.1 and using the bootstrap-admin variables is something only someone who runs Keycloak would write. The runtime list in frame 9 is the same kind of detail.

## 10. Faults
- Frame 1: the 3D mark is clipped by the mountain silhouette, and the cut is ragged and smeared.
- Frame 4: the Google+ "g+" button is out of date.
- Frames 5 and 6: headings and pictures zig-zag on several edges, and "Account Management Console" breaks into three heavy lines that outweigh its own screenshot.
- After frame 6, a ~250px empty band looks like an unloaded section.
- Frame 8 repeats five features that already had full sections.
- Phone: the header is two rows (logo and GitHub stars, then the five links). Every main link can be reached. The first screen states the subject clearly and shows both buttons, but the bottom third is taken up by the mark and the mountains.
- None of the text reads as a maker's note to themselves.

## 11. Seen before
Yes. The polygon gradient hero, the centred three-line display headline with "Open Source" in light weight above it, a dark/light band alternation, zig-zag feature rows and a 3x4 feature grid are the standard open-source-project template of the last decade, here reskinned in Red Hat Display. The polygon art and the layout of the first screen are carried over directly from the old page. The dark SSO band with the large browser screenshot is the only new big move, and it is common on dev-tool sites too.

## 12. Against the old page
**What was lost.** The old hero put the mark large beside the headline, so the brand and the product name were one figure. The new one clips the mark and pushes it into a corner. The old page was also much shorter (4 frames against 9). Its sections were dense but quick to scan, while the new page asks for twice the scrolling to read the same copy.

**Would a regular visitor know where they are?** Yes, without doubt: same hero art, same nav, same news, same copy, same screenshots.

**Which looks more cared for.** The new page does: real type hierarchy, a dark band that shows the login screen at full size, a run command on the home page, a proper closing CTA with runtimes and version, and a footer that ends cleanly. The old page reads as a Bootstrap default with blue buttons and icon circles.

**Which you would remember tomorrow.** Neither strongly. If either, it would be the new page's dark login band.

## Three changes, in order of effect
1. **Fold frames 4, 5 and 6 into one story of a single sign-in.** Run the login from frame 2 through "the same screen with Google/GitHub buttons" (brokering), then "the user it finds in LDAP" (federation), then "the admin console where that's configured", then "the account page where the user sees this session". Use the existing screenshots, all at one size inside the same browser frame, with one short caption each in a single left column. This replaces the zig-zag and the legacy diagrams.
2. **Put the polygon motif to work down the page rather than only at the two ends.** Use a narrow polygon strip as the section divider and as the background of the frame 7 protocols statement. Then cut the frame 8 grid to the six features not shown above (Adapters, Themes, Clustering, High Performance, Extensible, Password Policies) and set them as one compact list, not a ruled 3x4 grid.
3. **Repair the first screen's second figure.** Show the whole hexagon mark sitting above the mountain line, or drop it and move the Docker command up under the buttons as a one-line copyable strip. The command is the most particular thing the page owns, and it would give frame 1 a concrete object. On the phone, collapse the five links into a menu so the header is one row.

## One thing to protect
The book-end: the polygon field returning in frame 9 as "Start Keycloak", with the real runtime list and the versioned download button, which answers "Get Started / Download" from frame 1. Together with the dark band's full-size real login screen, it is what makes this more than the old page.

## One word
**stack**

## Scores
| | Score |
|---|---|
| Idea | 4 |
| Reach | 4 |
| Space | 5 |
| Grouping | 5 |
| Tempo | 5 |
| Ending | 7 |
| Pictures | 5 |
| Finish | 5 |
| Overall | 5 |

## Old vs new
New is **better** than the old page. Not much better: it is a careful re-dress of the same stack, with the same content in the same order, a stronger frame 2 and a real ending, but it is twice as long and the middle drifts.
