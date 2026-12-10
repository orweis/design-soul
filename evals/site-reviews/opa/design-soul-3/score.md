# Score: Open Policy Agent (openpolicyagent.org home page)

Kind of page: narrative
Copy: may be rewritten (unofficial concept; the owner's own sentences are kept where they carry facts)

## 1. Look

`look.js` on https://www.openpolicyagent.org → `design-soul-3/before-*`. 2.9 screens, 5 sections. Centred, white, one texture throughout (density range 0.19, value range 0.03, one ground change at the footer). First screen: mascot + wordmark left, a Rego snippet in a grey box right, an orange KubeCon box, a two-row logo wall, CNCF line. Then three icon+paragraph features beside a video, a tabbed interactive example (API / Envoy / Kubernetes / Agent Tool Calling), three equal cards, footer. The page's real character is the code: it opens with a policy and lets you evaluate it.

### Material (ten facts, no adjectives)

1. OPA decouples policy decision-making from policy enforcement: software queries OPA and supplies structured data (JSON) as input. (docs intro)
2. Policies are written in Rego ("ray-go"), a declarative language; OPA is pronounced "oh-pa". (docs intro)
3. A policy starts closed: `default allow := false`, then `allow if { … }` lists conditions that must all hold. (home page example)
4. Decisions are not limited to yes/no: a policy can return arbitrary structured data, e.g. a set of deny messages. (docs intro; home page Kubernetes and agent examples)
5. The same engine decides for applications (SDKs / REST API), Envoy, Kubernetes admission, CI/CD, API gateways, and agent tool calls. (home page)
6. OPA evaluates over pre-loaded, in-memory data and acts as a policy decision point beside the application. (home page)
7. OPA generates audit trails for every policy decision; decisions can be replayed for analysis or debugging. (home page)
8. OPA is a CNCF Graduated project; Apache License 2.0. (home page footer)
9. The Rego Playground runs any policy in the browser; the home page examples have an Evaluate button. (home page)
10. Security and platform teams centrally manage shared policies; developer teams extend them. (home page)

Native object: the rule (`default allow := false` / `allow if { … }`) and the decision it returns.
Its states: undefined (not yet evaluated), true, false, and structured output (a set of deny messages).
The sentence only they say: "OPA decouples policy decision-making from policy enforcement." And in code: `default allow := false`.

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The horned mascot (logo mark), large in the old first screen | amplify: the real logo file heads the page; the gutter rule that runs the whole page starts at its chin |
| "Run your first Rego policy!" snippet on the first screen, with Evaluate | amplify: becomes beat 2, the same rule and input, evaluated live as you change the input |
| The four interactive examples (API, Envoy, Kubernetes, Agent Tool Calling) | amplify: they are the turn and peak, at full size, still switchable |
| The three feature paragraphs (productivity, performance, audit) | carry: the owner's sentences, as three conditions of the page's rule |
| CNCF Graduated line | carry, twice (proof beat and footer), as before |
| Logo wall of 16 organisations | retire as pictures, replaced by the 16 names set in type as one ruled mass (pictures.md: logos as a single mass); lower prominence than before, noted |
| KubeCon NA 2026 notice | carry as one line in the proof beat, linking the schedule |
| Community survey banner on top | carry as a slim top line, same link |
| Intro video and Maintainer Track link | retire the embed, replaced by two plain links in the audit condition (the video thumbnail is a real person's face; not reproduced) |
| Three cards: Playground, Slack, Contribute | carry as the last frame: the three ways in, set as the body of the closing rule |
| Nav: Docs, Ecosystem, Play, GitHub, Slack | carry (Resources/Projects menus and Ask AI not rebuilt: concept page) |
| Light, white, code-forward plainness | carry: light ground, code is the picture |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| "OPA is a policy engine that streamlines policy management across your stack for improved development, security and audit capability." | home page | 2026-12-10 |
| "OPA decouples policy decision-making from policy enforcement." | /docs intro | 2026-12-10 |
| "Policy decisions are not limited to simple yes/no or allow/deny answers." | /docs intro | 2026-12-10 |
| Pronounced "oh-pa"; Rego pronounced "ray-go" | /docs intro | 2026-12-10 |
| Payments rule + input (open, low, 950) | home page `pre` blocks | 2026-12-10 |
| API, Envoy, Kubernetes, Agent Tool Calling examples, their inputs and printed outputs (`false`, `true`, costcenter message, two tool denials) | home page `pre` blocks | 2026-12-10 |
| Productivity / Performance / Audit & Compliance paragraphs | home page | 2026-12-10 |
| "applications, proxies, Kubernetes, CI/CD pipelines, API gateways, and more" | home page | 2026-12-10 |
| CNCF Graduated; Apache 2.0; LF Projects copyright line | home page footer | 2026-12-10 |
| 16 organisation names shown on the home page (alt text) | home page | 2026-12-10 |
| KubeCon + CloudNativeCon NA 2026 schedule link `/events/2026-kubecon-na` | home page | 2026-12-10 |
| 2026 Community Survey link opa-survey.cncf.io | home page | 2026-12-10 |
| Video links: Maintainer Track youtube.com/watch?v=XtA-NKoJDaI, intro embed NF0VXAqJH8E | home page | 2026-12-10 |

No numbers (stars, downloads, latency) are used: none were sourced.

## 2. The idea

The one fact true here and of no rival: OPA's own grammar — a policy that starts `default allow := false` and opens only when every line of `allow if { … }` holds — is general-purpose: the same rule shape decides an HTTP request, a Pod, an agent's tool call.

| Candidate (truth → what the page does) | Kind | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. A policy starts closed and opens line by line → the page is one Rego rule; each section is a condition the gutter marks as it holds | material + behaviour | "The whole home page is written as one policy: it starts at false, every section is a line of the rule, and a margin beside it says whether that line holds." | Cedar/OpenFGA would write `permit`/tuples, not `default allow := false … allow if {}`; the gutter of states is Rego's | 9 (table=conditions, button=evaluate/the rule's body, quote=a comment line, number=the decision value, empty=undefined, picture=code is the picture, break=the next line number, footer=closing brace, phone=gutter collapses to a top marker, last screen=the rule's body answered). Price: n/a |
| B. One engine sits beside every layer → the page is a cross-section of a stack, each layer querying one decision column | layout | "The page is a slice through your stack, and every layer sends its question to the same column on the right." | Fits any sidecar/authz product (Permit, Cerbos) | 6 |
| C. Every decision is logged and replayable → the page is a decision log, one entry per section | material | "The page is OPA's decision log; each section is one logged decision." | Fits any audit/authz product with logs | 6; the middle frame strains (prose has no result column) |

Two-frame sketches made for: A and C (`sketches/a-rule.html`, `sketches/c-log.html`, captures `*-full.png`).
Chosen, and what it did with the middle frame: A. Its middle frame took the dullest content (three feature paragraphs) and gave each a gutter state, so the feature list reads as lines of a rule being satisfied. C's middle frame left an empty result column for prose: the form fought the content.

## 3. The rules

- Shape: the gutter — one vertical rule hanging from the mascot's chin down the whole page, with line numbers and states on its left and everything else hung from its right.
- Behaviour: every section evaluates: its gutter marker shows the state of that line (undefined `…`, `true`, `false`, or a set of messages).
- Limit: two families (Atkinson Hyperlegible Next for prose, Atkinson Hyperlegible Mono for anything a machine prints, including the display lines); no cards, no icons, no shadows, no gradients, no logo pictures but OPA's own; no tracked capitals or eyebrows; one dark ground only.
- Signal (colour and its one meaning): green = holds / true. Its opposite, a brick red, = false / denied, and nothing else.
- Voice, with one sentence in it: plain, present tense, the cadence of a policy comment. "Your software asks. OPA answers."
- The one place the rules break: the peak (beat 5): the ground goes dark, the gutter stops, the code runs full width, and the denial is set at display size in red.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | `default allow := false` is the headline, line 3 of the page's rule; the gutter starts at the mascot |
| Section headings | each is a line of the rule in mono (`decoupled`, `in_memory`, `audited`), numbered in the gutter |
| Break between sections | the line number advances; the gutter rule is the shared line through every boundary |
| List or table row | the organisation names are rows of `data.adopters`-style list, one ruled mass; the examples index is a list of query → decision |
| Buttons and links | buttons are written as what they evaluate: "Evaluate in the Playground"; focus shows a gutter-coloured outline; hover underlines |
| Numbers and data | the only numbers are the example inputs (950, 1000); they are live inputs to the rule |
| Pictures | none but the logo; code is the picture, flat and at true scale, every block captioned with its file name |
| Quotations and proof | proof is set as data: CNCF status and names, no quotations (none sourced) |
| Footer | the closing brace `}` on the gutter, then legal lines |
| Phone layout | gutter narrows to a 3px rule at the left edge with states above each line instead of beside |
| Last screen | `allow if {` with the three ways in as its body, closed by `}` — the rule the first screen defaulted |

## 4. The score

### The story

1. Once, every service carried its own if-statements about who may do what.
2. Every day those rules were rewritten in each language and nobody could say what had been decided, or why.
3. Until OPA took the decision out: your software asks with JSON, a Rego policy answers.
4. Because of that, platform and app teams share one policy system, decisions come from memory beside the app, and every decision is logged.
5. Until finally the same engine answers an API, a proxy, a Kubernetes admission and an AI agent's tool calls — and the answer can be more than yes or no.
6. Ever since, the default is false and the next line is yours: try it, ask, contribute.

Source sections cut or merged, and why:
- Hero logo + snippet + Evaluate → split: logo heads the gutter (beat 1), snippet becomes beat 2 (sentence 3).
- "Context-aware, Expressive, Fast, Portable" heading and intro paragraph → cut as a heading (four adjectives); its list sentence ("applications, proxies, Kubernetes…") moved into beat 5.
- Feature trio + video → beat 3 (sentence 4); video becomes two links.
- Logo wall, CNCF line, KubeCon box → merged into beat 6 (proof, sentence 6 lead-in).
- Three cards → beat 7, the ending.
- New: beat 4, the silent beat, the docs sentence about decisions beyond yes/no.

### Beats

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1–2 | promise | rule introduced: `default allow := false`; gutter lines 1–3, state false | the headline line of code, ~72px mono | right 40% and lower third | light | open | wide | 1.0 | gutter rule continues; line 4 `allow if {` sits at the bottom edge |
| 2 | 3 | show | one real rule evaluated: input → conditions → decision; each condition's gutter mark live | the rule with three marked lines | right of the decision, below | light (paper-2 band inside the gutter) | dense | close | 1.3 | decision value `true` points down the gutter to line 5 |
| 3 | 4 | orient | three conditions of the page's rule, each marked `true` | the three mono condition names stepping down | left, between steps (the stair) | light | open | medium | 1.0 | last condition's links; long gap |
| 4 | 5a | (silent) | state undefined: a single line, no mark yet | one sentence | everything else | light | silent | wide | 0.6 | sentence's last word drops into the hard cut |
| 5 | 5b | turn + peak | rule broken: gutter stops, code full width, denial at display size in red | the agent tool-call denials, display size | left of the denial, top band | dark | dense | close | 1.6 | hard cut back to light |
| 6 | 6a | prove | data: CNCF, 16 names, KubeCon — a ruled list, gutter back | the ruled mass of names | right third | light | dense-ish | medium | 0.8 | rule lines continue into the last rule |
| 7 | 6b | return | `allow if {` answered: three ways in, closed by `}` | `allow if {` at the first screen's size | right half | light | open | wide | 1.0 | `}` sits on the gutter and ends it; footer below |

Turn is beat: 5 (ground inverts, gutter stops, scale jumps)
Peak is beat: 5 (the denial set large; the one place red is big)
Silent beat: 4
First frame and last frame, as a pair: `default allow := false` (the rule with no body, nothing holds yet) ↔ `allow if { play_with_rego … }` (the body written; the rule is the visitor's to finish), both at the same size on the same gutter, the last closed by `}`.

### Space

Grid: container 1312 wide; lines: gutter rule at x=200 (states right-aligned to x=176), content edge at x=240, a second edge at x=760 for the right-hand column (decision / supporting).
Distance tiers (inside a unit / between units / between sections): 12px / 40px / 200–240px.
Type stance (one size / two far apart / calm headline) and the sizes: two far apart: display mono 72px (first and last frames; 96px for the denial at the peak) against 17/18px body and 15px mono; one middle size 28px for the condition names.
First screen: figure = `default allow := false`; emptiness = right 40% and below; order of seeing: the line of code, the mascot at the top of the rule, the definition sentence and the Playground button.

### Pictures

Medium and line: none generated. The only picture is OPA's own logo file. Code blocks are set in type.
Palette: logo slate (oklch ≈ 46% 0.015 210 / 62% 0.025 215), paper, ink, green for true, brick for false.
Crop and frame: code flat, true scale, captioned by file name; no window chrome.
Never in them: faces, other organisations' logos, screenshots.

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| | | | |

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | not run, packet ready | | | |
