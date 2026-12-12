# OpenFGA home page (unofficial redesign concept): review

Strip frames: 1 hero; 2 "The code that decides who sees what"; 3 the model and six pattern glyphs; 4 "Ask the same question from any service" fan diagram; 5 "Yes, and here is why" path; 6 tuple removed, "allowed: false"; 7 adopters; 8 Grafana quote, CNCF line, start of the closing block; 9 "Anne can. Now ask yours." and the footer.

## 1. The idea
The whole page answers one authorization question, "Can anne view the roadmap?", by drawing it as a path of bonds through a field of dots. That is an idea, not just a style.

## 2. Reach
The idea is visibly at work in frames 1, 2 (the old if-branches each carry a small broken bond, and the `fga.check` line carries a whole one), 3 (types as dots, relations as bonds, and six pattern glyphs drawn in the same dots), 4 (the fan of SDKs into one node), 5 (the path lights up), 6 (one bond greyed out, the answer flips) and 8–9 (the path is drawn again, vertically, with `allowed: true`). The adopter logo row in frame 7, the Grafana quote and the CNCF paragraph in frame 8 could go on any other site unchanged.

## 3. Figure
In the squint, the first screen has no single figure. The headline block and the dot grid weigh about the same, and the large OpenFGA lockup above the headline is a third, competing mass. The two ringed nodes (anne, roadmap) only just come through the blur.
Later frames: 2 has one figure, the headline (the code column is secondary). 3 has one figure, the model code panel; the glyph row under it is a calm second voice. 4 has one figure, the cyan fan. 5 has one figure, the green path, and it is the strongest on the page. 6 has one figure, the half-greyed path. 7 has none: six logos of equal weight under a modest heading. 8 has two of equal weight, the Grafana quote and the closing headline. 9 has one, the vertical path beside "Anne can."

## 4. Emptiness
On the first screen the empty space is a band under the hero and the margin around the lockup: mostly one shape, the dark field the grid floats in. Frame 5's dark band is allowed to be quiet: a big headline, then air, then the path. There is one gap that reads as a failure to load. In frame 2 the left column ends about 300px before the code column does, which leaves an empty block between "copied into every service that needs to know" and the next section. A smaller hole follows the `false` check line at the end of frame 6/7.

## 5. Grouping
Distance does most of the work, which is good. The dark band behind frames 5–7 is earned because it marks "the answer", but the switch back to the lighter grey at frame 7 is abrupt. Bands are doing distance's job where the CNCF paragraph and the closing block are each separated by a full-width rule (frame 8). The six adopter logos are set as equals although the page then gives Grafana a whole quote, so Grafana is not their equal. The six glyphs in frame 3 really are equals, and are well made. The worst frame is 8, with three left edges: the logo and button column at 90, the CNCF text at about 174, and the quote at about 246.

## 6. Tempo
The strip moves. The turn is frame 2, which names the problem: tangled if-branches. Frames 3–4 build the tools. The peak is frame 5, where the path lights green, and frame 6 answers it by taking one bond away. Frames 7 and 8 are the interchangeable run: logos, a quote and a CNCF note, all proof and all at the same pitch. The page goes flat here just before its ending.

## 7. The ending
Set side by side, frames 1 and 8–9 rhyme. The same grid comes back, but this time the path runs anne → acme → product → roadmap, ends in `allowed: true`, and sits under "Anne can. Now ask yours." It answers the question at the same weight as the opening. This is the best structural decision on the page. The footer below it is tidy and keeps out of the way.

## 8. Pictures
The thing itself is shown, in the right way for a developer tool: real model syntax, real check calls, the real Docker command and the real ports (8080, 8081, 3000). Every made picture is by one hand: the dot-and-bond grid, the glyphs and the fan all use the same vocabulary and the same green-to-cyan ramp. Each shows something particular (a parent-child bond, a blocklist "bond that says no", `user:*`), so none of them is a sticker. No text sits on a busy picture, except that the labels in frames 5, 6 and 9 sit on the dot field. They stay legible, but `allowed: true` in frame 9 slightly overlaps dots. Nothing in the pictures looks generated. The Canonical logo in frame 7 renders as a grey box with faint text and looks broken next to the others.

