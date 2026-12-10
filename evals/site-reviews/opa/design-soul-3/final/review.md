# Open Policy Agent home page (unofficial redesign): review

Images read: fold, full (in six slices), mobile, squint, strip (6 frames), and the same set in `before/` (3-frame strip).

## 1. The idea
The whole home page is written as one Rego policy file. A vertical rule hangs from the OPA logo like an editor's gutter. Line numbers run down the left, and beside each line sits the value it evaluates to (`false`, `true`, `deny`, `16`). The page opens with `default allow := false` and ends by closing an `allow if { ... }` block whose conditions are the visitor's next steps. That is an idea, not a style.

## 2. Reach
The idea is visibly at work in every frame. Frame 1: `package opa.home`, line 1, and line 2 evaluating to `false`. Frame 2: a live input/policy/result demo, followed by `decoupled := true`, `in_memory := true` and `audited := true` with `true` in the gutter. Frame 3: `audited` and line 6 `#`, the comment that leads into the use cases. Frame 4: the agent-tool-calling example, with the deny messages set huge and `deny` in the gutter. Frame 5: `cncf_status := "graduated"`, the `adopters := {...}` set whose gutter evaluates to 16, and the KubeCon line written as a comment. Frame 6: `allow if { input.play_with_rego ... }`.
Content that could be lifted onto another site unchanged: the policy.rego / input.json pair in frame 4, which is a standard two-column code sample, and the three-line legal footer in frame 6.

## 3. Figure
Squint: the one figure is the line `default allow := false`, a dark band across the middle, with the logo and spine as a secondary mark top left. It reads clearly.
- Frame 2: one dominant thing, the big green `true` result of the demo. The three `:= true` rows below it are of equal weight, as they should be.
- Frame 3: one, the dark heading "Policy decisions are not limited to simple yes/no".
- Frame 4: one, the coral deny strings. This is the page's loudest moment.
- Frame 5: one, the adopters set. The big `allow if {` at the bottom competes as a second figure.
- Frame 6: one, `allow if { }`, with the three inputs under it.

## 4. Emptiness
On the first screen the empty space is one shape: the whole right half beside and below the hero, bounded by the spine on the left. It is deliberate. The quiet frames are 5 (the adopters set breathes) and the close of frame 6. There is one gap that frames nothing: in frame 2, about 200px of blank below the demo before `decoupled` (in the full page, roughly y 1240 to 1460). The demo's three columns end unevenly and leave a hole that reads as a missing result row. A smaller dead band sits below the "Excerpt" note at the end of the dark section.

## 5. Grouping
Distance does most of the work, which is right. The rules under the `policy.rego` and `input.json` labels in frame 4 are the one place a line does what spacing could do. The dark band for frames 3 to 4 is a band that earns its place: it marks the turn.
Rows of equal items that are not equals: `decoupled`, `in_memory` and `audited` are set as peers, but `audited` drags along the two video links ("OPA introduction video", "KubeCon maintainer talk"), which belong to no single property. The three `input.*` rows in the ending are true equals and are fine.
Left edges in the worst frame (frame 2): the gutter numbers, the gutter values, the spine, the code/text column at 306, the policy column at 703 and the result column at 1189. That is six, which is acceptable for a code view. Frame 6 adds the indented `input.` column at 344. Everything else hangs on one edge at 306, which is the page's strength.

## 6. Tempo
The strip moves. Frame 1 is the statement. Frame 2 proves it with a live toggle. The turn is the switch to dark at frame 3 ("not limited to simple yes/no"). The peak is frame 4, where the deny strings are set at display size. Frame 5 comes down to evidence, and frame 6 resolves. There are no interchangeable runs. The weakest patch is the three `:= true` properties in frame 2, which read like a feature list in costume, but they are short.

## 7. The ending
First frame: `default allow := false`. Last frame: `allow if { input.play_with_rego, input.join_slack, input.contribute }`. The last answers the first exactly: the default is no, and here is how the visitor turns it into yes. The weight is close. `allow if {` is set large, but the three inputs under it are mid-size links with small captions, and the closing `}` is the final note. It lands. It would land harder if it gave back a result, as the hero did.

