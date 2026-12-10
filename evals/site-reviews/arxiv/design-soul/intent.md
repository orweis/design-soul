# Choosing the direction

## The judgment (self-review, not blind)

No subagents, so the blind judge's questions were answered by the lead, who wrote the brief and all three sketches. This is the weakest step of the round and is reported as a miss.

Order followed (`references/world.md`):

1. **Thumbnail.** B has the strongest shape: a blue sheet of large codes, unlike any cohort capture or the generated baseline. C has a shape: a large mass of field names at left against a ruled board at right. A reads as a dark list, close to the spent "near-black with one accent".
2. **At 390.** A survives as a list. B survives as a list but at 11px category type. C's large field list pushes the board below the phone's first screen; its idea arrives late.
3. **Headline aloud.** None has one; all three lead with arXiv's own sentence. A's address line is a stance ("the code is the variable") that no competitor would set, but it is a picture of a URL.
4. **Remove the material.** Remove the codes from B or C and the page loses facts. Remove them from A and the address line loses its point too. All three are built from arXiv's material.
5. **Next screen obvious.** C (the board simply continues) and B (the map continues).
6. **Against the current page.** The current page already carries every fact. C beats it on the job: codes in one aligned column and new / recent / search in fixed columns can be scanned in seconds. B beats it on overview but fails the reading floor. A does not beat it.

Ranked for "which would a design lead fight for": **C**, then B, then A. A judge would likely say C, made safer, becomes the current page with better alignment, and that is its honest risk: the difference is in the alignment and the hierarchy, not in a spectacle. Restraint was considered as a fourth option; C wins over it because the current page buries the one detail (the code) in parentheses, and fixing that is more than a short list of tweaks.

**Chosen: C**, with two tested pieces from B: every category stays visible under its archive (B showed the whole system can be read on one sheet), and the code is set larger than the name.

**Given up.** B's single-sheet atlas: the entire taxonomy on one blue first screen, and its full colour field. A's address line demonstration and the dark Repository Brown ground. C's own giant field list, which said little and cost the phone its first screen.

**Collision check.** Hallmark `theme.mjs check --hue 255` names Wayfind (light/mono/cool, a departures-board theme). Looked at `references/themes/wayfind.jpg`: mono everything, yellow figures, a train photograph. This page reads differently: sans body, mono only on the codes, no yellow, no photograph. The "departures board" label from the sketch note is dropped; the world is arXiv's own catalogue.

# Intent card

```
Subject · surface · life     arXiv · the home page, https://arxiv.org/ · years, read daily by the same researchers
The idea                     The archive code is the door: every field set as one aligned column of its own codes, each one step from new, recent and search.
For whom, when               A researcher starting the day in their own archive (hep-th, cs.LG, math), with search or submit close behind.
Kept                         Logo as supplied; Repository Brown bar with Search, Submit, Donate, Log in; the intro sentence and the peer-review disclaimer verbatim; every group, archive and category with every link and id; new / recent / search on every archive; the subject search form with Search, Form Interface, Catchup and their wiring; About arXiv list; acknowledgement line; footer links; text-only page; link blue.
Broken                       The bullet paragraph with the code buried in parentheses after the name. Replaced by a ruled index: code first, in its own column, larger than the name; new / recent / search in fixed columns; categories as a line of links beneath.
Fixed set                    1 the code column on a hard left edge; 2 new / recent / search in the same three columns on every archive; 3 Repository Brown bar; 4 link blue for every link and nothing else.
Device                       The code column. Large: about 20px mono at the head of every board row. Small: on the phone the code stays at 18px above the archive name; the device is not repeated anywhere else. At favicon size the logo's X stands, untouched.
Type                         IBM Plex Sans (arXiv's design-system face): everything a person reads. IBM Plex Mono (arXiv's design-system mono): the archive codes only, because they are literal identifiers. Two families.
Colour                       Repository Brown #1c1a17: the bar and the ink. Library Grey #6b6459: secondary text. Link Blue #1565c0: links, and only links. Paper: white tinted a hair toward the brown. Logo red stays inside the logo.
Image                        None. The logo SVG as supplied. No generated imagery.
Motion                       None.
Voice                        plain, never chatty; exact, never cryptic beyond the field's own codes; neutral, never promotional. Welcome: arXiv's own sentence. Error (future state): "No archive has the code you typed. Browse the full list below."
The exception                On wide screens the left column (headline, sentence, form, field list) holds still while the board scrolls past it. The only thing on the page that does not scroll with the page.
Goes quiet                   The footer and the About links: plain Plex Sans, no codes, no rules beyond one.
Never                        1 no featured, trending or ranked papers: the board shows only arXiv's own taxonomy. 2 no hero search pill or subject cards with icons: the first screen is the form and the index. 3 no mono outside the codes: labels, heads and buttons are Plex Sans. 4 no cream, serif or clay accent: white paper, sans heads. 5 no invented number: only "3.2 million" appears, as arXiv states it.
Targets                      WCAG 2.2 AA; first screen under 150 KB excluding fonts; widths 320, 390, 1280, 1440, 1920.
Hypotheses                   Most visitors come to read one archive's new listing; codes are recognised identity; plainness reads as trust (soul.md). None of these appears as copy.
```
