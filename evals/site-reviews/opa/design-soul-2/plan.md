# Plan: Open Policy Agent home (round 2)

Builder: Hallmark 2.0.0, custom route (bespoke page agreed in the trial brief), headless, no subagents. Stamp `copy: verbatim` because every line of copy is the owner's except the 404 line, the alt texts and two section labels listed below.

## Storyboard

| # | Question the reader has now | Answer | Evidence shown | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | Anything happening? | Survey is open | owner's notice | amber bar, dismissible | quiet | |
| 1 | What is this, whose is it? | Open Policy Agent, a policy engine; a project with a home | the mark at 260 px; owner's sentence; generated scene | full-bleed scene, type over the dark water and sky | loud | "show me Rego" |
| 2 | What does a policy look like? | "Run your first Rego policy!" | payments policy with comments, its input.json, "Open in the Rego Playground to see the full example." | two panels on the split: input on light slate, policy on dark slate, on the night ground | medium | who uses it? |
| 3 | Who trusts it? | CNCF Graduated, sixteen adopters, KubeCon | CNCF line, 16 logos as served, KubeCon notice | ruled register on paper, amber notice above | medium | why? |
| 4 | Why use it? | Productivity, performance, audit | the three paragraphs verbatim; Maintainer Track link | text column beside the standing-stones scene bleeding right | medium, slows to read | where does it run? |
| 5 | Where does it run? | "Context-aware, Expressive, Fast, Portable": API, Envoy, Kubernetes, Agent Tool Calling | general paragraph; four tabs, each with description, policy, input, output and Playground link, every line | tabs (JS), all panels stacked without JS | quiet, the reading section | how do I join? |
| 6 | How do I join? | Playground, Slack, contribute | three community cards verbatim | the hall scene full-bleed with three doors over its floor | loud, warm | |
| 7 | Footer | CNCF, licence, LF Projects | verbatim legal; nav repeated | night ground, mark small, CNCF mark | quiet | |

Ending: returns to the world (the hall is the inside of the house in the hero), not a sign-up band.

## Copy (owner's unless marked)

- Bar: "The 2026 OPA Community Survey is open - We need your input" (hyphen kept as on the site).
- H1: "Open Policy Agent". Sentence: "OPA is a policy engine that streamlines policy management across your stack for improved development, security and audit capability." Actions: "Play with Rego" (owner's card action), "Docs" → written as "Read the docs" (**changed**: the nav word "Docs" made a button; listed).
- §2 head: "Run your first Rego policy!" (from the snippet's comment). Policy keeps its comment lines. Labels "input.json", "policy.rego" (owner's file names). Link: "Open in the Rego Playground to see the full example." (owner's comment, made a link).
- §3 head: "Open Policy Agent is a Cloud Native Computing Foundation Graduated project." Notice: "OPA at KubeCon + CloudNativeCon North America 2026 - See the schedule".
- §4: three paragraphs verbatim with their bold leads; "Interested to see more? Checkout the Maintainer Track Session from KubeCon." verbatim (owner's "Checkout" kept).
- §5 head: "Context-aware, Expressive, Fast, Portable". Paragraph verbatim. Tab descriptions verbatim. Labels "policy.rego", "input.json", "Output". Links "Open in OPA Playground", "Browse more Envoy Examples on the playground.", "Browse more Kubernetes Examples on the playground.", "Learn more about agent tool calling policy".
  - **Dropped**: "The examples below are interactive! Use the Evaluate button to see output for the given rego and input. Then edit the rego or the input (or both) to see how the output changes." The concept has no evaluator and would make the sentence false. The live site keeps it. Listed.
- §6: three cards verbatim. Section label (new, visually hidden heading for structure): "Community".
- Footer verbatim.
- 404 (new): "Nothing at this address. The docs and the Playground are where they always were."

## Images

| Slot | Source | File |
| --- | --- | --- |
| Hero, desktop | generated: fjord at dusk, split mountains, lit longhouse | `assets/fjord-wide.webp` |
| Hero, phone | generated: same world, tall | `assets/fjord-tall.webp` |
| §4 | generated: standing stones on a shore, split slabs, grooves only | `assets/stones.webp` |
| §6 | generated: longhouse hall, hearth, shields, door onto the fjord | `assets/hall.webp` |
| Nav, hero mark, footer, favicon, 404 | captured mark | `assets/opa-logo.png` |
| §3 | captured logos (16) | `assets/adopters/*.svg` |
| Footer | captured CNCF marks | `assets/cncf-*.svg` |

Rejected generation: `work/gen/hall.png` drew a helmet emblem over the door (a redrawn mark); regenerated as `hall2.png`.

## States and ordinary places

Tabs: hover, focus-visible, selected (split underline), no-JS (all four stacked). Survey bar: dismiss button. Links: hover underline, focus ring amber on night, slate on paper. Missing image: the night colour behind each scene, alt text in place. 404 page. Favicon = the mark. Selection colour amber.

## Motion

The Output block of the shown example in §5 fades and rises 8 px after its policy, when the section enters view and on each tab change (input and policy first, then the decision, the order OPA works in). The §2 payments snippet has no output on the site, so none is shown there. Reduced motion: none. No JS: visible.