## 8. Pictures
The thing itself is shown: real Rego, real input JSON, a working evaluation (the input selects drive `true`), and the agent-tool-calling policy with its deny output. That is OPA's product, honestly shown. The only made picture is the OPA logo, used as the head of the spine, so everything is by one hand. There are no stickers. The old page's gear, lightning bolt and magnifier stickers are gone, which is right. No text sits on a busy picture. There are no generated-image faults, because there are no generated images. Customer logos are replaced by names in a set. That is in keeping with the idea but loses recognition (see 12).

## 9. The mark of a person
Line 8: the gutter beside `adopters := {...}` evaluates to `16`, the count of the set, just as the other lines evaluate to `true`/`false`. Also, the demo's rules print `true` beside each condition as it passes. Only someone who knows how Rego tooling shows evaluation would put those there. So would only someone who knows the project ship `Excerpt: the full policy also limits WebSearch results and timeouts`.

## 10. Faults
- Frame 2: the dead gap under the demo (see 4). The demo's result column ("Change the input.") is very small and floats with nothing beneath it.
- Line 8 gutter: the `16` is set black, while every other gutter value is coloured, and nothing explains it. It reads as a stray second line number.
- Gutter at the deny example: `deny` floats without a line number, so the numbering breaks between 6 and 7.
- `audited` carries two video links that read as leftovers.
- Phone: the header is two rows (name, then five links in a row). All main links can be reached. The survey banner takes two more lines. The first screen shows the idea: `default allow := false`, the claim and the button. The hero line breaks as `default / allow := false`, which is acceptable. The logo is pushed to the screen edge at x≈18, outside the text margin, and reads as slightly clipped.
- Maker's notes to self: "input.json, edit me" and "Change the input." are fine as instructions. "Excerpt: the full policy also limits..." is honest. The footer line "Unofficial design concept..." is appropriate. Nothing reads as an internal note.
- The search box, theme toggle and "Ask AI" from the old header are gone. Docs users will miss search.

## 11. Seen before
The "page as source file" move has been done before: line-numbered portfolio sites, config-file landing pages, and many developer-tool pages that open with a giant code line. The typeface pairing (a geometric mono plus a neutral grotesk on grey-white with one dark band) is this year's dev-tool look. What keeps it from being a template is that here the code is the product's own language and every line actually evaluates. The conceit is load-bearing, not decorative.

## 12. Against the old page
What the old page had that this one lost:
- Real customer logos. The wordmark row was instantly recognisable; the quoted names are more coherent but scan more slowly.
- Search and the Resources/Projects menus in the header.
- The embedded maintainer video with a face, now two text links.
- The Evaluate button on several examples. This page has one live demo; the tool-calling example is static. The old page also had API, Envoy and Kubernetes examples open by default.
Would a regular visitor know where they are? Yes. The logo, the name, the payments policy they know from the old hero (`account.state`, `risk_score`, `amount <= 1000`) and the same Playground/Slack/GitHub endings are all there.
Which looks more like one person cared: clearly this one. The old page is a stack of a hero, a logo band, sticker-icon features, a video card, tabs and three cards, each in a different box. Which would I remember tomorrow: this one, `default allow := false` in big type.

## Three changes, in order of effect
1. **Close the hole under the demo in frame 2.** Make the demo's result column carry the full decision as a gutter-style evaluation: the large `true`, then beneath it, one line per rule showing which condition flipped it when the input changes. Pull `decoupled := true` up to start directly under the deepest column, so the demo and the properties read as one block.
2. **Make the ending evaluate.** After the closing `}`, add a final gutter value on line 14 (`allow` → `true`, in green), so the page resolves the hero's red `false`. Give the three `input.*` rows the hero's weight by setting them at the size of `cncf_status`, not as links with captions.
3. **Fix the gutter's grammar.** Give the `deny` row its line number. Colour the `16` like the other evaluated values, or render it as `count(adopters) = 16`. Move the two video links off `audited` into a `# see:` comment line of their own (line 5a, in the style of the KubeCon comment on line 9).

## One thing to protect
The spine-and-gutter: the logo hanging a single vertical rule down the whole page, with each line's evaluated value beside its number, from `false` at the top to the `allow if { }` at the bottom.

## One word
**composed**

## Scores
| | Score |
|---|---|
| Idea | 9 |
| Reach of the idea | 9 |
| Use of empty space | 7 |
| Grouping | 7 |
| Tempo | 8 |
| Ending | 8 |
| Pictures | 8 |
| Finish | 7 |
| Overall | 8 |

## Old versus new
**This one is much better** than the old page.
