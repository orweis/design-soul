# Summary: AuthZed home page, round 6 (ultimate-design)

Status: **final** (one revision after the outside critique in `ultimate-6/critique/review.md`). Draft captures are in `ultimate-6/draft/`.

**Idea.** When access is removed, it has to be removed everywhere at once. So the page follows one revocation until every service refuses together.

**Signature object: the revocation board.** One relationship set large, `folder:finance#viewer@user:bob`, with the six services from AuthZed's own hub diagram as columns beneath it.
- Opening (first screen): the line is struck through and all six answers are "?".
- Decisive (peak, about 30% down after the revision; it was about 55% in the draft): the New Enemy problem from the Zanzibar paper in three moments, shown as `zed` commands. Below them are two full-width lanes. In the first, six caches on their own clocks answer, and five say "yes" in red; this is the only red on the page and the one place the rule breaks. In the second, SpiceDB at Alice's ZedToken answers "no" six times. A Replay control animates the lanes. The still page is complete without it.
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
- Kept: logo, gradient headline, plum ground, Inter and JetBrains Mono, the gradient pill buttons, announcement bar and star count, the full nav, Sign In, theme toggle (now with a working light theme), customer marks (six on the first screen; Turo, Redpanda, Matillion and Reddit beside their quotations; OpenAI beside its two; the logo wall was cut in revision), all named quotations, three case-study links, use cases, managed-cloud features, badges, newsletter link and the full footer.
- Merged: the hub diagram became the board. The managed-cloud six became three stops for Bob's one relationship (written, checked, logged), plus one sentence for migrations, patches and the pager. The use cases became relationships written or removed. The SpiceDB section and "great company" became one section.
- Cut or replaced: the chat widget, replaced by "Talk to the team". The gradient-framed "Join us" card is now a line below the ending. The HubSpot newsletter form is now a link. The use-case "LEARN HOW" links are now the use-case titles.

**Pictures.** None generated. Every picture is a real file from authzed.com: logo, SpiceDB mark, customer marks, SOC 2, KuppingerCole and CNCF. The board, path, flow and lanes are drawn in HTML and CSS.

**Derived figures.** None. The star count appears as "7,270" in the top bar (as on the live bar) and as "more than 7,000" in the open-source facts.

**Skills used.**
- Design Soul: material, idea, score, space and pictures, plus look.js.
- Wondel.ai: cro-methodology (Quick Diagnostic, O/CO), obviously-awesome (Step 1), storybrand-messaging (2. Has a Problem), made-to-stick (Concrete, Credible) and top-design (Design Process 1–2).
- Hallmark: the Floor, plus one lint run and one confirming run.

**Overrides (Hallmark).** The brand's gradient, tracked uppercase mono buttons, gradient accent words and mono labels were kept, against lint rules 2a, 67, 38iii and 64. No Hallmark stamp was added, because the custom route uses no Hallmark theme. The 165-word screen was kept because it holds the owner's feature sentences.

**Critic.** Word: *composed* (overall 8; "much better" than the old page). Protect: the struck tuple and its six columns. That was untouched.

1. **"Run the argument unbroken from problem to proof."**
   - The order is now problem → one store → peak → 37 billion → agents, and the agents section now reads as Bob's assistant asking SpiceDB.
   - The logo wall is cut. Its marks moved beside the quotations, and Anyscale joined the first-screen row.
   - The Turo quotation is folded into the managed section.
   - As a result the peak moved up to about 30%. The critic's order wins over the skill's 50–75% rule.
2. **"Make the timeline follow Bob's one relationship."**
   - It now has three stops: written (the struck tuple), checked (CheckPermission with the published sub-25ms line), and logged (the same tuple, with no invented log fields).
   - Migrations, patches and the pager became one sentence.
3. **"Put the use cases on one grid; gradient type only at the hero and the close."**
   - Each use case is now one six-column row: group, title and sentence, relationship, Learn how. The dashed rules run full width.
   - Gradient type was removed from three headlines.
   - The SpiceDB box's labels got clear space.

Also done in the same pass:
- The old AI request diagram (User → AI agent → MCP server → RAG retriever → App backend, with CheckPermission, LookupResources and WriteRelationships edges) was restored, drawn as the board.
- The "37 billion" caption was rewritten.

Declined: the critic asked to remove the "Unofficial design concept" footer line. The trial brief requires it.

**Not checked.**
- The `zed` CLI commands and the `--consistency-at-least` flag were written from memory of zed and not run.
- The schema was not run through the validator.
- The light theme was looked at on the first screen only.
- Contrast was not measured.
- Screen-reader order was not checked.

**Finish list (after revision).**
- **True.** Every figure and quotation is on the True list. The illustrative code, the homegrown checks and the relationships are labelled "Example" or are plainly notation. No logo was redrawn and there are no generated pictures.
- **Kept.** Every control on the old first screen is reachable: announcement link, GitHub, the full nav, theme toggle, Sign In and Book a demo. The chat widget was replaced by "Talk to the team", and the inline newsletter form by a link. The old "Fully managed" video was not carried; noted as lost.
- **Four measures.**
  - The board appears in three states, and the third is beside the action.
  - The internal-problem line is on the page.
  - Each middle section answers a named objection.
  - The first and last frames are the same size.
- **Written for the visitor.** A search for maker's phrases finds only the required footer line.
- **Phone, 390 wide.** The header is one row (logo, Book a demo, Menu) and the menu reaches every main link. The board and the action are on the first screen. There is no sideways overflow; the only overflow is the schema `pre`, which scrolls by design.
- **Usable.**
  - Every control has focus-visible.
  - With reduced motion, Replay is hidden and the page shows its final state.
  - With scripting off, the page is complete.
  - The theme toggle works.
- **Whole.** No assets are missing; fonts load from Google Fonts.
- **Hallmark lint.** The confirming run has 7 FAIL, all of them noted overrides: the brand's gradient and tracked capitals, the missing stamp, and one 153-word screen of the owner's sentences.
