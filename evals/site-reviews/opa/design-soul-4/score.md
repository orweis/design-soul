# Score: Open Policy Agent (openpolicyagent.org home page)

Opens with: a working tool (the first policy, evaluated for real), under a short promise
Body: story with a list inside (the four integration examples are a list of peers, carried as one beat of the story)
Scope: rebuild
Copy: may be rewritten; the owner's own sentences are kept where they exist (lede, feature lines, docs sentences), legal text verbatim

## 1. Look

`look.js` on the live page: 2.9 screens, 5 sections, value range 0.03 (white all the way), density range 0.19, one ground change (the grey footer), centred text share 0.24, type families system-ui + SFMono. The first screen is a split: logo-and-lede centred on the left, a live Rego snippet on the right, then a peach KubeCon banner, a two-row logo wall and the CNCF line. Below: three clip-art icon paragraphs beside a YouTube embed in a blue box, a heading "Context-aware, Expressive, Fast, Portable", four tabs of live examples (only the first visible), three equal cards. The page is honest and useful, and it is a stack: every section the same weight, the strongest material (the four integration examples) hidden behind tabs.

### Material (ten facts, no adjectives)

1. OPA decouples policy decision-making from policy enforcement: software queries OPA with structured data (JSON) as input, and OPA returns a decision. (docs intro)
2. A decision is any JSON value, "not limited to simple yes/no or allow/deny answers". (docs intro)
3. Policies are written in Rego (pronounced "ray-go"), a declarative language; OPA is pronounced "oh-pa". (docs intro)
4. `default allow := false`: the rules start from no. Every example on the home page opens with it or with a `deny contains msg` set.
5. The home page's first policy, `package payments`, allows a transaction of 950 for an open account with low risk; the real Playground returns `{"allow": true}`, and for 1200 returns `{"allow": false}`. (evaluated through play.openpolicyagent.org/v1/data, the service the site's own Evaluate button calls)
6. The same engine decides at four layers shown on the home page: applications via SDKs or the REST API, Envoy at the proxy, Kubernetes admission, and AI agent tool calls.
7. The agent example's decision is a set of reasons: `["Tool Bash is not allowed", "WebFetch can only load from HTTPS URLs"]` for a Bash call and an http:// WebFetch. (Playground, 10 Dec 2026)
8. In the agent docs' own terms, the harness is the Policy Enforcement Point (PEP) and OPA is the Policy Decision Point (PDP).
9. OPA operates on pre-loaded, in-memory data, and generates audit trails so decisions can be replayed. (home page feature text)
10. OPA is a Cloud Native Computing Foundation Graduated project, Apache 2.0, a Series of LF Projects, LLC. (home page footer)

