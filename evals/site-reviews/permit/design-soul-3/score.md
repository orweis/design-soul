# Score: Permit.io home page

Kind of page: narrative
Copy: may be rewritten (unofficial concept), but every claim stays inside the True list below

## 1. Look

Captured `https://www.permit.io` with look.js on 2026-12-10 (`design-soul-3/before-*`). 16.1 screens, 14 sections, dark navy throughout (value range 0.19), 14 boxes in the first two screens, six rows of equal cards, three families (Manrope, IBM Plex Mono, Rajdhani). The first screen is a painted Akita in front of a castle town with the headline over the sky and two buttons floating on the right. After that the page is the developer-tool uniform: dark ground, purple gradient headline words, glowing painted panels beside text, card grids, "Book a demo / Talk with our engineers" repeated about twelve times.

### Material (ten facts, no adjectives)

1. `permit.check(user, action, resource)` is the whole enforcement call. It returns `true` or `false`. (docs, permit.check())
2. A decision has a subject, an action, a resource, a reason and a place it was decided. The home page prints one: `agent:invoice-assistant for user:dana@example.com · approve · invoice:8841 (tenant: example-co)` → ALLOW, "dana is finance-approver on example-co; amount 4,200 is under her 10,000 limit", decided by "PDP in your VPC".
3. The policy decision point (PDP) runs in the customer's network, next to the service that asks. OPAL keeps it up to date.
4. Every decision is logged with its reason and can be forwarded to a SIEM.
5. RBAC, ABAC and ReBAC (and PBAC) are written against one check API.
6. Policy is edited in a no-code editor or as code in Git; Git stays the source of truth.
7. It is built on OPA, Cedar and OPAL. OPAL is open source (github.com/permitio/opal, 5.5k stars on the page badge).
8. Agents are subjects. An agent gets a subset of a human's permissions; revoke the human and the agents acting for them stop. One agent action meets four checks: MCP gateway, API gateway, application, database.
9. Nexus PDP, one 2 CPU pod, October 2026: P99 RBAC check 5.6 ms, P99 three-hop ReBAC check 11.3 ms, 658 RBAC checks/s.
10. Community plan is free forever: 1,000 MAU, 20 tenants, all authorization models; "No Blackout Features": every feature is open on every tier.