## 9. The mark of a person
"Blocklists: a bond that says no" and "Public access: everyone, as user:*" (frame 3), and "Take one tuple away and the answer changes with it. Anne leaves acme." (frame 6). Only someone who knows ReBAC would show that the point of the system is that removing one relationship tuple flips the answer with no deploy.

## 10. Faults
- Frame 2: the dead block under the left column (see 4).
- Frame 6: "Take one tuple away…" has no space between the headline and its body text, so the two collide.
- Frame 7: the Canonical logo looks like a failed image.
- Frame 4: the SDK code lines are cut off with an ellipsis (Python, Java, .NET). It reads acceptably, but it is uneven against the JavaScript line, which is shown whole.
- "Blazing fast" puts OpenFGA's own claim in quotation marks, as if quoting someone else. That reads oddly.
- The grey "Example" pills on the code lines (frames 2, 6) read like the maker's caveat, not something written for a visitor.
- Phone: the header is one row (logo, Quick start, Menu), the main links sit behind Menu, and the first screen shows the question, the grid and both actions, so it clearly says what the page is about. Good.

## 11. Seen before
The parts are familiar: a dark developer-tool palette, a geometric grotesk display face, small monospace lowercase cyan eyebrows over each section, a code panel on the right, a logo row and a single testimonial. That eyebrow-plus-headline rhythm is this year's template for infrastructure sites. What is not template is the running Anne example and the path that lights, breaks and returns. The big move is the page's own; the system around it is not.

## 12. Against the old page
The old page had a brighter, more luminous grid (the full green-to-cyan gradient at full strength). It also had a longer logo row (Agicap, AppsCode, Distyl, EarthScope), an animated-terminal Quick Start near the top, and Quick Start as the second thing you saw. The new one moves the Docker command to the end, so a returning developer who wants only the command has to scroll the whole page. A regular visitor would still know where they are: same header, logo, palette, grid and green button. The new page looks far more like one person cared about it. The old one is a hero followed by a 2×3 grid of icon cards in boxes, with a cropped "Open" logo in the header. The new one is the page you would remember tomorrow.

## Three changes, in order of effect
1. **Give the first screen one figure.** Remove the large OpenFGA lockup above the headline (the header already names the product), so that "Can anne view the roadmap?" sits alone opposite the grid. Then raise the grid toward the old page's luminous green-to-cyan, so the two ringed nodes read in the squint as the question's two ends.
2. **Merge frames 7 and 8 into one proof band led by the Grafana quote.** Set the quote as the single figure, then the logos smaller beneath it as its supporting cast, without Grafana's logo appearing twice. Put the CNCF line on the same left edge as everything else, drop the rules, and fix or remove the broken Canonical logo. Use the old page's fuller list of real adopters if more names are wanted.
3. **Close the hole in frame 2 and fix the collision in frame 6.** Let the left column of frame 2 sit vertically centred against the code, or move "With OpenFGA the branches leave your application code…" into the left column under the body text, so no empty block is left. Give "Take one tuple away…" its normal headline-to-body gap. Also offer the Docker command once near the top (one line under the hero buttons, or as the Quick start button's target) for returning developers.

## One thing to protect
The Anne path, which asks the question in frame 1, lights it in frame 5, breaks one bond in frame 6 and answers it in frame 9. Do not let any revision dilute it into a decorative dot pattern.

## One word
**composed**

## Scores
| | score |
|---|---|
| Idea | 8 |
| Reach of the idea | 7 |
| Use of empty space | 6 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 8 |
| Pictures | 8 |
| Finish | 6 |
| **Overall** | **7** |

**Against the old page: much better.** The old page is a stack of boxed feature cards under a strong hero graphic. The new page turns the same graphic into an argument that runs from the first frame to the last.