Native object: a decision: one query, one JSON input, a Rego policy, one JSON answer.
Its states: allowed (`true`), refused (`false`), refused with reasons (a set of messages), empty set (nothing to refuse), undefined.
The sentence only they say: "OPA decouples policy decision-making from policy enforcement." And its sibling in the agent docs: "The harness is the Policy Enforcement Point (PEP)... OPA, the Policy Decision Point (PDP)."

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The helmet mark and "Open Policy Agent" wordmark (real PNGs) | carry in the header; the mark returns at the seam as OPA's side |
| The working first policy with Evaluate / Edit / Open in Playground, top right of the first screen | amplify: it becomes the figure; Evaluate calls the same Playground API live; the input amount is editable; Playground link kept |
| The owner's lede "OPA is a policy engine that streamlines policy management across your stack…" | carry as the lede under a new headline |
| Community survey bar (orange, top) | carry, same place, OPA's orange |
| KubeCon + CloudNativeCon NA 2026 schedule link | carry as one line below the first screen's figure, beside the logos (was a peach box there) |
| Sixteen organisation marks (real SVGs from the site) | carry, still, one calm row at the foot of the first screen, unlabelled exactly as the site shows them |
| CNCF Graduated line and CNCF mark | carry under the marks and again in the footer |
| Developer Productivity / Performance / Audit & Compliance paragraphs | carry the owner's sentences; retire the three clip-art icons, replaced by each claim drawn as a crossing of the seam (who asks, who decides) |
| OPA Introduction video (Charlie Egan, OPA maintainer) and the Maintainer Track Session link | carry as the real thumbnail linking to YouTube, beside the three claims |
| The four tabbed live examples (API, Envoy, Kubernetes, Agent Tool Calling) | amplify: untabbed, all four shown down the seam; the fourth becomes the peak and can be worked |
| "Context-aware, Expressive, Fast, Portable" heading and its paragraph | merge: the paragraph's list of places (applications, proxies, Kubernetes, CI/CD, API gateways) becomes the layers beat's heading copy; the four-adjective heading is cut |
| Three cards: Rego Playground / OPA Slack Community / Contribute to OPA | carry the three doors with their own words, as the ending |
| Header controls: Docs, Resources, Projects, Ecosystem, Play, GitHub, Slack, theme toggle, Search, Ask AI | carry every one: links as links, theme toggle working, Search and Ask AI as links into the live docs (their widgets cannot run in a concept) |
| Footer legal text | carry verbatim |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| "OPA is a policy engine that streamlines policy management across your stack for improved development, security and audit capability." | home page | 10 Dec 2026 |
| "OPA decouples policy decision-making from policy enforcement." | /docs | 10 Dec 2026 |
| "Policy decisions are not limited to simple yes/no or allow/deny answers." | /docs | 10 Dec 2026 |
| "Today policy is often a hard-coded feature of the software service it actually governs." | /docs/philosophy | 10 Dec 2026 |
| PEP / PDP wording for the harness and OPA | /docs/agent-tool-calling | 10 Dec 2026 |
| The five policies and inputs (payments, application.authz, envoy.http.public, kubernetes.validating.existence, coding.tools) | home page and its Playground links | 10 Dec 2026 |
| Results: payments `{"allow": true}` (950), `{"allow": false}` (1200); authz `{"allow": false}`; envoy `true`; kubernetes `["Costcenter must start `cccode-`; found `engineering`"]`; coding.tools `["Tool Bash is not allowed", "WebFetch can only load from HTTPS URLs"]` | play.openpolicyagent.org/v1/data, run by me | 10 Dec 2026 |
| Developer Productivity / Performance / Audit & Compliance sentences | home page | 10 Dec 2026 |
| "Applications can directly integrate with OPA using the SDKs or REST API…" and the Envoy/Kubernetes/agent tab texts as used | home page, /docs/agent-tool-calling | 10 Dec 2026 |
| OPA Introduction video, Charlie Egan, OPA maintainer (thumbnail caption) | YouTube embed NF0VXAqJH8E on home page | 10 Dec 2026 |
| Maintainer Track Session from KubeCon | home page link (YouTube XtA-NKoJDaI) | 10 Dec 2026 |
| OPA at KubeCon + CloudNativeCon North America 2026 | home page banner → /events/2026-kubecon-na | 10 Dec 2026 |
| The 2026 OPA Community Survey is open | home page bar → /survey | 10 Dec 2026 |
| Sixteen organisation marks | home page (unlabelled there; left unlabelled here) | 10 Dec 2026 |
| CNCF Graduated; Apache 2.0; LF Projects text | home page footer | 10 Dec 2026 |

No numbers that change (stars, downloads) are used.

## 2. The idea

The one fact true here and of no rival: OPA is a general-purpose decision point that is the same engine at every layer (app, proxy, cluster, agent) and its answer is any JSON. Cedar answers allow/deny for applications; Kyverno lives in Kubernetes; OpenFGA answers relationship checks. None of them sits beside all four layers with one language.