Native object: the decision. One question (can this subject do this action on this resource, right now?) and its answer with the reason attached.
Its states: asked (pending), ALLOW, DENY, held for a human approver (Software Factory checkpoints).
The sentence only they say: "Authentication says who. Permit decides what." Runner-up: "Never build permissions again."

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The Akita mascot (logo head, the painted dog with the violet collar and check-mark tag, guarding a place) | **Amplify**: the dog is the guard at the door. It opens the page facing you, and closes it walking through the gate. Same real paintings, larger share of the first and last screens than any other picture. |
| The logo file (Akita head) and the name set in type | Carry, top left, real SVG. |
| Violet as Permit's colour (collar, buttons, headline words) | Carry, but narrowed: violet now means one thing, "a decision was made here". |
| The orange "Book a demo" button | Carry as the one human-contact action (top right and end). |
| The example decision record (subject / action / resource / reason / decided by) | **Amplify**: it becomes the shape of every section. |
| "Authentication says who. Permit decides what." | Amplify: the line of the second beat. |
| Four enforcement points for one agent action | Carry, made the turn. |
| Nexus PDP numbers with their date and method | Carry, with the date. |
| Customer logos row | Carry, real SVG files, one quiet row, no pills. |
| SOC 2 Type II / open standards / every decision logged strip | Carry, merged into the "where it runs" beat. |
| Software Factory Security announcement bar | Carry, top bar, one line. |
| GitHub 5.5k badge for OPAL | Carry as a dated number in the open-source line. |
| Repeated "Book a demo / Talk with our engineers" pairs after every section (~12) | Retire, replaced by one decision row per beat whose action link is the next step, plus the full pair at the end. |
| Generic card grids (personas, "Monitor/Detect/Recommend", feature pills) | Retire, replaced by decision rows (subject, action, resource → answer). |
| Dark navy everywhere | Retire as the only ground, replaced by a paper/ink travel: light for the reasoning, dark for the doors. |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| "Runtime Access Control for the AI Era." | home page | 2026-12-10 |
| "Fine-grained authorization as a service — for applications, APIs, and AI agents." | home page | 2026-12-10 |
| "Authentication says who. Permit decides what." | home page | 2026-12-10 |
| "Never build permissions again" | home page | 2026-12-10 |
| Roles table + pile of if statements → tenants → attributes → relationship graphs → agents (problem paragraph) | home page | 2026-12-10 |
| Example decision: agent:invoice-assistant for user:dana@example.com, approve, invoice:8841 (tenant: example-co), ALLOW, reason as quoted, "PDP in your VPC" | home page (illustrative example, labelled as example there and here) | 2026-12-10 |
| Five steps: identity, request, policy decision point, decision, audit | home page | 2026-12-10 |
| Four enforcement points with their questions (MCP gateway, API gateway, application, database) | home page | 2026-12-10 |
| "A prompt injection that slips past one check still meets the next." | home page | 2026-12-10 |
| Agent delegation: subset of a user's permissions; revoke the human and agents stop; intent check denies drift | home page | 2026-12-10 |
| Software Factory Security: Coding Agents Gateway, MCP Gateway, Permit platform; merge, deploy, secrets, production data, publishing stop for an approver | home page | 2026-12-10 |
| `permit.check("john@permit.io", "create", "document")` returns a boolean | docs.permit.io/how-to/enforce-permissions/check | 2026-12-10 |
| Nexus PDP: P99 RBAC 5.6 ms, P99 three-hop ReBAC 11.3 ms, 658 RBAC checks/s, one 2 CPU pod, measured October 2026 | home page | 2026-12-10 |
| OPA, Cedar, OPAL; OPAL GitHub badge 5.5k | home page | 2026-12-10 |
| SOC 2 Type II attested; HIPAA BAA available; GDPR; CCPA; CNCF Silver Member | home page footer | 2026-12-10 |
| Cloud, hybrid or on-prem; decisions run in your network | home page | 2026-12-10 |
| Community plan: free forever, 1,000 MAU, 20 tenants, all models; "No Blackout Features" | permit.io/pricing | 2026-12-10 |
| Logos shown under "Shipped by developers at the world's leading products": Cisco, Intel, BP, Honeycomb, Palo Alto, Rhapsody Health, Stigg, Foxit, SALT Security, RiskSmart, WingWork, Granulate, OEC, Nebula | home page, real SVG files | 2026-12-10 |
| Mascot paintings `hero/nature.jpg`, `sections/cta-portal-sunrise.png` | permit.io image files | 2026-12-10 |

No customer quotations are on the current page; none will be written.

## 2. The idea

The one fact true here and of no rival: Permit's own page already prints its decision as a record with the reason attached, and the same question is asked at every door an agent passes (gateway, API, app, data), guarded by a dog that has been their mark for years. Rivals have check APIs; none has the loyal guard sitting at each door.

| Candidate (truth → what the page does) | Kind: layout / material / behaviour | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. One request meets every door → the page is a corridor; each section is a door that asks the question. | layout | "You scroll through a series of doorways; at each one the page asks who you are, what you want, on what." | Partly (Cerbos, OpenFGA could be a corridor). The dog saves it. | 6: table, button, section break, footer, last screen, picture. Weak on price, number, empty state, quotation. |
| B. Every decision is a record with a reason → every section is written as one decision: who, what, on what, answer, because. | material | "Each part of the page is set like a decision slip: subject, action, resource, then ALLOW and the reason." | Less: Permit's own page is the only one that prints its reasoning this way; set with their dog, no. | 9: table (rows are decisions), button (the action of a decision), quotation (the "reason" line), price (a decision about you on the free plan), number (decided in 5.6 ms), empty state (pending), picture (the guard at the door, captioned as decided-by), section break (the slip's rule), footer (decided by, logged). Phone: rows stack. Last screen: your own decision, ALLOW. |
| C. Permit decides what → every claim on the page is checked: allowed lines are stamped, denied lines struck through. | behaviour | "Old ways of doing permissions are crossed out on the page; what Permit does is stamped allowed." | Any "replace legacy" page could strike through. | 6. Tires after two sections. |

