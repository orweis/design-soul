# Score: Cerbos (cerbos.dev home page)

Kind of page: narrative
Copy: may be rewritten (unofficial concept); the owner's headline, product names, quotations and compliance names carried verbatim.

## 1. Look

`look.js` on https://www.cerbos.dev, 2026-12-10: 14.3 screens, 14 sections, one ground the whole way down (value range 0.06, density range 0.18), centred stacks (largest quiet rectangle 0.14, consolidation 0.2), 3 rows of equal items, cookie banner over the first screen. Strip: thirteen frames of the same pale-yellow-and-white texture; no turn can be found without reading. The quotation carousel repeats its twelve quotations three times in the text.

### Material (ten facts, no adjectives)

1. A request names a principal (id, roles, attributes), a resource (kind, id, attributes) and actions; the answer is an effect per action: `EFFECT_ALLOW` or `EFFECT_DENY`. (docs quickstart)
2. With no policy loaded, the PDP answers `EFFECT_DENY` to everything, even for the owner of the resource. (docs quickstart)
3. Policies are YAML files, one policy per file; a resource policy lists rules of actions, effect, roles or derived roles, and a condition expression. (docs quickstart; home page comparison)
4. Adding one derived role (`owner`) and one rule flips BUGS001 from deny to allow; adding a second rule with condition `request.resource.attr.public == true` allows `view:public` on DAFFY002 and leaves `comment` denied. (docs quickstart, PDP 0.58.0)
5. The product is four named parts from the standard authorization architecture: Cerbos PDP (Policy Decision Point, open source, stateless), Cerbos Hub (Policy Administration Point), Cerbos Synapse (enrichment and orchestration), Cerbos PEP SDKs (Policy Enforcement Point). (home page)
6. Decision time "< 1 ms"; "sub-millisecond". (home page)
7. Every decision is logged: who, what, when, which policy; the exact policy, version and release behind each decision. (home page)
8. Access for an AI agent can be revoked "in seconds through policy", without rotating credentials or restarting systems. (home page)
9. "Your IdP authenticates. Your IGA provisions roles. Cerbos controls what identities actually do at the resource level, at runtime." (home page)
10. Its CPO co-chairs the OpenID AuthZEN working group; 4.7k GitHub stars (read 2026-12-10). (home page)

Native object: the decision: principal, action, resource, and the effect that comes back.
Its states: no policy (denied), allowed by a rule, denied by a rule, revoked, logged.
The sentence only they say: "Your IdP authenticates. Your IGA provisions roles. Cerbos controls what identities actually do."

### Keep

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The mascot: black horned creature on a yellow rounded tile, at the centre of every diagram | amplify: it stands where decisions are made (the PDP), and fills the peak |
| Yellow #FFC11E | carry, given one meaning: a policy allowed this |
| Wordmark, currently in its Christmas hat | carry, top left, the live seasonal file |
| Poppins | carry as the one text face (Hallmark lists it as a reflex face; the Keep list wins) |
| Headline "Authorize every identity. Govern every action." | carry verbatim in the first screen; answered in the last |
| Book a demo / Try Cerbos, both in the first screen | carry |
| GitHub star count beside the logo | carry, dated |
| Announcement bar (CISO benchmark ebook) | carry, quieter, one line |
| Security / Engineering / IAM audience tabs and their nine benefits | carry, set as three principals and what each is granted |
| Diagram: Customer, Auditor, AI agent → Cerbos → allowed / denied actions | amplify: becomes the page's opening and closing rows |
| PAP / PDP / PEP / Synapse architecture | amplify: drawn as the path a request takes |
| Purpose-built vs generic policy engine table | carry |
| Quotation carousel (12 quotations, repeated three times) | carry four, set as attributed entries, no carousel |
| Grey customer-logo belt | retire, replaced by company names in the quotations |
| Compliance badge row | retire as images, replaced by the names set in type |
| Integration and SDK logo grids | retire as images, replaced by a typeset list under the PEP |
| Awards and AuthZEN paragraph | carry, short list |
| Four problems ("Authorization was always the gap") | carry |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| "Authorize every identity. Govern every action." | home page | 2026-12-10 |
| "Enforce fine-grained, contextual, and continuous authorization across applications, gateways, workloads, and AI agents." | home page | 2026-12-10 |
| 4.7k GitHub stars | home page nav | 2026-12-10 |
| "< 1 ms decision time"; "Sub-millisecond" | home page | 2026-12-10 |
| PDP, Hub, Synapse, PEP SDK names and one-line roles | home page | 2026-12-10 |
| RBAC, ABAC, ReBAC, PBAC; cloud, self-hosted, on-premise, air-gapped | home page | 2026-12-10 |
| SDKs: JS, Python, Go, Rust, Java, .NET (also PHP, Ruby in docs) | home page, docs quickstart | 2026-12-10 |
| IdPs and platforms present in the page's integration logos: Okta, Auth0, Microsoft, Google Cloud, AWS, Keycloak, Clerk, Stytch, WorkOS, Zitadel | home page asset names | 2026-12-10 |
| Four problems: over-permissioned access; agents blur identity lines; standing access never expires; no fine-grained kill switch | home page | 2026-12-10 |
| Nine benefits for security, engineering and IAM teams | home page | 2026-12-10 |
| Audit: who, what, when, which policy; policy, version and release behind each decision | home page | 2026-12-10 |
| Supports audits for SOC 2, SOC 3, HIPAA, ISO 27001, GDPR, FedRAMP, PCI DSS, NIS2, DORA (the page says "audit-ready" / "compliance-ready", not certified) | home page | 2026-12-10 |
| Comparison table rows (policy language, model, latency, lifecycle, audit) | home page | 2026-12-10 |
| Quickstart policies and responses (bugs_bunny, BUGS001, DAFFY002, album:object) | docs.cerbos.dev quickstart, 0.58.0 | 2026-12-10 |
| Quotations: Rob Crowe (Utility Warehouse), Karen Kim (Human Managed), Steve High (Complex), Chuck Hardy (Salesroom) | home page | 2026-12-10 |
| Awards: Hackernoon Startup Awards 2025, Startups 100 Index 2025, API World 2025 Awards, Intellyx Digital Innovator 2023; recognized since 2021; CPO Alex Olivier co-chairs OpenID AuthZEN working group | home page | 2026-12-10 |
| Example rows Customer/view/Account, Auditor/publish/Report, AI agent/approve/Transfer | home page diagram (illustrative, labelled so) | 2026-12-10 |

