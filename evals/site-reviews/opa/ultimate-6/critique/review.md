# Fresh eyes: Open Policy Agent home page (unofficial redesign)

Strip frames, as numbered: 1 hero with three scattered code panels; 2 logo wall, CNCF line, "Take the rule out. Then anything can ask it." with tabs; 3 the pets example in the tabs, "The question never travels far."; 4 three deployment diagrams, then the orange band "One file. Every line answers for the decision."; 5 `{"allow": true}`, then "And it remembers what it said."; 6 the decision log, then "Your policy has one home." with the three panels again; 7 community links and footer.

## 1. The idea
With frame 1 covered: the same authorization rule is smeared across three services in three languages; OPA pulls the three lines into one Rego file, answers Maria's transfer with `allow: true`, logs it, and leaves each service holding one line that asks. That is an idea, not a style. It is told with one real-looking example (payments, Maria, 740 EUR, acc-2291), which is the right instrument for this subject.

## 2. Reach
The idea is visibly at work in frames 1, 4, 5 and 6: the scattered panels, the gathered rule with its check marks, the decision, the log of that same decision, and the panels again with the highlighted lines now calling OPA. Frame 3's deployment diagrams half-belong (they answer "where does the question go?").
Could be lifted onto any site unchanged: frame 2's logo wall and frame 7's community row; and, worse, the paragraphs beside the section headings in frames 2, 3 and 5, which are the old page's feature copy pasted back ("OPA generates comprehensive audit trails for every policy decision. This detailed history supports auditing and compliance efforts..."). The tabbed example in frames 2-3 drops Maria for the old page's pets/Bob/Alice example, so the thread breaks for a full screen and a half.

## 3. Figure
Squint, first screen: the black three-line headline is the figure. A second, smaller weight sits at right ("3 rules, 3 services, 3 languages." in brown), and the grey band of code panels along the bottom is a third. Headline wins, but not alone.
Later frames: 2 none (logos, a gear emoji, a heading and a paragraph of equal weight); 3 the three diagrams, as a row of equals; 4 one dominant thing, the orange band and its big Rego, the best figure on the page; 5 `{"allow": true}` dominates its half, then "remembers" has none; 6 the "has one home" headline and the big grey logo; 7 none, as it should be.

## 4. Emptiness
First screen: the empty space is the upper right quadrant above the callout, roughly 600 x 320 px, one shape, but it is not doing work; the callout is parked at its bottom edge as if waiting for an image that never came. Quiet frames: the cream band in frames 4-5 is allowed to breathe and it earns it. Dead gaps: the ~180 px of white between the code panels and "In use at" (frame 2, with a stray grey "Example" label floating in it), and the ~250 px above the magnifier in frame 5. The latter reads like a section that didn't load.

## 5. Grouping
The three code panels at the top share one outer border and also each have a header bar and a border; the outer box is redundant. The logo wall sits on a faint grey band that a gap would replace. The tabs section in frame 2-3 sits on a full-bleed grey band, the "remembers" log on a grey panel, the decision panel on white: three surfaces for one kind of thing (code). The three deployment diagrams are presented as equals but are not: sidecar is the common default, the library is the edge case. The community row in frame 7 looks like four equals but is not: "Regal, the Rego linter" has no icon, its heading sits 2 px higher, and its body text ("Interested to see more? Watch the maintainers at KubeCon") is about something else. Worst frame for left edges is frame 6/7: the headline, the panels, the community icons, the icon-less Regal column, and the centred footer give five.

## 6. Tempo
It moves, but the turn arrives late. The turn is frame 4, the orange rule and band ("The same three rules, taken out of three services"); the peak is frame 5's `{"allow": true}` with "Make it 1,500 euros and line 8 fails". Before that, frames 2-3 are a run of the old page's structure (emoji, heading left, grey paragraph right, then examples): "Take the rule out", "The question never travels far" and later "And it remembers what it said" are interchangeable in shape and could be shuffled without anyone noticing. A visitor who leaves after two screens never sees the payoff the hero set up.

## 7. The ending
First and last side by side: "Your policy is scattered through your code." / "Your policy has one home." Same headline size, same three panels, and the highlighted lines have changed from orange `if` checks to blue `opa.Decision` calls, with `limits.yaml:9` now reading `# moved: payments.rego:8`. The ending answers the first frame at full weight. This is the best structural move on the page. The large faded logo beside the closing headline is the only thing that weakens it: a generic brand stamp where the answer is already the code.

## 8. Pictures
The thing itself is shown, and well: real-looking Go, Python, YAML and Rego, the request JSON, the decision log. The deployment diagrams are one hand, a plain monospace box-and-arrow style that matches the code. The three emoji (gear with green arrow, lightning bolt, magnifying glass) are a second hand, glossy stock stickers carried over from the old page; they say nothing particular and fight the drawn diagrams. No text on busy pictures. The old page's maintainer video, the one human face, is gone.

## 9. The mark of a person
`# moved: payments.rego:8` in the closing `limits.yaml`, and the caption "Lines 6, 7 and 8 were transfer.go:41, checks.py:114 and limits.yaml:9." Someone who has done this refactor wrote those. Also `log.debug("checking %s", user.id)` left in `checks.py`, and the 403 in Go: right details. But the caption is set in ~11 px grey, the smallest type in the band, while it is the sentence that ties the page together.

