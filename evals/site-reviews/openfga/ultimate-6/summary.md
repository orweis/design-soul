# Summary: OpenFGA home, round 6 (ultimate-design)

**Status: draft, critique packet ready.** Packet: `ultimate-6/critique/` (`packet.md` holds the instructions for the critic). Draft captures: `ultimate-6/draft/`.

**Idea.** OpenFGA's own dot lattice is already a graph of relationships, so the page lets it answer one access check, bond by bond.

**Signature object: the brand lattice, read as a graph** (dots are users, groups and objects; bonds are tuples).
- Opening (first screen): the lattice as on today's site, with `user:anne` and `document:roadmap` ringed. The headline asks "Can anne view the roadmap?"
- Decisive (peak, about 60% down, the one deep-ground section): the lattice at full width, all dim except one lit path of three tuples (member, viewer, parent), ending in `allowed: true`. Below it the same path with the membership cut, `allowed: false`.
- Answered (ending): the first screen's composition at the same size, with the path lit. Beside it: "Anne can. Now ask yours.", the docker command, and the action.

**One action.** Quick start (run it). The old first screen had 11 exits. Quick start is the only filled button, and it is in the header on the phone. GitHub and the docs are text links. Every old header control is kept.

**Objections and proof.**
- Effort: the real docker command and the same `check` call in each SDK (rung 5). The if-statement column is labelled "Example".
- Fit: the docs' plain-sentence method, a model that parses, and six modeling guides drawn as small lattices (rungs 5 and 6).
- Trust: the real adopter marks, plus Grafana Labs' own sentence from ADOPTERS.md (rung 2).
- Lock-in: CNCF incubation, RFCs, governance and the public roadmap (rung 3).
- Speed: their own words, "designed to answer authorization check calls in milliseconds" (rung 6). No number is given.

**Kept, cut, merged.**
- Kept: the wordmark (header and first screen), the lattice art (amplified into the signature object), the brand colours and faces, every header control, the docker command, adopter marks, the CNCF mark, the resources links and the LF legal line.
- Merged: the six feature cards went into the middle beats. The quick-start band moved into the ending.
- Changed: the adopter logo strip became a still grid on the lattice's dot pitch. The live star count became "6,000+ stars" so that it stays true.

**Critic.** Not yet run: the critique is pending.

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