Two-frame sketches made for: B (decision slips) and A (corridor of doors). Frames: opening, and the middle "feature list" (authorization as infrastructure: editor + Git, local PDP, any model, any subject).
Chosen, and what it did with the middle frame: see below after the sketches.

**Chosen: B, the decision slip**, with A's four doors kept as the turn. In the middle frame B turned the dullest content on the page (the "authorization as infrastructure" feature list and the four persona cards) into a table of decisions: developer / edit / policy in Git → ALLOW, because the editor writes code and Git owns it. The persona cards became the subjects of the rows; the feature pills became the resources. A's middle frame was three columns of text with lines between them: a card grid without the boxes. B's opening, a split screen with a pending slip, is close to the "split first screen with an allow/deny panel" warning in idea.md; the reason it stays is that the slip is Permit's own object printed on its own page, and the opening slip is *pending*, answered only at the end. Recorded as a risk for fresh eyes.

## 3. The rules

- Shape: the decision slip. A heavy rule on top, fields in a fixed left column (subject, action, resource), then the answer and a "because" line. The rule is the only edge on the page; no cards, no boxes.
- Behaviour: every section asks before it tells. It opens with a question (who, doing what, to what) and closes with a stamped answer and its reason.
- Limit: Manrope (Permit's own face) and IBM Plex Mono (Permit's own mono) only; mono only for what a machine would print (fields, identifiers, states, timings). No cards, icons, glow, gradient text, logo pills, emoji or tracked capitals. Only Permit's own Akita paintings, two of them. No motion.
- Signal (colour and its one meaning): violet, Permit's collar violet, means "decided: allowed", on the ALLOW stamp and on actions you are allowed to take now. Vermilion is its opposite, DENY, used once. Orange is retired from the interface and stays in the dog's fur.
- Voice, with one sentence in it: plain, second person, answer first and reason after, like a decision log. "Allowed, because the policy lives in Git and the decision runs beside your code."
- The one place the rules break: the peak. One slip runs full-bleed across a vermilion ground with DENY at poster size: the only red, the only full-bleed slip, the only time an answer is larger than its question.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | A slip about the visitor: `subject you / action stop rebuilding / resource permissions`, decision pending. The dog sits at the gate beside it. |
| Section headings | Each heading is the question or the answer of that section's decision. |
| Break between sections | The slip's heavy top rule. The next section starts on a rule; sections are separated by distance, not bands (except the one hard cut). |
| List or table row | A decision row: subject, action, resource, stamp, because. |
| Buttons and links | Actions you are allowed: violet fill for the one you can take now (Start building); ink outline for asking a human (Book a demo). Hover darkens, focus ring is the violet. |
| Numbers and data | "decided in 5.6 ms" style: numbers are timings of a decision, with the date and the pod they were measured on. |
| Pictures | The guard on duty. Two of Permit's own paintings, captioned like a log line: who is on duty, at which door. |
| Quotations and proof | No quotations exist; none written. The proof is the logged reason of each decision, plus the real customer logo files set as one quiet row. |
| Footer | The audit line: compliance facts as the log's footer, links as plain columns, the unofficial line. |
| Phone layout | Slips stack: label above value, stamp above reason. The four doors run downward. |
| Last screen | The opening slip, answered: ALLOW, because the Community plan is free forever. The dog walks through the gate. |

## 4. The score

### The story

1. Once, your app answered "who can do what" with a roles table and a pile of if statements.
2. Every day another tenant, attribute, relationship and now agent acting for a user meant another rewrite of code no security team can review.
3. Until Permit took the question out of the code: authentication says who, Permit decides what, in one check with the reason attached.
4. Because of that, the policy is edited by the whole team, kept in Git, decided by a PDP beside your service in milliseconds, and the same check answers users, services and agents.
5. Until finally an agent acting for a person asks for something the person never delegated, gets past one door and is denied at the next, with the reason logged.
6. Ever since, you never build permissions again: the guard sits at every door, and your own request comes back allowed.