| Candidate (truth → what the page does) | Kind: layout / material / behaviour | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. Decision is split from enforcement → one seam down the page: who asks on the left, OPA's answer on the right, at every layer. | layout (+ one drawing) | "The page is cut by one line. Your software is on one side, OPA's answer on the other, and each section is another layer of your stack crossing it." | Cedar fits the split but not the four layers or the reasons-as-answer; Kyverno fits only one row | 9 (table: rows across the seam; button: Evaluate sits on the seam; quotation: the owner's lines sit on the ask side; number: the input value is editable; empty state: the decision side before OPA is empty; picture: the decision diagram; break: the query crossing; footer: CNCF on the decision side, legal on the ask side; phone: the seam turns horizontal; last screen: the visitor on the ask side) |
| B. Every answer is JSON → every section is a query and its value: headings are queries, the text is the result. | material | "Each section heading is a question to OPA, and the section is its answer." | Fits any JSON API; slides into the file/log habit | 6 |
| C. Policy is lifted out of the code → a wide gutter divides your software from its rules; features cross it. | behaviour | "The rules have been taken out of the code and set apart." | Fits Cedar, any authz service | 6 |

This skill's habits the chosen idea uses, and the subject's reason for each:
- Code shown as evidence: yes, but it is the subject's own working policies, evaluated live; prose, headings and navigation are in a text face, mono only for Rego, JSON and results.
- A vertical line: yes, but not on the left edge and with no dots. It is the PEP/PDP boundary the docs draw, set at the 5/12 line; things cross it.
- No dark cut (the only ground change I add is a pale tint at the peak). No giant word. No struck list. Pictures: the real video thumbnail, the logos, the mark, and the decision diagram drawn in code.
- Hallmark "Spent" check: "a hue picked for the category (blue for software)": the blue is OPA's own `--ifm-color-primary-dark` #306cce, kept from the Keep list. "Mono labels": avoided; the seam labels are in the text face.

Two-frame sketches made for: A (the stack across a seam) and C (the gutter). `design-soul-4/sketches/`.
Chosen, and what it did with the middle frame: A. In C's middle frame the three feature lines split across a gutter and said nothing new; the gutter was decoration. A's middle frame turned the hidden tabs into four layers with four real answers, and the answers change kind as you go down (true, false, a message, a set of reasons), which is a sequence by itself. A's sketch had dots on the line; they are removed.

## 3. The rules