## 10. Faults
- Mobile: the first screen's headline, sub and button read well, the header is one row (logo, Play, Menu), every main link reachable via Menu. But the hero code panels clip on the right ("if user.risk not in ("low", "mediu") and "Read the docs" drops onto its own line far below the button.
- Desktop, frame 6: decision-log line 4 runs past the panel edge ("risk_score" cut off). Frame 3: the pets `policy.rego` comments clip at the right ("Ownership", "fr").
- A lone grey "Example" label floats under the hero panels and under the final panels, right-aligned, attached to nothing.
- Regal column misalignment and mismatched copy (see 5). "Lint your Rego · Maintainer Track Session" wraps "Session" to a third line.
- The KubeCon link and CNCF line sit as loose underlined text under the logos, a leftover from the old page's banner with no home.
- Hero callout: "Which one says who may move money?" is a good question set in a small brown-grey that almost disappears.
- No maker's notes to self in visible copy; the footer's "Unofficial design concept" line is appropriate.

## 11. Seen before
The hero shape (huge tight-tracked grotesk headline flush left, short grey sub, blue primary button plus underlined text link, a stat block at right, product visual peeking below the fold) is this year's developer-tool template: Vercel, Linear-adjacent, every Series A infra startup. The logo wall, the tab strip and the four-up community row are generic. What is not template is the three file-header code panels with real line numbers and highlighted lines, and their return at the end: I have not seen a policy engine argued that way.

## 12. Against the old page
Lost: the old page put Rego and an Evaluate button in the first screen, so the thing itself was the first thing seen and could be run in place; this page holds Rego back until frame 4 and replaces in-page evaluation with links out. Lost too: syntax colour, and the maintainer video. A regular visitor knows exactly where they are: same banner, nav, logo, logo wall, tabs and community row. Which looks cared for: this one, clearly; the old page is a pile of parts, this one has an argument with a beginning and an end. Which I'd remember tomorrow: this one, for "Your policy is scattered through your code" and the moved comment. Verdict: **better** (not much better, because the middle is still the old page's stack).

## Fresh-eyes extra questions

**Novelty.** The overall shape is familiar (hero, logos, alternating feature sections, CTA reprise, footer). This year's template: frame 1's type and button pair, frame 2's logo wall and tabs, frames 2/3/5's emoji-heading-paragraph sections, frame 7's community row. Only this subject: frame 1's three scattered panels, frame 4's gathered Rego with check marks against Maria's input, frame 5's decision log of the same request, frame 6's panels with the lines moved.

**Wow.** Frame 4-5: the cream band with the nine-line Rego set large, the three check marks, and `{"allow": true}` in green at display size. I would show that. The first screen is not one of them: it is a strong sentence with a good diagram cut off by the fold, and an empty quadrant.

**Cohesion.** Yes. The three service panels (payments-api `transfer.go`, risk-service `checks.py`, gateway `limits.yaml`) and their three highlighted lines appear in frame 1 (orange, scattered), frame 4 (gathered as Rego lines 6-8, with the caption naming their origins), frame 5 (answering, then logged as `"path": "payments/allow"`, `"result": true`), and frame 6 (blue, each now a call, the YAML line marked moved). Maria returns as input, decision and log. The orange left-bar line marker is the motif that carries the state. Frames that could be moved or removed without loss: frames 2-3's tabbed pets example (it breaks the thread; the Playground link already covers it) and the three emoji. The deployment diagrams could move after the band without loss.

**Compelling.** The page wants me to "Run your first Rego policy" / "Run this policy in the Playground". I do feel a reason, at one line: "Make it 1,500 euros and line 8 fails; `default allow := false` answers instead." That is an invitation to change a number and watch it flip, and the button sits right under it. The hero's "Which one says who may move money?" also lands for anyone who has been on call for an authz bug. Not merely cool.

## Three changes, in order of effect

1. **Bring the turn forward.** Put the cream "One file" band (with Maria's input and `{"allow": true}`) immediately after the hero, then the decision log, then the deployment diagrams; move the logo wall below that run. The visitor should see the scattered lines gathered within two screens, not four.
2. **Keep Maria through the middle and drop the stock layer.** Replace the pets/Bob/Alice tab example with the same `payments.rego` asked from each integration (API, Envoy, Kubernetes, agent tool call), or cut the tabs to links; replace the three emoji with the page's own drawn line marker or nothing; rewrite the three grey paragraphs pasted from the old page in the page's own voice, about this example.
3. **Make the connecting line loud and fix the finish.** Set "Lines 6, 7 and 8 were transfer.go:41, checks.py:114 and limits.yaml:9" as margin notes beside each Rego line at code size, in the orange of the hero highlights; then fix the mobile clipping of the hero panels (wrap or scroll with a visible edge), the clipped decision-log line 4 and pets comments, the floating "Example" labels, and the Regal column (icon, alignment, copy that matches its heading). Restore in-page Evaluate on the band if the real site keeps it; it is the old page's best feature.

## One thing to protect
The bookend: the three service panels with their highlighted lines in the hero, returning at the end as one-line calls with `# moved: payments.rego:8`. Every revision must keep the same files, the same line numbers and the change of state.

## One word
**composed** (idea, ending and a real turn; the middle still sags into the old stack).

## Scores
- idea: 8
- reach: 6
- space: 5
- grouping: 5
- tempo: 6
- ending: 8
- pictures: 5
- finish: 6
- overall: 7

- novelty: 7
- wow: 7
- cohesion: 8
- compelling: 7

Against the old page: **better**.
