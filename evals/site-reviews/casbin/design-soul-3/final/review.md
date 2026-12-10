# Apache Casbin home page (redesign): final review

Strip frames are numbered 1 to 10 for the new page and 1 to 7 for the old page (before/).

## 1. The idea
With frame 1 covered, the page still makes one argument. Your authorization logic lives in one small file, and you change behaviour by editing that file while the single `e.Enforce("alice", "data2", "write")` call in your code stays the same. Each section is a diff to that file, and each diff changes the answer. This is an idea and not just a style.

## 2. Reach
The idea is visibly at work in frames 1, 2 (the four PERM sections, then "Add a role" with + and − gutters and a struck-out matcher), 3 (`→ true`, then the table "The line that makes it"), 4 ("Through all of that, your code has not changed"), 5 (dark band, "Change the effect. Deny wins." as a diff), 6 (giant `false`, then the same call in eight languages), 8 ("The whole file, as it stands", with its features pinned to line numbers) and 9 ("Write yours.", the same file with its values blanked and a cursor on `r =`). Even the footer says `# end of model.conf`.
Liftable onto any site: frame 7, the adopters wall (a large text list of company names under a stock "Hundreds of projects… Fortune 500 to startups" line), and the star-count paragraph above it. The footer link columns are generic too.

## 3. Figure
In the squint, the headline "Your access control model is a file." is the one figure. The model.conf block is a long grey second mass under it, and the button is a dark chip. The `→ false` result is almost invisible in the squint, although it is the punchline of the screen.
Later frames:
- Frame 2: one figure, the "Add a role" diff. The PERM table above it is quieter and correctly subordinate.
- Frame 3: one figure, the model table.
- Frame 4: one figure, the "Through all of that" sentence.
- Frame 5: one figure, the deny diff on dark.
- Frame 6: one figure, the giant `false`. This is the strongest single object on the page.
- Frame 7: one figure, the adopter list, which is heavy and almost shouts.
- Frame 8: one figure, the whole file with marginal notes.
- Frame 9: one figure, "Write yours." with the blank file, though the CTA beside it is weak.
- Frame 10: none, a footer.

## 4. Emptiness
On the first screen, the empty space is one large shape: the whole right half, from about x=920 to the edge, top to bottom. Everything else is stacked against the left gutter rule. Because it is one shape it reads as a choice, but it frames nothing. The answer to the question asked on that screen (`→ false`) sits small at the bottom left instead of using it.
Quiet frames are allowed: frame 4 is almost all air around one sentence, and frame 9's blank file is quiet. No gap reads as a failed section. The largest gaps, about 250px around the adopter list and before "The whole file", are consistent with the page's spacing rhythm, so they read as breaths.

## 5. Grouping
Distance does most of the work, which is right. Rules and boxes appear only where they mean something: diff highlights, the dark band for the one behaviour change, the hairlines in frame 8 tying notes to lines, and the gutter rule that runs the length of the page like an editor margin.
Rows that are not really equals:
- The hero CTA row puts a primary button, a "Get started" link, a plain-text "OpenSSF Best Practices: passing" and a "v3.11.0 released" link on one baseline. Two of those are actions and two are status, so they should not share a row.
- The language list handles this well: Go is set larger as the one exception.
- The adopter list gives Alibaba and ETH Zürich equal weight, which is fine for a list.

Worst frame for left edges: frame 8 has five. They are the gutter numbers (about 95), code (136), the hairlines (878), note text (930), and the "Write yours" side text, which drops to 984. Sidenotes elsewhere also sit at 984 (frames 2 and 5) and at 666 (the PERM table). The right column has two or three edges where it should have one.

## 6. Tempo
The strip moves. It runs as a statement (frame 1), a definition (frame 2), a first edit that gives `true` (frames 2 and 3), a survey of models (frame 3), and a pause (frame 4). The turn is frame 5, where the page goes dark and deny wins. The peak is frame 6, the red `false` at poster size. After that it resolves: everything is in every language (frame 6), who uses it (frame 7), the whole file (frame 8), and your turn (frame 9).
Partly interchangeable: frames 8 and 9 are both a full model.conf at the same size on the same light ground. The second blank copy loses some force by following the full one so closely. Frame 7 is a weight spike that does not belong to the sequence.

## 7. The ending
The ending answers the opening in kind. Frame 1 is the file with an answer, and frame 9 is the same file blanked with a cursor: "Write yours." The headline is at nearly the hero's size. But the action is not at the same weight. The editor button, "Get started" and `go get` sit in a narrow right column at x=984, smaller than in the hero, so the call to act is a side note beside a blank form.