Source sections cut or merged, and why:
- Hero + trust strip (SOC 2, hybrid, logged, open standards) → beat 1 keeps the hero; the strip folds into beat 6 (where it decides), which is the sentence it completes.
- "Stop rebuilding permissions in application code" → beat 3 (sentence 1–2).
- "Authentication says who" + "How a permission decision is made" (five steps + example) → one beat 4: the five steps become the slip's labels.
- "RBAC, ABAC, ReBAC. One check API", "Authorization as infrastructure", "Keep your IdP. Add authorization", "Developers first… the rest of the company", "Control, data, and enforcement in one stack", "Elements, GitOps, audit" → merged into beat 5, one decision table. They were six sections saying one sentence.
- "The same policies follow agents to every tool", "Delegate access. Bind it to intent", → merged into the turn (beat 7).
- "Your coding agents became a factory" (Software Factory) → beat 10, after the peak, the HOLD state.
- Nexus PDP benchmarks + "Trusted where access control is mission-critical" pills → beat 6.
- "Watch the decisions, not just the logs" (Monitor / Detect / Recommend) → cut. It completes no sentence and its three cards are a product teaser with no fact behind them on the page. Listed in summary.
- "Never build permissions again" closing → beat 11, the ending.
- Twelve repeated button pairs → one action line per beat where the beat needs one, and the full pair at top and end.

### Beats

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 6 (question) | promise | slip **asked**, decision pending | the Akita painting, right 5 cols, bleeding off top and right | upper-left field above the headline, about a third of the screen | light | open | wide | 1 | slip rule continues into the logo row |
| 2 | 4 (proof) | prove | none: the logos sit on the slip's rule as "shipped by" | the row of real logos as one mass | above and below, wide | light | compressed | far | 0.35 | shared rule |
| 3 | 1, 2 | orient | the question still **in code**: if statements pile up | the if-pile set in mono, large | right third, beside the pile | light | dense | close | 1 | the last if line is the question of beat 4 |
| 4 | 3 | show | the slip at **full size**, the real example, ALLOW | the example slip | left column above it, and below | light | open | medium | 1.3 | shared rule |
| 5 | 4 | show | slips **repeated** as a table, the subjects are your team | the decision table | right margin past the "because" column, a quiet band above | light | dense | medium | 1 | stamp column leads to the number |
| 6 | 4 | prove | the decision **timed** | "5.6 ms" at poster size | left half below the number | light | open | close | 0.9 | hard cut |
| 7 | 5 (approach) | **turn** | the slip **under strain**: one agent, four doors, three ALLOW, one pending | the four-door track, full width | top third, a long quiet band above the track | dark | medium | wide | 1.2 | the pending door's mark carries into the silence |
| 8 | 5 | pause | silence | one sentence | everything else | dark | silent | close | 1 | hard edge into red |
| 9 | 5 | **peak** | the rule **broken**: DENY, full-bleed | DENY at poster size | lower right | vermilion | open | close | 1.2 | the logged line runs on into beat 10 |
| 10 | 4 | show | the slip **held**: HOLD for a human approver | the checkpoint list | left column | light | open | medium | 1 | shared rule |
| 11 | 6 | return | the opening slip **answered**: ALLOW | the Akita walking through the gate | sky in the picture, and the right half of the slip row | picture + light | open | wide | 1.2 | footer |
| 12 | – | sign off | the audit footer | link columns | – | dark | dense | far | 0.5 | – |

Turn is beat: 7. The ground cuts from paper to night and the page shows what the first screen held back: the caller is not you, it is an agent acting for someone.
Peak is beat: 9. The one DENY, full-bleed vermilion. About 70% of the way down.
Silent beat: 8. "A prompt injection that slips past one check still meets the next."
First frame and last frame, as a pair: First: the dog faces you from a hilltop at dusk; beside it `permit.check(you, "stop rebuilding", "permissions")` → pending. Last: the dog walks away from you through a lit gate at sunrise; the same slip → ALLOW, because the Community plan is free forever. Watch → passage; asked → answered.

### Space