## 2. The idea

The one fact true here and of no rival: Cerbos' own first lesson starts with every request denied and changes the answer by adding readable YAML rules with principal, resource and action in them; the product's parts are named for where the decision is made.

| Candidate (truth → what the page does) | Kind | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. Every decision is logged → the page is one audit log, each section a log entry | layout | "The page reads like Cerbos' decision log." | Partly: every authz vendor logs decisions | 7 (picture, section break and phone weak; nothing changes down the page) |
| B. Nothing is allowed until a policy says so → the page opens denied and grants itself rule by rule | behaviour | "Everything starts struck out, and each section is a rule that lets something through." | Less: the request/effect vocabulary and YAML rule are Cerbos' own; a generic engine would show code | 10 |
| C. Policies are YAML anyone can read → the page is a policy file, sections as rules | material | "The whole page is set as Cerbos YAML." | No, but a CISO audience bounces off a page of YAML; it is a borrowed terminal look | 6 |

Ten questions for B: table = rows whose effect cell is granted or struck; button = the action being requested; quotation = an entry with its principal (person, company); number = a value in the effect column, dated; empty state = the struck, denied row; picture = the mascot only, where the decision is made; section break = the hairline of the next decision row; footer = the plain list of what is allowed; phone = the row folds to two lines with the effect on its own; last screen = the opening rows, answered.

Two-frame sketches made for: B (`sketches/b-grant.png`) and A (`sketches/a-log.png`).
Chosen, and what it did with the middle frame: B. Its middle frame (the comparison table) has a behaviour of its own: the generic column is struck, the Cerbos column is granted. A's middle frame was a log dump that looked the same as its first.

## 3. The rules

