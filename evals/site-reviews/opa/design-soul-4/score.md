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
- A vertical line: yes, but not on the left edge and with no dots. It is the PEP/PDP boundary the docs draw, set at the 7/12 line; things cross it.
- No dark cut (the only ground change I add is a pale tint at the peak). No giant word. No struck list. Pictures: the real video thumbnail, the logos, the mark, and the decision diagram drawn in code.
- Hallmark "Spent" check: "a hue picked for the category (blue for software)": the blue is OPA's own `--ifm-color-primary-dark` #306cce, kept from the Keep list. "Mono labels": avoided; the seam labels are in the text face.

Two-frame sketches made for: A (the stack across a seam) and C (the gutter). `design-soul-4/sketches/`.
Chosen, and what it did with the middle frame: A. In C's middle frame the three feature lines split across a gutter and said nothing new; the gutter was decoration. A's middle frame turned the hidden tabs into four layers with four real answers, and the answers change kind as you go down (true, false, a message, a set of reasons), which is a sequence by itself. A's sketch had dots on the line; they are removed.

## 3. The rules

- Shape: the seam, one vertical hairline at 7/12 of the width, from first screen to footer. Left of it: what asks and enforces (your service, the proxy, the cluster, the agent, the visitor). Right of it: what OPA decides (policy, decision).
- Behaviour: things cross the seam. A query crosses rightwards as a short arrow; the answer comes back on OPA's side in the signal colour. Every section's hand-over is a crossing.
- Limit: one text family (Public Sans, the US government's open face, chosen because policy is an institution's word and the face reads as plain administration; Hallmark has no theme using it) and one mono (JetBrains Mono) for Rego, JSON and results only. Ink, paper, OPA blue, one refusal red. No cards, no icons, no shadows, no gradients, no dark band, no carousel.
- Signal: OPA blue #306cce means "OPA's answer" (decision values, and the Evaluate control that asks for one). Refusal red #b3261e only for a deny reason or `false`. Links are ink, underlined.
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
| 1 | 3 | promise + tool | seam introduced; one query crosses, answer `{"allow": true}` in blue | the payments policy and its answer, right | lower left under the headline, to the marks | paper | open | medium | 1 | the marks row sits across the seam at the foot |
| 2 | 1, 2 | orient | the decide side is empty: policy still inside the code | one sentence on the ask side | the whole decide side | paper | silent-open | wide | 0.6 | the line "Your service asks. OPA decides. Your service enforces." ends with the arrow crossing |
| 3 | 4 | show (list of peers) | three layers cross the seam; answers `{"allow": false}`, `true`, then a message | each row's answer | right margin of each row and row gaps | paper | dense | close | 1.6 | Kubernetes row's message ends long and leans into the next |
| 4 | 5 (lead-in) | silent beat | the seam alone with one sentence on it | "Policy decisions are not limited to simple yes/no or allow/deny answers." | everything around it | paper | silent | wide | 0.6 | the sentence sits on the seam, the peak's tint starts right under it |
| 5 | 5 | peak (turn just before it) | rule broken: refusal reasons cross to the ask side, full width, large; the tool calls can be toggled and re-evaluated | the two refusal reasons | below the tool-call list | pale OPA blue tint | full | close | 1.2 | the tint stops at a hard edge (the one cut) |
| 6 | 4 | prove | the owner's three claims split across the seam; video on the ask side | the video thumbnail | right of the claims | paper | medium | medium | 1 | the KubeCon session link crosses the seam |
| 7 | 6 | return | first frame answered: visitor on the ask side; three doors as answers | the headline "Write your first policy." at hero size | lower right under the doors | paper | open | wide | 0.8 | footer |

Turn is beat: 3→4 (the Kubernetes row). Kind of turn: the thing held back. Until the Kubernetes row every answer is a boolean; from there the answer is a sentence, then a set of sentences.
Peak is beat: 5. Kind of peak: the one thing the visitor can work (the agent's tool calls, evaluated live), plus the rule break.
Silent beat: 4.
First frame and last frame, as a pair, at the same weight: first: "Open Policy Agent decides for your software, at every layer of the stack." with OPA's answer on the right. Last: "Write your first policy." at the same size and same position, the right side holding three answers (Playground, Slack, GitHub) where the first had one.

### Space

(filled in step 5)

### What the visitor is shown

The one picture only this subject could have: the decision itself drawn as the page's structure: query in, policy, answer out, across the PEP/PDP seam, with real policies and real answers from the Playground.
Real views of the thing itself, and where each sits: the payments policy and live result (first screen); the API, Envoy, Kubernetes and agent policies with their real outputs (beats 3 and 5); the OPA Introduction video thumbnail (beat 6).
Proof marks kept (logos, badges, faces), as real files: sixteen organisation SVGs, CNCF mark, OPA mark and wordmark PNGs, the maintainer's face in the real video thumbnail.
Medium and line: HTML type and one hairline; arrows are the seam's own short strokes. No generated pictures.
Palette: paper #fcfcfb, ink #1d2327, OPA slate #566366 (from the mark), OPA blue #306cce, refusal red #b3261e, peak tint #ebf2fc (OPA's own contrast background).
Crop and frame: code at true size, unframed except a single paper-tint field; thumbnail at 16:9, unframed.
Never in them: generated faces, redrawn logos, fake screenshots, invented outputs.