Grid: 12 columns in a 1312px container (64px gutters at 1440). Three lines everything hangs from: column 1 (labels, headings), column 4 (values, body text), column 8 (stamps, pictures).
Distance tiers (inside a unit / between units / between sections): 8px / 32px / 200px (sections) — about 25×.
Type stance (one size / two far apart / calm headline) and the sizes: two far apart. Body 17px, mono 15px; display 88px for the opening, 200–320px only for the two words that are answers (the number, DENY). Nothing between 24 and 64 except section headings at 48.
First screen: figure is the dog painting; emptiness is the upper-left field; order of seeing: (1) dog, (2) headline, (3) the pending slip and Start building.

### Pictures

Medium and line: Permit's own digital paintings of the Akita mascot (real files from permit.io). No new pictures made.
Palette: as painted by Permit: dusk violet, warm orange fur, sunrise gold. The page around them stays paper, ink, violet.
Crop and frame: both at true proportion, cropped to the dog, run to a screen edge, no border, no rounding, no shadow.
Never in them: overlaid text, chips or captions on the dog; generated additions; faces of people.

## 5. Compose (notes)

Built the turn (night, four doors) and the peak (DENY) first, then the first and last slips together, then the rest. Hallmark 2.0.0 custom route under the score: scaffold `--custom`, tokens filled from the rules, Floor kept. Overrides recorded in `page.css` lines 1–8 and in the summary.

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| 1 | Dog panel is the figure, headline second, slip and buttons third. Quiet area is the band above the headline and the gutter beside the slip; largest quiet rectangle 0.13, consolidation 0.26. | Light for five frames, hard cut to night at frame 6, red at 8, light again, gate picture, night footer. Turn and peak visible without reading. Headings in the night and ending beats rendered thin and loose (h2 only styled inside `.beat`). Ground changes 8, above the 0–5 reference. | Global h2 style; decision slip at beat 4 enlarged to read as the native object at full size; ending stamp a size up; gate picture recropped lower; phone hero picture shortened to 5:4 so the headline and slip reach the phone fold sooner; lazy loading removed (gate picture missing from full-page captures). |
| 2 (after lint) | Same order. | Same sequence; frames 3 and 4 (code pile, decision table) are the closest pair, both light with mono rows: they are the two "every day / because of that" beats and differ in view (close code vs medium table) but not in ground or density. | Spacing put on the 4px token scale, weights cut to 400/600/800, the eyebrow over DENY folded into the slip as a `door` field, contrast on the red slip labels raised. |

Readings against the score: consolidation 0.26 is at the low edge of "composed"; the emptiness the score asked for (upper-left field) is there but smaller than planned, because the slip and two buttons sit under the lead. Ground changes 8 is high: bar, night turn, red peak, return to light, the gate picture and the footer each count. The only hard cut is the turn, as planned; the red is the peak. Left as is for the fresh eyes to judge.

Self-check (not fresh eyes; questions 2, 3, 6, 7 answered cold from the strip):
- Reach: the slip is visible in frames 1, 3, 4, 7, 8, 9, 11; frames 2 (code pile) and 5 (timing number) carry it only as a rule; frame 6 is the silence.
- Figure: 1 the dog; 2 the code; 3 the slip; 4 the table; 5 the number; 6 the four doors; 7 the sentence; 8 DENY; 10 the gate. Frames 3–4 are the weakest: several medium things.
- Tempo: turn at frame 6, peak at frame 8. Frames 3 and 4 are the most interchangeable pair.
- Ending: the first frame (dog facing you, slip pending) and the last (dog walking through the gate, slip ALLOW) read as a pair; the picture moves from the side to the top, which weakens the rhyme a little.

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | composed (only just: the first half is still a stack) | 1. Merge frames 3–5 into one comparison (if-chain against `permit.check` → ALLOW record), make the policy rows differ, use one left edge and one inner column, keep the heavy rule for hero, DENY and closing records only. 2. Make the ending as large as the opening; cut or replace the gate picture (second hand, pseudo-lettering); phone: headline and PENDING record above the dog, dog as a band. 3. Close the holes in the dark band so ASKING falls straight into DENY; give 5.6 ms a decision form. | The record thread: PENDING, ASKING, DENY with the delegated-scope reason, ALLOW. | All three made (see 4b). The silent full screen was given up to close the dark holes. For differing rows, the table's stamp column was dropped and the agent row made conditional, rather than adding a DENY row, because the one DENY is the peak. The gate picture was cut, not replaced: no Permit painting by the hero's hand without lettering was available. Permit's own policy editor view (Banker on Loan, Archive not granted) was added instead. The record thread is untouched. |