- Shape: the decision row: principal, action, resource and effect on one hairline. Every section opens on one.
- Behaviour (revised after fresh eyes, round 1): the effect cell is empty until a rule fills it. Denied is an outlined, hollow cell; allowed is the cell filled yellow. Strike-through is kept for one meaning only: taken away (the generic column in the comparison, and the revoked row at the peak). The nouns are never struck.
- Limit: Poppins and JetBrains Mono only; ink, paper and one yellow; no cards, icons, badges, logo images (other than Cerbos' own), gradients or shadows; no centred sections except the silent beat.
- Signal (colour and its one meaning): yellow #FFC11E means "a policy allowed this". The mascot tile is yellow because it is the thing that allows.
- Voice, with one sentence in it: plain, in the request's own terms. "With no policy loaded, every request is denied. That is where you start."
- The one place the rules break: the peak. The ground turns yellow, full bleed, and an allowed row is struck through: the agent's access revoked. The only red on the page marks the revocation.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | the headline left; on the right, three requests at twice the row size with hollow deny cells (no policy loaded) |
| Section headings | each section opens with its decision row in mono, then the head in Poppins |
| Break between sections | the next section's decision row, on its hairline; no bands |
| List or table row | principal / action / resource / effect; granted or struck |
| Buttons and links | the action being asked for; focus draws the yellow underline of an allowed effect |
| Numbers and data | sit in the effect column, mono, dated where they change |
| Pictures | the mascot only, at the decision point; everything else drawn in type |
| Quotations and proof | log entries: principal (person, company), what they said |
| Footer | links as a plain allowed list; the unofficial line |
| Phone layout | rows fold to two lines, effect on its own line; one column |
| Last screen | the three opening requests, answered: two allowed, the agent still denied; the headline as a statement |

## 4. The score

### The story

1. Once, authorization lived in if-statements scattered across every service.
2. Every day more kinds of identity ask for something: people, services, workloads, and now AI agents acting for people.
3. Until Cerbos takes the question out of the code: one call to a decision point that answers from policy, and denies whatever no policy allows.
4. Because of that, each team gets what it needs, the rules are YAML a security team can read, and one rule changes the answer everywhere.
5. Until finally, when an agent goes beyond its scope, its access is revoked in seconds through policy, and the log shows who, what, when and which policy.
6. Ever since, every identity is authorized and every action governed: the requests that opened the page now have answers.

Source sections cut or merged, and why:
- Hero tabs (Security / Engineering / IAM) and "See how Cerbos works for your team" merged into beat 4 (three principals, one sentence).
- "Authorization was always the gap" kept as beat 2.
- "Access control for every use case" and "Authorization software that scales" (models, deployment, identity types) folded into beat 3 as one line each; they complete no sentence alone.
- "Authorization loved by engineers and leadership" (100x, 12 months) cut: "100x faster launch" has no source behind it on the page; the quotations carry the same claim with names.
- "Why Cerbos? After login" becomes beat 3's opening line.
- Compliance block and decision log merged into beat 9 (proof).
- "Cerbos plugs into your stack" merged into beat 3 under the PEP.
- "End-to-end authorization platform" becomes beat 3's path.
- Awards and AuthZEN folded into beat 9.
- Customer logo belt cut; names live in quotations.
- Quotation carousel reduced to four.
- Comparison table kept as beat 5.
- Closing CTA band becomes beat 10, the answer to beat 1.

### Beats

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 3 (promise) | promise | introduced: three requests with hollow deny cells, "no policy loaded" | headline (left) and ledger (right) as one figure | below the ledger, a short band; beat 2's line starts on the first screen | light | open | wide | 1 | beat 2's mono line shows at the bottom of the fold |
| 2 | 1–2 | orient | strain: identity types listed as principals with no rule; four gaps | the four gaps, two by two by distance | left third above the list | light | dense | medium | 1.1 | shared left edge |
| 3 | 3 | show | the decision point: request goes in, effect comes out; mascot at the PDP | the path PEP → PDP ← Hub, Synapse, with the mascot tile | below the path, wide | light (paper-2) | open | medium | 1.2 | the effect "allow" crosses into beat 4 |
| 4 | 4 | show | granted: one nine-row ledger, the team as principal column; no yellow (yellow is kept for changes of state) | the ledger | above, left of the head | light | dense | medium | 1 | hairline |
| 5 | 4 | compare | struck vs granted, column against column | the table | above, a short head | light | dense, compressed | close | 0.8 | hard cut |
| 6 | 4 | turn | the rule itself: policy file and response; pick a rule and the effects flip | the YAML file, large | right of the response, below | dark | medium | close | 1.5 | the last line, `comment: deny`, sits alone |
| 7 | 5 | silence | one sentence, one struck row waiting | "Then an agent goes beyond its scope." | everything else | light | silent | wide | 0.8 | the row drops into the yellow |
| 8 | 5 | peak | broken: yellow full bleed, the agent's allowed row struck in red | the revoke rows at display size, full width; mascot smaller, cropped at the lower right | above the rows | yellow | open | close | 1.1 | the struck row reappears as the first log line |
| 9 | 5 | prove | logged: what a record holds; one shaped proof frame: customer logos (real files from cerbos.dev) in one row, one quotation at display size, three small on one shared grid, compliance and awards as one closing row | the 7-figures quotation | right of the record list; below the big quotation | light | dense | medium | 1.6 | hairline |
| 10 | 6 | return | resolved: the three opening requests, answered, at the same large size and position as beat 1 | headline and ledger, as beat 1 | as beat 1 | light | open | wide | 1 | footer |

Turn is beat: 6 (dark ground, the real policy file at full size, the one hard cut).
Peak is beat: 8 (full-bleed yellow, the only red, the only struck allowed row).
Silent beat: 7.
First frame and last frame, as a pair: first, "No policy loaded" over three struck requests and "Authorize every identity. Govern every action."; last, "Policy loaded" over the same three requests answered (allow, allow, deny) and "Every identity authorized. Every action governed."

### Space

Grid: 12 columns in a 1312 container; lines at column 1 (everything), column 5 (supporting text, effects in rows), column 9 (the right-hand quiet edge of the first and last screens).
Distance tiers (inside a unit / between units / between sections): 8 / 32 / 176 (22x).
Type stance (one size / two far apart / calm headline) and the sizes: calm headline. 80 px display, 40 px section head, 18 px body, 15 px mono. The peak mascot is the scale event, not the words.
First screen: figure, the headline, left on column 1; emptiness, the right two fifths, full height; order of seeing: headline, the struck rows above it, the two buttons.

### Pictures

Medium and line: the real Cerbos mascot SVG and wordmark; everything else drawn in type and hairlines.
Palette: paper, ink, yellow #FFC11E, one red for revoked.
Crop and frame: the mascot appears twice, small at the PDP in beat 3, huge and cropped by the right edge at the peak.
Never in them: generated pictures, other companies' logos, screenshots, faces.

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| 1 | headline the one figure, hung left; quiet right two fifths (largest quiet rect 0.39, consolidation 0.5) | dark turn at frame 6, yellow peak at 8 to 9, silent 7; frames 4 and 5 (teams, compare) read alike | nav actions stopped short of the right edge (nav not pushed); CTA under the 1280x800 fold; phone gutter stuck at 64px because my :root overrode the scaffold's media query; rows stacked three lines deep on the phone; headline broke mid-sentence ("identity. Govern"); turn defaulted to the empty "no policy" state so its figure was three comment lines |
| 2 | same figure; three masses | same arc; the policy file now fills the turn | nav pushed right; hero tightened; gutter tokens left to the scaffold; phone rows kept on one line (auto columns); each headline sentence held whole; turn defaults to "+ owner rule" (file with its new lines marked, response half allowed); compliance names as separate items; eyebrows under the component names moved below them (Hallmark 54); focus rings 3:1 on every ground; spacing to the token scale; policy file set at 20px |
| 3 (after fresh eyes) | headline and ledger now read as one two-part figure; quiet rectangle fell from 0.39 to 0.15 and consolidation from 0.5 to 0.22. This is expected: the critic asked to fill the dead right half | the strip still turns at the dark band and peaks at the yellow; frames 4 and 5 are now one ledger and one table, not three equal blocks; proof is one frame (logo row, one large quotation, three small on one grid) instead of two piles; density range up from 0.2 to 0.26 | see the Fresh eyes table. Draft captures are kept in `design-soul-3/draft/` for comparison |

Lint after revision: `0 FAIL, 4 WARN, 5 WAIVED, 3 NOTE`. New WARN F17: the closing headline sits in six columns over four lines, on purpose, to mirror the opening. Waiver 64 is now accepted because the mono face sits on `--font-outlier`.

Hallmark lint, draft: `0 FAIL, 3 WARN, 4 WAIVED, 1 ANSWERED, 4 NOTE`. WARNs confirmed: 23 (yellow full bleed at the peak: the planned rule break), 25 (silent beat measure 24ch: one sentence), 42 (four link columns in the footer: carried from cerbos.dev). Waived: 1 (Poppins, the subject's face), 59 (eleven sections: the score), 71 (mono decision line sits above each head by design), 77 (the silent beat). NOTE 58 word budget (1198 words against 450): not cut; the policy file, response, decision rows and quotations are evidence.

Self-check (not fresh eyes), reading the strip cold:
- Reach (q2): the idea visibly works in frames 1, 2 (rule: none yet), 4 to 5 (allow column), 5 to 6 (struck vs marked table), 6 to 7 (policy and response), 8 to 9 (revoked row), 11 (answered rows). Frames 3 (architecture) and 10 (quotations) could sit on another site with light changes.
- Figure (q3): first screen, the headline. Frame 3 has several near-equal parts (three columns); frame 10 has the large quotation.
- Tempo (q6): turn at 6 (dark), peak at 8 to 9 (yellow). Frames 4 and 5 are close to interchangeable in texture.
- Ending (q7): frame 11 restates frame 1's rows, answered, and the headline turned into a statement. Pair holds.

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | composed | 1. Make the ledger the figure of the first screen (right half, twice the size, strike on the effect not the nouns, close the dead band). 2. Make frames 10 and 11 one shaped proof frame: logo row, one display quotation, three small on one grid, compliance and awards folded in. 3. Merge the three team lists into one nine-row ledger with the team as principal; take the yellow off every row. | the ledger arc: struck deny table, live rule toggles, deny revoked, the same table answered | all three made. Change 1 done with a hollow deny cell instead of striking the effect word, because a struck "deny" reads as "not denied". Also fixed: phone menu, deny alignment, arrow collision, ragged YAML highlight, closing ledger made as large as the opening one, peak mascot reduced so the revoke rows lead, caption wording. Declined: product screenshots of Hub (none captured; a drawing would pass for one) and testimonial faces (kept the page free of faces; the logos carry the proof). |


## Summary

Status: revised once after fresh eyes (round 1, verdict *composed*). No second round has been run.

**Idea.** Nothing is allowed until a policy says so, so the page opens with every request denied and grants itself rule by rule.

**Rules.**
- Shape: the decision row (principal, action, resource, effect).
- Behaviour: the effect cell is hollow until a rule fills it yellow. Strike-through means only "taken away", in two places: the generic column and the revoked row.
- Limit: Poppins and JetBrains Mono; ink, paper and one yellow; no cards, icons or gradients.
- Signal: yellow #FFC11E means "a policy allowed this". One red, used once, means "revoked".
- Voice: plain, in the request's terms.

**Story.** Authorization used to be scattered if-statements. Then more kinds of identity started asking for things. Cerbos takes the question out of the code and denies by default. Each team gets what it needs, and one YAML rule changes the answer. An agent that goes beyond its scope is revoked in seconds through policy, and every decision is logged. The opening's requests end up answered.

**Turn and peak.**
- Turn: beat 6, the dark band. The real quickstart policy file and its response, with steps to try.
- Silent beat: beat 7, one sentence.
- Peak: beat 8, a yellow full bleed. The example agent's allowed row is struck in red and becomes "deny, revoked", set large. The mascot sits cropped in the lower right.
- Ending: the first screen's ledger returns at the same size and position, answered allow, allow, deny, under "Every identity authorized. Every action governed."

**Kept.** The mascot, the yellow, the live Christmas wordmark, Poppins, the headline, both first-screen actions, the GitHub count, the ebook bar, the nine team benefits, the four gaps, the architecture, the comparison table, four quotations, the customer logos (eight real files from cerbos.dev, one row), compliance names, awards and AuthZEN.

**Cut or merged.**
- "100x faster launch" and "Skip the 12 months": the page gives no source for either number.
- The quotation carousel: four quotations instead of twelve repeated three times.
- Badge images and integration logo grids: names set in type instead.
- The use-case and deployment matrices: one line each.
- The hero tabs: merged into one nine-row ledger.

**Fresh eyes, round 1.** Verdict: *composed*. The three changes:
1. Make the ledger the figure of the first screen.
2. Make one shaped proof frame.
3. Merge the team lists into one ledger without yellow.

All three were made. In change 1, a hollow deny cell is used instead of striking the effect word. A struck "deny" would read as "not denied", and the critic's real point was to stop striking the nouns. Also fixed:
- a phone menu, so every nav link and action is reachable;
- the deny cells' alignment;
- the arrow collision in the architecture;
- the ragged YAML highlight;
- the closing ledger, now as large as the opening one;
- the peak mascot, made smaller so the revoke rows lead;
- caption wording: "Example requests, as in the diagram on cerbos.dev." and "What each Cerbos decision record holds."

Declined:
- A Hub product screenshot: none was captured, and a drawing could pass for one.
- Testimonial faces: the logos and names carry the proof without them.

**Pictures.** No generated pictures. Cerbos' own wordmark and mascot SVGs, plus eight customer logo SVGs from cerbos.dev/assets/customer-logos-new/. The customer logos are shown greyscale with a CSS filter; the files themselves are unaltered.

**Builder.** Hallmark custom route. Final lint: 0 FAIL, 4 WARN, 5 WAIVED, 3 NOTE.

**Not checked.**
- Contrast beyond Hallmark's render tier. The grey outline of the deny cell and the greyscale logos are the closest calls.
- A screen reader.
- Browsers without `:has()`.
- Deep links.
- Whether the eight logo companies are current customers: they appear in the live page's marquee as of 2026-12-10.
- The quickstart text is quoted from PDP 0.58.0 docs.
