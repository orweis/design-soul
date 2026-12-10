# Round 1: Open Policy Agent home page (redesign)

Strip frames, by the slices of the full page at 1440 wide: 1 hero; 2 the live input/policy/decision demo and "decoupled"; 3 "in_memory", "audited" and line 6 "Policy decisions are not limited..."; 4 the dark band, tabs and the orange deny messages; 5 the band's policy and input code, then line 7 "Cloud Native Computing Foundation Graduated project"; 6 the customer name table, KubeCon line and the second `allow if {`; 7 the closing brace and footer.

## 1. The idea
The page is written as a Rego file. Every section is a numbered line in a gutter that hangs from the OPA helmet like a pen nib. The gutter shows each line's value, and the page opens `default allow := false` and closes on `allow if { play_with_rego, join_slack, contribute }`. That is an idea, not a style.

## 2. Reach
The idea is at work in frames 1, 2 (the gutter values and the demo's `true` lights on each condition), 3 (lines 3 to 5 report `true`), 6 (the bottom half, `allow if {`) and 7 (`}`). It is gone in frames 4 and 5: the dark band cuts the spine, drops the line numbers and moves to a new left edge at 128px. That band, the customer table in frame 6 and the three paragraphs in frames 2 and 3 could be lifted onto any developer-tool site unchanged.

## 3. Figure
In the squint, the figure is `default allow := false`, with the helmet and the black button a clear second. Frame 2 has one figure: the green `true`. Frame 3 has none. It holds three paragraphs of the same weight and then a large sentence with nothing under it. Frame 4 has one: the orange deny strings, the strongest thing on the page. Frame 5 has none, just two code columns and an empty band end. Frame 6 has two of equal weight, the 4x4 name table and `allow if {`. Frame 7 has one, the `}`.

## 4. Emptiness
On the first screen the space is one shape, a tall clear field right of the spine that runs from the helmet to line 2. It is good and deliberate. Lower down the space is dead rather than quiet. Frame 3 has about 230px after "audited" and about 360px after line 6 before the band starts. Frame 5 has about 240px after the band. Frame 6 has about 200px before `allow if {`. None of these gaps frames anything. They are gaps between sections. The quiet that works is the gutter column itself.

## 5. Grouping
The dark band is a box doing what the spine could do: it holds the "every point that enforces" examples, but it breaks the file metaphor to do it. The customer list in frame 6 is a ruled 4x4 table: five horizontal rules separate sixteen equal names that spacing alone would group. "decoupled / in_memory / audited" sit in a three-step staircase (306, 426, 546px). They are equals in content but drawn as a descent, and the indent means nothing in Rego. The worst frame is 5, with left edges at 128, 194, 829, 846, 862, 878, 895 (code), 306 and the spine at 264. Even ignoring code indentation, it has four.

## 6. Tempo
The strip moves. The turn is frame 2, where the reader edits the input and sees the decision. The peak is frame 4, where the orange deny messages in large mono are the page's loudest moment. Frames 3 and 5 slacken. Frame 3 is a run of three interchangeable paragraph blocks. Frame 5 is band tail plus empty floor. The page loses pace between the peak and the ending.

## 7. The ending
Yes. The first frame says `default allow := false`, and the last says you are allowed if you play, join, contribute, then closes the brace. That is the best answer to an opening I have seen on a page like this. It is undercut only by the first `allow if {` at line 2, which opens a block that never closes. The page has two `allow if {` and one `}`.

## 8. Pictures
There is one picture, the OPA helmet, and it is used well: desaturated, made into the head of the spine. There is nothing else. There are no diagrams and no logos. The customer logos became plain type in a table, which loses recognition for little gain. The old page's maintainer video is now two text links. No text sits on a busy picture, and there are no generated-image faults because there are no images to fault. The page has almost no pictures, and the one place a drawing would help is the decision flow (JSON in, decision out). That is done as three columns of text.

## 9. The mark of a person
The gutter values. Line 1 reads `false` in red and lines 3 to 5 read `true` in green, so the page evaluates itself as you scroll. The demo also marks each condition line `true` and turns the decision green. Only someone who writes Rego would think to make the page's line numbers report rule results. The agent-tool-calling example ("Tool Bash is not allowed") is also a knowing, current choice for the first tab.

## 10. Faults
- Line 2 `allow if {` is never closed. Line 6 is prose with no value in the gutter, and then the band breaks the spine. For a page built on code, the code is wrong.
- The phone (mobile.png) clips the helmet at the left edge, so the left horn is cut off at x=0. The nav wraps to its own row under the name. `default allow` / `:= false` breaks across lines at the operator. About 250px are empty between "Read the docs" and line 2.
- The band's lede says "Examples from openpolicyagent.org." The customer caption says "The organisations whose logos appear on the openpolicyagent.org home page, read December 2026." Both read as a researcher's sourcing notes, not copy written for a visitor.
- "Open Policy Agent is a Cloud Native Computing Foundation Graduated project" appears at line 7 and again in the footer.
- `in_memory` is set with an underscore and the others are not snake_case-worthy, so the naming convention is half-applied (`decoupled`, `audited`).
- The band's tab labels (`Agent tool calling`, `Kubernetes`, `Envoy`, `API`) are very small and low-contrast grey on near-black.

## 11. Against the old page
What it lost:
- the full colour logo wall, which a buyer scans in a second
- the CNCF mark
- the maintainer video with a human face
- search, "Ask AI", the theme toggle and the Resources/Projects menus
- the Evaluate button that made code literally runnable at the fold

A regular visitor would know where they are: the helmet, the payments policy, the same tabs and the same three closing calls to action are all here. This page looks far more like one person cared about it, and it is the one I would remember tomorrow (`default allow := false` in red). The old page is a competent docs-template stack of boxes, emoji-style icons and cards.

## Three changes, in order of effect

1. **Run the spine through the dark band and close the first block.** Keep the gutter and line numbers going inside the band. Set the deny messages as the gutter values of lines 7 and 8, in orange, so the peak is part of the file and not a different site. Put a `}` after `audited` to close line 2's block. Make line 6's sentence the band's own title, and delete "The same engine answers every point that enforces" so there is one heading, not two.
2. **Cut the dead floor and give each frame one figure.** Remove most of the gaps after `audited`, after line 6, after the band and before the last `allow if {` (together about 1000px). Set `decoupled`, `in_memory` and `audited` flush on one left edge as three rule lines inside the closed block, each with its `true`, instead of a staircase. That way frame 3 reads as one evaluated block rather than three loose paragraphs.
3. **Replace the ruled customer table with something drawn in the motif.** Set it as one Rego set literal on the spine, e.g. `adopters := {"Allstate", "Atlassian", ...}`, with the gutter value `16`. Or restore the real logos in one unruled monochrome row. Drop the five rules. Rewrite both sourcing captions as visitor copy. Delete the duplicate CNCF sentence from the footer or from line 7. Fix the clipped helmet on the phone.

## One thing to protect
The bookend: `default allow := false` with `false` in red in the gutter at line 1, answered by `allow if { play_with_rego, join_slack, contribute }` and the closing `}`. With it goes the live demo where each condition lights `true` and the decision turns green. No revision should soften the hero line into a sentence or turn the ending back into cards.

## One word
composed (only just: the middle, frames 3 to 5, still stacks)

## Scores (1 to 10)
- Idea: 8
- Reach of the idea down the page: 5
- Use of empty space: 5
- Grouping: 5
- Tempo: 6
- Ending: 8
- Pictures: 3
- Finish: 5
- Overall: 6

## Redesign verdict
This page is **better** than the old one: a real idea, a memorable opening and ending, and a calmer surface. It is held back from "much better" by the broken spine in the band, the unclosed block, the dead gaps, the lost logos and the clipped phone header.
