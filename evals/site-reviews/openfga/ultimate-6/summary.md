# Summary: OpenFGA home, round 6 (ultimate-design)

**Status: final** (one revision after the outside critique). Packet and review: `ultimate-6/critique/`. Draft captures: `ultimate-6/draft/`. Final captures: `after6/after6-*`.

**Idea.** OpenFGA's own dot lattice is already a graph of relationships, so the page lets it answer one access check, bond by bond.

**Signature object: the brand lattice, read as a graph** (dots are users, groups and objects; bonds are tuples).
- Opening (first screen): the lattice dimmed to about a third, so that only `user:anne` and `document:roadmap` stay bright. Their labels sit in cleared gaps. The phone gets a shorter, seven-row grid. The headline asks "Can anne view the roadmap?"
- Decisive (peak, about 50–70% down, the one deep-ground section): the lattice at full width, all dim except one lit path of three tuples (member, viewer, parent), ending in `allowed: true`. Then, in the same band and at the same size, the same lattice with the membership tuple removed: the path goes grey and the answer is `allowed: false`.
- Answered (ending): the first screen's composition at the same size, with the path lit; the repeated wordmark has been dropped. Beside it: "Anne can. Now ask yours.", the docker command, and the action.

**One action.** Quick start (run it). The old first screen had 11 exits. Quick start is the only filled button, and it is in the header on the phone. GitHub and the docs are text links. Every old header control is kept.

**Objections and proof.**
- Effort: the real docker command and the same `check` call in each SDK (rung 5). The if-statement column is labelled "Example".
- Fit: the docs' plain-sentence method, a model that parses, and six modeling guides drawn as small lattices (rungs 5 and 6).
- Trust: the real adopter marks, plus Grafana Labs' own sentence from ADOPTERS.md (rung 2).
- Lock-in: CNCF incubation, RFCs, governance and the public roadmap (rung 3).
- Speed: their own words, "designed to answer authorization check calls in milliseconds" (rung 6). No number is given.

**Kept, cut, merged.**
- Kept: the wordmark (header and first screen), the lattice art (amplified into the signature object), the brand colours and faces, every header control, the docker command, adopter marks, the CNCF mark, the resources links and the LF legal line.
- Cut: the logo wall went from 18 marks to one row of six, plus a link to the full adopters list (critic's change 3).
- Merged: the six feature cards went into the middle beats. The quick-start band moved into the ending.
- Changed: the adopter logo strip became a still grid on the lattice's dot pitch. The live star count became "6,000+ stars" so that it stays true.

**Critic.** The word was *composed*, overall 7, "much better" than the old page. Protect: the anne-to-roadmap thread.

The three changes, and what I did about each:
1. *Redraw the broken-bond state at full size as the peak's second state.* Done. The small four-node bar is deleted. The same 22-column lattice is repeated below the true state in the same dark band. The removed tuple's run is grey and dotted, and its label reads "member (removed)". The surviving tuples are dimmed green, and `allowed: false` is set at the size of `allowed: true`. The strongest sentence, "Take one tuple away and the answer changes with it.", is now the heading above it.
2. *Make the two endpoints the first screen's figure.* Done:
   - The grid's dots and bonds are dimmed as one group (to 32%), so anne and roadmap are the only bright points. The squint now shows two points and a headline.
   - Labels no longer cover dots: the generator removes any grid dot under a label box. This also fixes the clipping in the ending and at the peak.
   - The phone uses a 7-row grid, so the explanation and the Quick start button reach the first phone screen.
   - The repeated wordmark in the ending is gone.
3. *Draw the SDK fan in the motif and attach it to the rows; cut the logo wall to one row.* Done:
   - Each SDK row now ends in its cyan dot, and from that dot a fat rounded bond runs into the OpenFGA node. The SVG is drawn at 1:1 on the 64px row pitch, so every bond meets its row.
   - The port label sits clear, to the right of the node. The storage tree uses the same bonds, in the brand's dark green.
   - The rules between rows are gone.
   - The logos are one row of six at even height (Grafana, Canonical, Docker, Supabase, Auth0, Linux Foundation), with a text link to all adopters. The Grafana quote is now that frame's largest thing.

Also from the review:
- "Blazing fast." is named again, in bold, before the owner's milliseconds sentence.
- The icon labels no longer hang (each icon is a block).
- The gap between the modeling guides and the SDK section is shorter.
- The ending's heading is now an h2 styled as the h1, so heading order holds.
- Footer icons have 44px tap targets.

**Pictures.**
- All drawn in code (SVG) from the brand's lattice: the hero, peak and ending lattices, the six pattern glyphs, the SDK fan and the false strip.
- Real files: `openfga_logo.svg`, `openfga-icon.svg`, `cncf-icon-white.svg` and 21 adopter SVGs from openfga.dev/img.
- No generated pictures.

**Derived figures.** None.

**Skills used.**
- Design Soul: material.md, idea.md, score.md sections 1 to 4, space.md sections 1 to 4 and 8, pictures.md, builders.md conflict table, look.js.
- Wondel.ai: cro-methodology Quick Diagnostic, obviously-awesome Step 1, storybrand-messaging section 2, made-to-stick sections 3 and 4, top-design Design Process steps 1 and 2.
- Hallmark: the lint, run twice, as the floor.

**Overrides.**
- Hallmark 54 (eyebrow before h1): "Fine-Grained Authorization" is the brand's tagline, and the ending's "Quick start" mirrors it.
- Hallmark 63 (arrow glued to the label): these are the owner's own resource labels.
- Hallmark 58 (word budgets): these are the owner's sentences and code shown as evidence.
- Hallmark 20 (no stamp): Hallmark's own direction step was not run.
- Design Soul True ("date on the page") and the ultimate Always rule 5 conflict. I used "6,000+".

**Not checked.**
- The worked check (anne, acme, product, roadmap) was not run against a real OpenFGA. Docker is not available here, and the Go build was blocked by the module proxy. The answer was reasoned from the docs' `viewer from parent` semantics.
- The SDK call shapes were written from the docs' pattern and memory, not compiled.
- The model's DSL was not validated with the CLI.
- The adopter SVGs are rendered as the site serves them, with a grayscale filter.
- Not checked with a screen reader.
- The copy button was not checked in a real browser clipboard.
- The Hallmark lint was run twice on the draft (find, then confirm), as the brief asks. It was not run again after the revision; I used my own render check instead.
- The Playground, which the critic missed, is still not shown: I have no real capture of it and will not draw one.

**Finish list** (after the revision)
- True: every fact is on the True list. The illustrative code is labelled "Example". Nothing invented. No generated pictures.
- Kept: every old header control is in the desktop header and in the phone menu (9 links). Brand art appears at the opening, the peak and the ending. The legal line is whole.
- The four measures: the signature object appears in four states (pending, true, false, answered), and the last is beside the action. The first and last frames are a pair. The internal-problem line is on the page. Each middle section has a named objection.
- Written for the visitor: no maker's notes. A text search found no "not a real", "read on", "source:" or "note:".
- Phone: one-row 60px header, menu works without scripting, no sideways overflow, signature object and action on the first screen, footer tap targets 44px.
- Usable: headings run H1, H2, H3 in order. Every image has alt text. With scripting off the page is complete and the peak is fully lit. With reduced motion there is no animation. Scrolling is native.
- Whole: no missing files or failed requests. The adopter images are lazy-loaded and render in the captures.