## 4b. Score revised after fresh eyes, round 1

Critic's word: composed (only just: the first half is still a stack). Protect: the record thread (PENDING, ASKING, DENY with the delegated-scope reason, ALLOW).

Changes to the score, made before the page:

1. **Beats 3, 4 and 5 merged into two.** New beat 3 is one comparison: the if-chain on the left ending in `return ???`, and on the right the one `permit.check` call at readable size returning the dana ALLOW record. Beat 3's four problem notes are cut, because the code comments already carry them. New beat 4 is the team table without a stamp column. "may" and "because" carry it, and the rows differ: the agent row is conditional. Beside it sits Permit's own policy editor view (Banker on Loan: View, Approve and Decline ticked, Archive not). It is a real product view from permit.io and a second state (not ticked) that is not red.
2. **Rule discipline.** The heavy rule is now kept for three records only: the hero (PENDING), DENY and the closing (ALLOW). Every other block opens on a hairline or on nothing. The page hangs on one left edge (the gutter) and one inner column (column 5).
3. **Timing beat as a record.** It becomes `check / decided in / three-hop ReBAC / throughput / measured`, with 5.6 ms as the value of "decided in".
4. **Night band tightened.** The prompt-injection sentence moves up under the heading, on the left edge. The four doors follow, and the database door's ASKING is the last thing before the red. The full-screen silent beat is given up; the pause is now the short dark run between ASKING and DENY. I accept losing the silent beat to remove the dead dark screen.
5. **HOLD rows.** The five identical rows become two rows that differ: the five risky actions held together for an approver, and "everything else" allowed on trust levels. This uses only the facts on the True list; I have no per-action reasons.
6. **Ending.** The gate picture is cut: it is a second hand and has pseudo-lettering. "Never build permissions again." is set at hero size, and the ALLOW record runs full width beneath it, directly after the HOLD rows. The ending is type only. The dog stays the opening's figure, and the policy editor is the only other picture.
7. **Phone.** The headline, lead, PENDING record and actions now come before the dog, and the dog is cropped to a band. The bar text is shorter.

Revised beats:

| # | Sentence | Job | The idea here | Figure | Ground | Density | View | Height |
|---|---|---|---|---|---|---|---|---|
| 1 | 6 (question) | promise | record asked, PENDING (heavy rule) | dog painting | light | open | wide | 1 |
| 2 | 4 | prove | logos on a hairline | logo row | light | compressed | far | 0.35 |
| 3 | 1–3 | compare | if-chain → `permit.check` → ALLOW record | the pair | light | dense | close | 1.2 |
| 4 | 4 | show | the team's decisions, the policy editor's ticked and unticked boxes | table + editor | light | medium | medium | 1 |
| 5 | 4 | prove | "decided in 5.6 ms" as a record | 5.6 ms | light | open | close | 0.8 |
| 6 | 5 | **turn** | four doors, ASKING last | doors | dark | medium | wide | 1 |
| 7 | 5 | **peak** | DENY (heavy rule, full-bleed) | DENY | vermilion | open | close | 1.2 |
| 8 | 4 | release | HOLD vs ALLOW, two rows | the two rows | light | open | medium | 0.7 |
| 9 | 6 | return | the opening record answered, ALLOW, hero size (heavy rule) | the headline | light | open | wide | 1 |

### Look again after revision 1

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| 3 (revision 1) | Two masses: dog and headline with the record. The hero picture now fills to the fold bottom. Consolidation is still 0.26: the first screen was not recomposed, because the critic protected it and did not ask for that. | 9 frames, down from 12. Draft frames 2–5 (headline, lede and ruled block, four times) are now 2 to 4, and each has a different figure: logos, the code/record pair, the table with the editor view, the 5.6 ms record. The dark band runs from heading to doors to ASKING, then straight into red with no dead screen. The ending is type at hero size with the heavy rule. Ground changes 6 (was 8), density range 0.34, section height variation 0.2 (was 0.31; the sections are now more alike in height). | Draft captures kept in `design-soul-3/draft/` for comparison. |
