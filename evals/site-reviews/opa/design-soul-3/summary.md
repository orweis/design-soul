# Summary: Open Policy Agent home page, round 3

Status: **revised once after fresh eyes.** Round 1 verdict: *composed (only just)*. One critique round was run; no second round. The draft captures are in `design-soul-3/draft/`.

## Idea

A policy starts closed and opens line by line, so the home page is written as one Rego rule. It begins `default allow := false` and ends `allow if { … }`, and a gutter hanging from the OPA mascot numbers each section like a line of code and marks whether that line holds.

Rules:
- **Shape:** one vertical gutter rule from the mascot's chin to the closing brace. Line numbers and states sit on its left; everything else hangs from its right.
- **Behaviour:** every section evaluates, and its gutter marker shows `true`, `false` or nothing yet.
- **Limit:** Atkinson Hyperlegible Next and Mono only. No cards, icons, shadows or gradients, no pictures except OPA's logo, and only one dark ground.
- **Signal:** green means true or holds. Brick red is kept for its opposite, false or denied.
- **Voice:** plain, present tense, said the way a policy comment would say it. "Your software sends JSON. A Rego policy sends back the decision."

## Story

1. Once, every service carried its own if-statements about who may do what.
2. Every day those rules were rewritten in each language, and nobody could say what had been decided.
3. Until OPA took the decision out: your software asks with JSON, and a Rego policy answers.
4. Because of that, platform and app teams share one policy system, decisions come from memory beside the app, and every decision is logged.
5. Until finally the same engine answers an API, a proxy, a Kubernetes admission and an AI agent's tool calls, and the answer can be more than yes or no.
6. Ever since, the default is false and the next line is yours.

**Turn and peak: beat 5.** It is the only dark ground. Since revision 1, the gutter runs through it. The agent tool-call denials ("Tool Bash is not allowed", "WebFetch can only load from HTTPS URLs") are set at display size in red, with tabs for Kubernetes, Envoy and API. The silent beat is the band's opening, which is comment line 6 of the page's Rego: "Policy decisions are not limited to simple yes/no or allow/deny answers."

**Ending:** `allow if { play_with_rego, join_slack, contribute }` closed by `}`, at the same size and on the same gutter as the opening `default allow := false`.

## Kept, cut, merged

- **Amplified:**
  - The mascot now heads the gutter.
  - The "Run your first Rego policy" snippet is beat 2. It uses the same rule and input, evaluated live in the page with a true/false mark on each condition.
  - The four interactive examples are the peak.
- **Carried:**
  - The three feature paragraphs, shown as the conditions `decoupled`, `in_memory` and `audited`.
  - CNCF Graduated, the survey banner, the KubeCon NA 2026 link, Playground/Slack/Contribute, and the legal lines.
- **Replaced:**
  - The logo wall is now the 16 organisation names in type, as one ruled mass with a caption saying where they came from. It is less prominent than before.
  - The YouTube embed is now two links, so no real face is reproduced.
- **Cut:**
  - The heading "Context-aware, Expressive, Fast, Portable" (four adjectives). Its list sentence moved into the peak.
  - The Resources/Projects menus, Search and Ask AI, which a concept page does not rebuild.
- **Reordered:** the KubeCon box and the logo wall moved from the first screen to the proof beat.

## Pictures

There are none except OPA's own logo file (`after3/assets/opa-logo.png`, cropped and resized from the site's `/assets/images/logo-…png`). Code is set in type. No images were generated.

## Builder

Hallmark 2.0.0, custom route. The final sloplint run gave **0 FAIL, 0 WARN, 4 WAIVED (59, 78, 39b, 38iii), 1 ANSWERED (F1), 3 DISMISSED (58 page words, 58 words on the peak screen, 25)**. Two of the dismissals cover real Rego and JSON shown as evidence, following builders.md. The lint run forced three real fixes:
- the hero was cut to headline, sentence and actions;
- the owner's productivity paragraph was shortened;
- the video and Playground link labels were shortened.

## Fresh eyes

**Round 1 word:** composed ("only just: the middle, frames 3 to 5, still stacks").

**Protect:** the `default allow := false` ↔ `allow if { … }` bookend and the live demo. Both are untouched.

**Three changes, and what I did:**
1. **Run the spine through the band and close the first block.** Done. The gutter continues on the dark ground. The unclosed `allow if {` was removed. The three conditions became defined rules (`decoupled := true`, etc.) and the ending uses `input.` references, so the page's own Rego is one valid module from `package opa.home` to the last `}`. The silent sentence is now the band's only heading, as comment line 6. The deny result shows as a red `deny` in the gutter beside the display-size output.
2. **Cut dead floor and give each frame one figure.** Done. The section gap went from 220 to 140px, the silent beat merged into the band, and the staircase became one edge. Height went from 6.6 to 5.9 screens.
3. **Replace the ruled table.** Done as the `adopters := {…}` set literal with gutter value `16`, with no rules.
   - The sourcing captions became Rego comments.
   - The duplicate CNCF line became `cncf_status := "graduated"`, and the real CNCF mark returned to the footer.
   - The phone helmet is no longer clipped, the hero breaks as `default` / `allow := false`, and the tab labels are larger.

**Declined:**
- the `in_memory` naming note (it is ordinary Rego style);
- search, Ask AI and the video embed (site services, and the embed would reproduce a real face);
- the colour logo wall (the set literal was the critic's own alternative, and it keeps the motif).

**Compared with the draft:** the strip now shows an unbroken spine through the dark frames, and the stair is gone. The fold is the same composition with `package opa.home` added as line 1. The density reading is still flat at 0.08.

**Hallmark sloplint after revision:** 0 FAIL, 0 WARN, 3 WAIVED (59, 39b, 38iii), 1 ANSWERED (F1), 3 DISMISSED.

## Not checked or unsure

- Fonts load from Google Fonts. Offline rendering falls back to system faces and was not checked.
- Screen reader behaviour was not tested. The gutter is `aria-hidden`, and the h1 is "Open Policy Agent. default allow := false" with the name visually hidden.
- The live evaluator only implements the payments rule in JavaScript. It was checked for amount 1200 → false and risk high → false. The other examples show the outputs the source page prints; they were not re-evaluated.
- I did not check whether the KubeCon NA 2026 schedule link is still current on 2026-12-10.
- The organisation names are taken from logo alt text. The caption says only that they appear on the home page, not what their relationship to OPA is.
- The Rego on the page was checked by reading, not with `opa check`: there is no OPA binary here. This covers the module structure, `:=` rules, the set literal and the `input.` refs.
- The density reading stayed out of range (0.08), so the page's tempo comes from type scale and the one ground change, not from ink density.
- Hallmark's `theme.mjs scaffold --custom` wrote `tokens.css`/`base.css` into `.upstream/hallmark/` (outside this folder). Other runs had already rewritten those files, and I did not use them.
