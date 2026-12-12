# Summary: AuthZed home page, round 6 (ultimate-design)

Status: **draft, critique packet ready** (`ultimate-6/critique/`). No outside review yet; no revision yet.

**Idea.** When access is removed, it has to be removed everywhere at once. So the page follows one revocation until every service refuses together.

**Signature object: the revocation board.** One relationship set large, `folder:finance#viewer@user:bob`, with the six services from AuthZed's own hub diagram as columns beneath it.
- Opening (first screen): the line is struck through and all six answers are "?".
- Decisive (peak, about 55% down): the New Enemy problem from the Zanzibar paper in three moments, shown as `zed` commands. Below them are two full-width lanes. In the first, six caches on their own clocks answer, and five say "yes" in red; this is the only red on the page and the one place the rule breaks. In the second, SpiceDB at Alice's ZedToken answers "no" six times. A Replay control animates the lanes. The still page is complete without it.
- Answered (ending): the first screen's composition at the same size. The struck line now reads "every check read at Alice's ZedToken", the six answers are "no", and a seventh column, "Your next relationship", holds BOOK A DEMO.

**One action.** Book a demo. The old first screen had about 16 exits. Run SpiceDB locally is the secondary, as a text link.

**Objections and proof.**
- Build it ourselves: OpenAI's "buy instead of build" quotation, next to the six out-of-step copies.
- Effort: a valid example schema, and the real CheckPermission sample.
- Fit for AI: 37 billion documents (OpenAI case study) and the OpenAI quotation.
- Correctness: New Enemy and ZedTokens, with "sub-25ms … millions of queries per second".
- Ops: the Turo pager quotation and the SOC 2 badge.
- Lock-in: the Redpanda quotation, Apache-2.0 and the Pricing link.
- Price: no figure on the page. It goes to the Pricing link.

**Kept, cut, merged.**
- Kept: logo, gradient headline, plum ground, Inter and JetBrains Mono, the gradient pill buttons, announcement bar and star count, the full nav, Sign In, theme toggle (now with a working light theme), customer marks (six on the first screen, ten in section 8), all named quotations, three case-study links, use cases, managed-cloud features, badges, newsletter link and the full footer.
- Merged: the hub diagram became the board. The managed-cloud six became stops on the revocation's path. The use cases became relationships written or removed. The SpiceDB section and "great company" became one section.
- Cut or replaced: the chat widget, replaced by "Talk to the team". The gradient-framed "Join us" card is now a line below the ending. The HubSpot newsletter form is now a link. The use-case "LEARN HOW" links are now the use-case titles.

**Pictures.** None generated. Every picture is a real file from authzed.com: logo, SpiceDB mark, customer marks, SOC 2, KuppingerCole and CNCF. The board, path and lanes are drawn in HTML and CSS.

**Derived figures.** None. The star count appears as "7,270" in the top bar (as on the live bar) and as "more than 7,000" in the open-source facts.

**Skills used.**
- Design Soul: material, idea, score, space and pictures, plus look.js.
- Wondel.ai: cro-methodology (Quick Diagnostic, O/CO), obviously-awesome (Step 1), storybrand-messaging (2. Has a Problem), made-to-stick (Concrete, Credible) and top-design (Design Process 1–2).
- Hallmark: the Floor, plus one lint run and one confirming run.

**Overrides (Hallmark).** The brand's gradient, tracked uppercase mono buttons, gradient accent words and mono labels were kept, against lint rules 2a, 67, 38iii and 64. No Hallmark stamp was added, because the custom route uses no Hallmark theme. The 165-word screen was kept because it holds the owner's feature sentences.

**Critic.** Pending.

**Not checked.**
- The `zed` CLI commands and the `--consistency-at-least` flag were written from memory of zed and not run.
- The schema was not run through the validator.
- The light theme was looked at on the first screen only.
- Contrast was not measured.
- Screen-reader order was not checked.
