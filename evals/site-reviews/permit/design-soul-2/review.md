# Review: Permit.io round 2

## Self five-second read (self-review, written from `after2/after2-desktop-fold.png` before reopening intent.md)
A dog sits at the open gate of a castle town at dusk; people and two glowing ghost-like figures queue to go through. Headline: "Authentication says who. Permit decides what." So: an authorization service, the dog is the thing that decides who passes, the glowing figures are the AI agents. Next step: Start building. Would remember: the glowing figures queuing behind a cart for the dog's permission. Weakness: the dog is smaller than on the current site (about a third of the frame height, not half); the lectern's ledger is a detail only a second look finds.

## Checks
| Check | Result |
| --- | --- |
| True | pass (self). Every fact, figure, name and line traces to `before/before-text.txt`. Lead-written visible lines: the hero caption "People, services and agents queue at the same gate.", the 404 lines, the footer's concept notice. Generated scenes show no product, customer or real person. |
| Decided | pass (self). Largest choice: the world as the hero (generated gate scene), decision record demoted to section 4 as a ledger page. Given up: the instant portrait of the dog at half the frame (current site), and round 1's decision-first clarity. |
| Deep | partial. The idea reaches the era frieze, the ledger, the factory, the night road, the close, the 404 and the list marks (collar tag). It does not reach the share card (og:image points at the hero scene, untested) or the RBAC/stack sections, which are quiet on purpose. |
| Task walk (lead, headless Chromium, `work/walk.js`) | 320: no horizontal scroll. 1280×800: headline, sentence and Start building visible (h1 bottom 391, lead 479). Keyboard: skip link first, focus visible (solid outline) on every stop sampled. Reduced motion: hero drift off. Images blocked: alt text was drawn over the nav — fixed (alt text made transparent on the hero image, still read by assistive tech). Console errors: 0. Phone menu opens (`details`). 390 at 200% text: no horizontal scroll, but "Authentication" breaks mid-word — `hyphens: auto` added, rechecked by render only at 100%. Links to permit.io hosts not followed (concept; hrefs are best guesses for Products/Solutions sub-pages, listed as a miss). |
| Builder | Hallmark 2.0.0, custom. sloplint --render: **1 FAIL** (67, "HIPAA / GDPR / CCPA" in capitals: the owner's names of laws, kept by rule 9, reported not fixed), 0 REFLEX, 0 WARN, 6 WAIVED (49b at 320, owner's link names), 2 ANSWERED (F15, F20), 3 DISMISSED (42 footer, 59 fourteen sections, F4 nav + hero filled buttons), 4 NOTE (58 word count 1,994 owner's words; 19 dash and "mission-critical" in owner's copy). 404: clean. Hallmark's hero review and finish review in fresh context: **not run** (no subagents). |
| Blind reader | not run, packet ready (`readback/`) |
| Character check | not run, packet ready (`readback/unlabelled-a.png`, `unlabelled-b.png`; key in masking-notes.txt) |

## Findings fixed
1. Nav sat 190 px down inside the hero (padding rule hit the nav's wrapper). Fixed, rechecked.
2. Hero headline broke "Authenticatio/n" at 1440. Measure widened, size reduced. Rechecked.
3. Phone nav: Book a demo touched the wordmark at 390. Tightened. Rechecked.
4. Phone hero crop lost the dog. Tall crop anchored left-bottom. Rechecked.
5. Night-road scene hidden under four cards. Rebuilt as a full-bleed figure with the cards overlapping only its foot. Rechecked.
6. Close headline unreadable on the bright portal. Image masked into dusk, type set below. Rechecked.
7. Dog too small in the hero (my honest side-by-side): scene enlarged toward the gate (scale 1.08 → 1.13 drift). The harbour and sunset at the far left are now cropped at 1440.

## Which would a stranger remember? (honest, self)
Side by side with `before/before-desktop-fold.png`: the current page's dog is a huge, front-on portrait, and that is hard to beat for pure recall of "the dog". The new page trades size for a story: a dog guarding a gate with ghosts in the queue. I think a stranger remembers the new one as a scene and the old one as a mascot. It clearly beats round 1. Whether it beats the original on memory is the open question; the character check is the right test and has not run.

## Human pass (authored marks)
1. Optical: the hero headline hangs its "A" a fraction outside the column (text-indent −0.04em) so the left edge reads straight.
2. One motion with a reason: the hero scene drifts slowly toward the gate over 30 seconds, once, like an approaching traveller; everything else is still; none under reduced motion.
3. A pleasure in an ordinary place: the 404 is the gate saying "No entry." with the owner's sunrise-portal dog.
4. A line only this subject could write, from its own material: the owner's escalation sentences ("Then tenants show up. Then attributes. Then relationship graphs. Then agents acting on behalf of users.") set as captions under the owner's own time-march frames, one era each.
5. A deliberate asymmetry: the AI-era panel of the frieze is taller than the others and ringed in collar purple, breaking the frieze's baseline. Also: the collar's check tag is the list mark for every "allowed" property on the page.