- Shape: the seam, one vertical hairline at 5/12 of the width (moved from 7/12 at build: the decide side holds the code and needs the room), from first screen to footer. Left of it: what asks and enforces (your service, the proxy, the cluster, the agent, the visitor). Right of it: what OPA decides (policy, decision).
- Behaviour: things cross the seam. A query crosses rightwards as a short arrow; the answer comes back on OPA's side in the signal colour. Every section's hand-over is a crossing.
- Limit: one text family (Public Sans, the US government's open face, chosen because policy is an institution's word and the face reads as plain administration; Hallmark has no theme using it) and one mono (JetBrains Mono) for Rego, JSON and results only. Ink, paper, OPA blue, one refusal red. No cards, no icons, no shadows, no gradients, no dark band, no carousel.
- Signal: OPA blue (#306cce, darkened to #2a62bd for contrast) means OPA allowing (`true`) and is the colour of the Evaluate control that asks; refusal red #b3261e only for a deny reason or `false`. Links are ink, underlined; the three doors at the end are blue because each is an answer.
- Voice: plain, present tense, OPA's docs voice, the asking side and the answering side named. "Your service asks. OPA decides. Your service enforces." used once, as the hand-over sentence of the orient beat.
- The one place the rules break: the peak (agent tool calls). The refusal reasons cross the seam and run the full width, at display size: the only time OPA's answer is set on the asking side.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | headline on the ask side; the real payments policy and its live decision on the decide side; the seam between them with the query arrow crossing |
| Navigation and its smallest control | the nav sits on the decide side of the seam (right), the mark on the ask side; the theme toggle is labelled as a state, light/dark |
| Where-you-are marker (long pages) | the seam carries the layer names at each crossing (application, proxy, cluster, agent) as small labels on the line |
| Section headings | on the ask side, hanging from the seam's left gutter; never centred |
| Break between sections | the query arrow crossing the seam, then space |
| List or table row | a layer = one row across the seam: name and enforcement point left, policy and answer right |
| Buttons and links | Evaluate sits on the seam, arrow pointing right; links ink underlined, focus ring in OPA blue |
| Numbers and data | the input amount 950 is an editable number on the ask side; the decision is the only blue text |
| Pictures | the video thumbnail sits on the ask side (people talking about OPA); the diagram is the seam itself |
| Quotations and proof | the owner's feature sentences are split across the seam (who asks / what OPA does); marks in one still row under the first screen |
| Footer | CNCF graduated on the decide side, legal text on the ask side, the unofficial line last |
| Phone layout | the seam turns horizontal: ask above, a short downward arrow, answer below |
| Last screen | the visitor stands on the ask side ("Write your first policy"); the three doors are answers on the decide side |

## 4. The score

### The story

1. Once policy was written inside each service as code, "a hard-coded feature of the software service it actually governs."
2. Every day each layer (the app, the proxy, the cluster) re-implements its own rules its own way.
3. Until OPA takes the decision out: your service sends JSON, OPA answers with JSON, your service enforces.
4. Because of that the same language decides at every layer: an API call, an Envoy request, a Kubernetes admission; and the teams split the work, decisions are fast in memory, and every one is logged.
5. Until finally the answer is more than yes or no: an AI agent's tool calls come back with the reasons they are refused, and you can change the calls and watch.
6. Ever since, the first policy is yours to write: Playground, Slack, GitHub.

Source sections cut or merged, and why:
- "Context-aware, Expressive, Fast, Portable" heading cut (four adjectives); its paragraph merged into beat 4's introduction.
- "The examples below are interactive!" instruction merged into the Evaluate control's label.
- The tab strip cut: all four examples shown in sequence.
- Three icon paragraphs + video box merged into one "prove" beat across the seam.
- KubeCon peach box compressed to one line in the first screen's foot.

Reference blocks: the logo wall is compressed into one still row at the foot of the first screen (where it was). The four examples are carried in the idea's shape (a layer per row across the seam). Legal text moved to the footer as before.

### Beats

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 3 | promise + tool | seam introduced; one query crosses, answer `{"allow": true}` in blue | the headline, with the payments policy and its answer opposite | upper right, beside the seam above the policy | paper | open | medium | 1 | the marks row sits across the seam at the foot |
| 2 | 1, 2 | orient | the decide side is empty: policy still inside the code | one sentence on the ask side | the whole decide side | paper | silent-open | wide | 0.6 | the line "Your service asks. OPA decides. Your service enforces." ends with the arrow crossing |
| 3 | 4 | show (list of peers) | three layers cross the seam; answers `{"allow": false}`, `true`, then a message | each row's answer | right margin of each row and row gaps | paper | dense | close | 1.6 | Kubernetes row's message ends long and leans into the next |
| 4 | 5 (lead-in) | silent beat (revision: merged into the head of beat 5) | the seam alone with one sentence on it | "Policy decisions are not limited to simple yes/no or allow/deny answers." | everything around it | paper | silent | wide | 0.6 | the sentence sits on the seam, the peak's tint starts right under it |
| 5 | 5 | peak (turn just before it) | rule broken: refusal reasons cross to the ask side, full width, large; the tool calls can be toggled and re-evaluated | the two refusal reasons | below the tool-call list | pale OPA blue tint | full | close | 1.2 | the tint stops at a hard edge (the one cut) |
| 6 | 4 | prove | the owner's three claims split across the seam; video on the ask side | the video thumbnail | right of the claims | paper | medium | medium | 1 | the KubeCon session link crosses the seam |
| 7 | 6 | return | first frame answered: visitor on the ask side; three doors as answers | the headline "Now write the first policy for your own software." at hero size | lower right under the doors | paper | open | wide | 0.8 | footer |

Turn is beat: 3→4 (the Kubernetes row). Kind of turn: the thing held back. Until the Kubernetes row every answer is a boolean; from there the answer is a sentence, then a set of sentences.
Peak is beat: 5. Kind of peak: the one thing the visitor can work (the agent's tool calls, evaluated live), plus the rule break.
Silent beat: 4 (draft). In the revision the silent beat is merged into the peak's opening: the sentence heads the tinted band with nothing beside it.
First frame and last frame, as a pair, at the same weight: first: "Open Policy Agent decides for your software, at every layer of the stack." with OPA's answer on the right. Last: "Now write the first policy for your own software." at the same size and same position, the right side holding three answers (Playground, Slack, GitHub) where the first had one.

### Space

First-screen studies made (three arrangements), and the one chosen: `studies/s1` (headline left, policy right of the seam, marks across the foot), `s2` (headline across the top, the decision drawn across the bottom: five masses, dispersed), `s3` (small headline, the answer set huge on the right: a clear figure but the giant-word habit). Kept s1, with the answer enlarged from s3 to 36px (not giant), and the policy dropped so its answer sits level with the Evaluate button on the ask side, which put the one emptiness in the upper right, beside the seam, from the header down to the policy.
Grid: ask | crossing | decide = 5fr | 128px | 7fr. Three vertical lines: the ask edge (64px), the seam, the decide edge (seam + 64px).
Distance tiers (inside a unit / between units / between sections): 8 / 24 / 64-112, beats 160 (20x the unit tier).
Type stance (one size / two far apart / calm headline) and the sizes: calm headline. 48px headline, 34px section heads, 17px body, 13px code, the answer 36px in mono. Public Sans and JetBrains Mono, ligatures off in code.
First screen: figure is the headline mass with the answer opposite it across the seam; emptiness upper right; order: headline, answer, Evaluate and the input, the marks.

### What the visitor is shown

The one picture only this subject could have: the decision itself drawn as the page's structure: query in, policy, answer out, across the PEP/PDP seam, with real policies and real answers from the Playground.
Real views of the thing itself, and where each sits: the payments policy and live result (first screen); the API, Envoy, Kubernetes and agent policies with their real outputs (beats 3 and 5); the OPA Introduction video thumbnail (beat 6).
Proof marks kept (logos, badges, faces), as real files: sixteen organisation SVGs, CNCF mark, OPA mark and wordmark PNGs, the maintainer's face in the real video thumbnail.
Medium and line: HTML type and one hairline; arrows are the seam's own short strokes. No generated pictures.
Palette: paper #fcfcfb, ink #1d2327, OPA slate #566366 (from the mark), OPA blue #306cce, refusal red #b3261e, peak tint #ebf2fc (OPA's own contrast background).
Crop and frame: code at true size, unframed except a single paper-tint field; thumbnail at 16:9, unframed.
Never in them: generated faces, redrawn logos, fake screenshots, invented outputs.

## 5. Build

Rough pass (whole page, real headings, blocks at true size): what the strip showed, what moved: `studies/rough-*`. The strip moved (open, open, dense, dense, silent, tint, medium, open) but three things were wrong. (1) Every ask column was drawn in a box: a class clash with the header's "Ask AI" button; renamed. (2) The three layer rows were the same height on the same pitch: frames 3 and 4 interchangeable. I tightened the first two rows, opened a gap before Kubernetes and set its answer in the text face at 28px, so the turn (the first answer that is a sentence) shows as a change of scale. (3) The query arrow in the first screen pointed at blank space; Evaluate moved to the ask side (the asker sends) and the answer was dropped level with it. Also: a 304px dead band above the silent sentence closed to 96px; the silent sentence moved to the decide side (it is OPA's sentence), leaving the ask side as its field.
Builder, and its findings that were overridden: Hallmark 2.0.0, custom route (no deal). Stamp and critique lines at the top of `after4/style.css`. Its scaffold tokens were not imported; the page carries its own tokens at :root and the Floor's base rules (overflow-x clip, focus-visible, reduced motion, tokens-only colour).

| Builder finding | Why the subject wins |
|---|---|
| FAIL 19 buzzword "streamlines" | the owner's own lede sentence, kept verbatim |
| FAIL 58 183 words on one screen (frame 3, the layers) | the words are real policies and inputs shown as evidence; builders.md: code shown as evidence is a picture |
| FAIL 58 hero carries 3 text blocks before its actions | the third block is the working input form: the tool is the hero |
| WARN 58 h1 13 words, hero paragraph 19 words | the h1 carries the idea's two facts (decides; every layer); the paragraph is the owner's |
| REFLEX 39b inputs 36px | app-UI controls inside a working form; Evaluate buttons are 44px |
| REFLEX 49b KubeCon link wraps at 320px | the owner's event title; wrapping is acceptable |
| REFLEX 77 thin sections (beat 2, silent beat) | planned: the empty decide side is the "before OPA" state; the silent beat is one sentence |
| REFLEX 78 section heads 34px under a 48px hero | calm-headline stance from the score |
| WARN F1 straight quotes | they are JSON |
| Fixed: focus ring on the orange bar, skip link offset, meta description, pure white, 22 off-scale spacings, disabled state, eyebrow above the peak heading, unthemed selection/scrollbar/caret, section labels promoted to h3 | |

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| rough | four masses: boxed ask columns made every block a card | moves, but frames 3 and 4 identical; dead band before the silent beat | class clash fixed; layer rows varied; gap closed; silent line moved to the decide side |
| 2 | headline left, policy right, answer floating mid-right; arrow pointing at nothing | as rough, minus the boxes | Evaluate moved to the ask side; answer aligned with it; logos re-weighted per mark; ligatures off |
| 3 (final) | two masses: headline left, policy and answer lower right; quiet upper right | frame 1 open, 2 open, 3-4 dense (layers), 5 tint (peak), 6 the full-width refusal and the claims, 7 the ending. Turn: Kubernetes row (frame 4). Peak: frame 5-6. One ground change (the peak tint). | phone: removed the desktop offset that left a blank screen under the form; marks no longer collide at 390 |

Readings at the end: consolidation 0.31, largest quiet rectangle 0.21, 2 masses, display:body 3.7, 7 type sizes on the first screen (13-48; the mono sizes inflate it), value range 0.04, density range 0.16, 1 ground change, section height variation 0.57, left edges [3,1,2,2,2,3,5] (frame 7: ending + footer, where the door icons add an edge), no dead gaps, no phone overflow. The phone header is one row of 60px; look.js reports 113px because it counts the survey bar above it.

Self-check (not fresh eyes; questions 2, 3, 6, 7 read cold from the strip):
- Reach: the seam is visible in frames 1 to 6 and in the ending; frames 3 and 4 still read alike even after the change.
- Figure: frame 1 yes (headline vs answer); frame 3 none dominant (two equal rows); frame 6 the red refusal lines.
- Tempo: moves; the peak is findable without reading (the only tint and the only full-width red); the turn is not findable without reading.
- Ending: same headline size and position as the first frame, but the right side (three doors) is lighter than the policy it answers; it shares its frame with the claims above.

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | composed (overall 6; old vs new: much better) | (1) fill frame 2's empty right column with the hero's request as stations on the spine, and keep the spine unbroken beside the three examples; (2) make the examples an escalating series in one verdict style, fix the Kubernetes backticks, move the orphaned "not limited to yes/no" line to head the agent band, fix the wrapped WebSearch field; (3) close the sag after the peak (video and benefits shorter or moved) and end on a starter policy, not a link list | the hero's live evaluation | see "Revision" below |

### Revision (round 1)

Draft captures kept in `design-soul-4/draft/`. First screen first, protecting the live evaluation: inputs, Evaluate, the arrow and the large answer are unchanged.

Taken:
- First screen: the helmet mark (the real PNG, 132px) now stands at the top of the decide side, in the block the critic read as waiting; it restores the old page's large mark. The policy is now editable (a textarea over a highlighted copy), which restores the old page's Edit; Evaluate sends whatever is typed and derives the query from the package line. KubeCon link moved into one line with the CNCF line under the marks (CNCF on the ask side, KubeCon on the decide side). The theme control is now an unboxed text button, "Dark mode", with aria-pressed; Search and Ask AI keep their boxes.
- Change 1: beat 2's decide side holds three stations from the hero's own request (input JSON, `data.payments`, `{"allow": true}`), with an arrow in across the seam and an arrow back out. The layers intro's decide side holds the owner's sentence about where OPA runs. Each layer row now draws its own seam segment, so the line is continuous beside all three examples.
- Change 2: examples reordered Envoy (`true`), application (`{"allow": false}` with its reason line), Kubernetes (a list of messages). All three answers are now in the same mono style and size; the Kubernetes answer is no longer in the text face. The silent beat is gone: its sentence now heads the peak band at display size. WebSearch row: the query moved to its own line under the label, so the results field stays beside its label.
- Change 3: the benefits are cut to one sentence each (owner's words, shortened by cutting only), the video is narrower with a play mark in its caption, the crossing arrow was removed from that beat. The ending's right side is now a starter policy (`package mine` / `default allow := false`), editable and evaluated live (`{"allow": false}`, checked through the Playground), with Open in Playground; Slack and contributing are one line of links set next to their labels. The coloured Slack and GitHub icons left the ending.
- Lost items: syntax highlighting restored as weight and one slate tone (keywords heavier, strings and numbers slate, comments muted) on every code block.

Declined, in part:
- "Set every verdict in one monospace style at one size": taken for the examples; the hero's answer stays large (the critic's protected thing) and the peak's refusal reasons stay large in the text face, because that is the page's one rule break.
- "Fix the Kubernetes backticks": the backticks are part of the string OPA returns (`sprintf` in the policy writes them). Removing them would show an answer OPA did not give; they are now set in mono, where they read as characters.
- "Order them so the verdict grows from a boolean, to a boolean with a reason": the reason line under the application answer is my sentence, not part of OPA's output, so the series is boolean, object with false, list; I did not add a reason to OPA's output.
- "Move the video and benefits up beside frame 2": frame 2's right column now carries the stations; the benefits were shortened in place instead.
- Tabs (listed as lost): not restored; showing all examples is the idea's middle frame.
- The video thumbnail's baked-in lower third and townscape are YouTube's real frame; not altered.
- Header boxes for Search and Ask AI kept, as on the old page.


Run 4 (revision): consolidation 0.27, largest quiet rectangle 0.18, 2 masses, value range 0.04, density range 0.12 (lower than before: frame 2 is no longer a void), 1 ground change, section height variation 0.44, left edges [3,2,2,2,2,3,2] (worst frame now 3), no dead gaps, no phone overflow. Strip: the stations fill frame 2; the peak band opens with the "not limited" line; frame 6 is shorter; frame 7 holds the starter policy opposite the ending headline.

## 8. Finish and summary

True / Kept / Readable / Whole, with what was found:
- True: every quoted sentence is the owner's (home page, /docs, /docs/philosophy, /docs/agent-tool-calling). Every answer on the page was returned by play.openpolicyagent.org/v1/data for the input shown, and the page asks the same service again when Evaluate is pressed (checked: 1200 returns `{"allow": false}`; no Bash, https URL and WebSearch with 25 results returns `["WebSearch cannot load more than 10 results"]`; with 5 results, the empty set). Two short explanations were written by me ("Alice is not the owner, and no method was sent." "A GET to the root path is public, whoever sends it."): both follow from the policy and input shown. No numbers that change. No drawings, no made pictures, no redrawn logos.
- Kept: every Keep item present. The sixteen marks are in the first screen's foot, as before (the second row now sits at the fold line at 1440x900, slightly lower than on the old page). The tabs are gone: all four examples are shown. The three icon images are retired, replaced by the seam crossing. "Get started" kept as the owner's link label.
- Readable: body ink on paper well over 4.5:1; refusal red #b3261e on paper and on the peak tint over 4.5:1; focus ring visible on every control including the orange bar; headings in order (h1, h2, h3); reduced motion: there is no motion. Phone: no overflow, header one row, all links in the menu, tap targets 44px on buttons, 36px on form fields.
- Whole: renders from its own folder; fonts from Google Fonts; the Evaluate buttons need the network (the Playground); without it the page shows the recorded answers and says the Playground could not be reached.

The idea in one sentence: OPA splits the decision from the software that enforces it, so the page is cut by one seam: what asks on one side, OPA's answer on the other, at every layer of the stack.
Rules: shape, the seam at 5/12; behaviour, the query crosses it as an arrow; limit, one text face and one mono, ink, paper, OPA blue, refusal red, no cards, icons, shadows or gradients; signal, blue is OPA allowing and red is OPA refusing; voice, OPA's docs voice: "Your service asks. OPA decides. Your service enforces."
Story: once policy lived inside each service; every day each layer rewrote it; until OPA took the decision out; because of that one language decides at every layer (application, Envoy, Kubernetes); until finally the answer is more than yes or no (the agent's refused tool calls, which the visitor can change and re-evaluate); ever since, the first policy is yours to write. Turn: the Kubernetes row (the thing held back: the answer becomes a sentence). Peak: the agent tool calls (the one thing the visitor can work, and the one rule break: the reasons run full width across the seam).
Kept, cut or merged, and why: kept every control, the survey bar, the KubeCon link, the sixteen marks, CNCF, the owner's lede and feature sentences, the video (now its real thumbnail as a link, not an embed), the three community doors and the legal text. Cut the four-adjective heading and the tab strip (all examples shown instead). Merged the icon paragraphs with the video into one "prove" beat; retired the clip-art icons.
What fresh eyes said, and what changed: round 1 said composed, overall 6, much better than the old page; protect the hero's live evaluation. Changes taken: stations in frame 2 and a continuous seam; an escalating example series in one verdict style; the silent line moved to head the peak; the post-peak beat shortened; the ending is now an editable starter policy evaluated live; restored the large helmet mark, editable Rego and highlighting. Declined: the backticks (they are OPA's real output), shrinking the hero and peak answers, the tabs. A second critic has not yet seen the revision.
Made pictures and their prompts: none. Real files only: OPA mark, sixteen organisation SVGs, CNCF SVGs, GitHub and Slack PNGs, the YouTube thumbnail of the OPA Introduction.
Not checked, placeholders, and what I am unsure of: one round of fresh eyes only, the second critic has not seen the revision; the Rego highlighter is a regex, not a parser; the Search and Ask AI controls link to the docs instead of opening their widgets (pagefind and kapa cannot run in a concept); the dropdown lists under Resources and Projects hold only the links found in the home page markup, and the live menus may have more; the theme toggle stores a choice in localStorage; screen-reader pass not done; no test in Safari or Firefox; the logos are unlabelled as on the old page, and I did not verify every organisation against ADOPTERS.md (eleven of sixteen appear there by name match; Allstate, Bankdata, Bloomberg, SugarCRM and Zalando did not match); the agent example's third tool call (WebSearch) is taken from the agent docs page, not the home page.