## 8. Pictures
The thing itself is shown as text: real model and policy files, a real call, a real result, and a stated run ("Run in PyCasbin 1.43.0 with these exact files"). That is honest and particular.
What is never shown is the online editor, which the page sends you to twice. The old page showed it with its role-inheritance graph. There are no made illustrations, so there is no question of one hand, no stickers, no text on busy pictures, and no generated-image faults. The gopher mascot appears only in the header and the footer, and the old page's logo wall has been turned into type.

## 9. The mark of a person
Several details could only come from someone who knows the subject:
- The model table in frame 3 reduces ACL, RBAC with domains, ABAC, RESTful, Priority and Deny-override to "the line that makes it", with only the changed fragment tinted.
- The Rust row is written `e.enforce(("alice", "data2", "write"))?`, with the tuple and the `?`.
- The marginal note "Not authentication… is not designed as a password container" is pinned beside `r = sub, obj, act`.

## 10. Faults
- The giant `false` in frame 6 hangs left across the gutter rule, so the "f" crosses the line at x=120. It reads as a collision, not a deliberate break, because nothing else on the page breaks the rule.
- The gutter rule stops under line 8 of the blank file and restarts at the footer hairline. The gap looks unfinished.
- Header: "Search Ctrl K" is bare text with no field or affordance, and it reads as a label.
- Text written as the maker's notes to themselves:
  - "The other seven were not run for this page."
  - "as shown on casbin.apache.org on 10 December 2026"
  - "Names as listed on the Apache Casbin home page." This sits on what claims to be that home page.
  - The dated star-count sentence.
  These are provenance notes for a reviewer, not copy for a visitor.
- Phone: the header is one row (gopher, name, Menu), and the main links sit behind Menu. The first screen shows what the page is about (headline, subhead, both CTAs, the start of model.conf). But the `→ false` answer falls below the fold, so the phone's first screen asks no question. Line 8 of the matcher wraps with a hanging indent, which is acceptable.

## 11. Seen before
The typeface pairing (Inter-style grotesk with a mono), the off-white ground, the indigo button and the big bold left-aligned headline are this year's developer-tool template (Linear, Vercel and Resend family). The giant single coloured word on a dark band is a known poster move from Vercel and Stripe Sessions-style pages. What is not template is the page's spine: an editor gutter rule down the left, and the whole page told as successive diffs to one file with a running answer. That structure is its own.

## 12. Against the old page
What the old page had that this one lost:
- Instant recognition from colour (the purple gradient hero).
- A logo wall, which reads faster than a list of names.
- Language icons.
- A screenshot of the real online editor with a role graph. This was the one picture of the product's tool.
- The Apache Incubator mark.

A regular visitor would still know where they are from the gopher, the name and the identical nav. The old page is a stack of stock sections: a gradient hero with a typing word, three icon features, alternating clip-art rows (scales, database cylinders, a generic icon tree) and a logo grid. The new page looks far more like one person cared about it, and the red `false` is what you would remember tomorrow.

## Three changes, in order of effect
1. **Make the ending act at the hero's weight, and show the editor.** Under "Write yours.", put a real screenshot of the online policy editor loaded with this page's final model and policy, with its role graph showing alice → data2_admin → data2 and the result `false`. Then set "Open the online editor" in the left column at the hero button's size instead of the 984px side column. The editor exists and the old page already shows it, so nothing is invented.
2. **Make the first screen's answer the figure.** Move `e.Enforce("alice", "data2", "write") → false` into the empty right half of the first screen, level with the matchers line, at headline weight. The squint then has a question and an answer, and the empty half frames something. On the phone, tighten the subhead and the CTA stack so the answer line reaches the first screen.
3. **Turn the provenance notes into data, and align the right column.** Delete the dated star-count sentence and add stars as a third column on each language row (`pycasbin 1.8k` beside the Python call). Replace "Run in PyCasbin… The other seven were not run for this page" with the plain `→ false` line. Replace "Names as listed on…" with only the "All adopters" link. Put every sidenote (frames 2, 5, 8 and 9) on one right edge. Also pull the giant `false` back inside the gutter rule, and close the rule's gap before the footer.

## One thing to protect
The running question: one unchanged `e.Enforce("alice", "data2", "write")` carried through each diff of the same file, from `false` to `true` to the red poster-size `false` on the dark band. That sequence is the page.

## One word
**composed**

## Scores (1 to 10)
| | |
|---|---|
| Idea | 8 |
| Reach of the idea | 8 |
| Use of empty space | 6 |
| Grouping | 7 |
| Tempo | 7 |
| Ending | 6 |
| Pictures | 4 |
| Finish | 6 |
| **Overall** | **7** |

**Old versus new:** the new page is **much better** than the old one.
