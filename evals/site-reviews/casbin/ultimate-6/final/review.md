# Apache Casbin home page: redesign review

**1. The idea.** Your whole authorization model is one short file. The page shows that file as R/P/g/E/M sections. In the hero it asks "can alice read the article?" and leaves the answer as "?". The page then goes through the file section by section, and at the end it changes one line and the answer becomes "true". This is an idea, not a style.

**2. Reach.** The idea is visibly at work in frames 1, 2, 3, 4, 5, 6 and 8. The left-hand letter gutter (R request, ↳ enforcer, P policy, M matchers, M models) carries the file's own section names down the page. The wavy pink underline marks "the part that changed" every time it appears. The content in frame 7 could be lifted onto any other site unchanged: the logo wall, the stars and the version numbers. The "# Not in model.conf" note at the top of frame 8 brings the idea back.

**3. Figure.** In the squint, the figure is the white model card sitting low across the purple. The headline is a close second, so the card and the headline compete a little, but the card wins on area. Later frames:
- Frame 2: one dominant thing, the headline over the before/after code.
- Frame 3: one, the language table.
- Frame 4: two of equal weight, the CSV card and the adapter list, and they split the frame.
- Frame 5: one, the gradient "+" diff line. This is the strongest single mark on the page.
- Frame 6: one, the models table.
- Frame 7: several of equal weight. Stats, logos and copy are all at the same volume.
- Frame 8: one, the resolved card with "true".

**4. Emptiness.** On the first screen the empty space is one shape: the purple field above and left of the headline, running into the gap between the headline and the right-hand intro text. It is tidy, but the headline floats a little low in it. Frame 5 is allowed to be quiet: there is a long purple run below the answer table. The white band between the hero and "Every new role…" (top of frame 2) and the white run before the users band (end of frame 6 into frame 7) are larger than they need to be. They read as padding, not as rests, but neither looks like a section that failed to load.

**5. Grouping.** Section background bands (white, lavender, purple, white, lavender, white, purple) do the separating that the letter gutter and the headlines already do. Seven band changes on one page is more than the story needs. Rows of equal items that are not really equals:
- In frame 3, Go has 20.5k stars and Lua is a much smaller port, yet every row has the same weight.
- In frame 6, ACL and RBAC are the everyday models and Bell–LaPadula is a curiosity, yet the rows are equal.
- In frame 7, Apache Incubator (a status) is set in the same row as three numbers.

The worst frame is 5, with four left edges: the diff bar bleeds to x≈104, the "−/+" and the answer table sit at 160, the headline and code sit at 232, and the "After the edit" column starts at 739.

**6. Tempo.** The strip moves. The turn is frame 5, where the page goes dark, shows the one-line diff and flips three answers from false to true. That frame is also the peak. Frame 6 cashes it in ("RBAC was one line. So is the model you need next."). Frames 3 and 4 are close to interchangeable, two "it works everywhere" lists in a row (languages, then storage). Frame 7 is a flat stop between the models table and the ending.

**7. The ending.** Frames 1 and 8 are the same card at the same size and weight. The "?" has become a large green "true", the matcher line carries the underline, and the request column now holds Get Started and the install line. The last frame answers the first, in full, at the same weight. This is the best-made part of the structure.

**8. Pictures.**
- The thing itself is shown all the way down: real model.conf, policy.csv, enforcer calls in ten languages, and real model lines with their repository filenames. There are no illustrations, which is right for this subject.
- The language icons and customer logos are third-party marks, so they come from many hands. They are small and kept in rows, so they do not break the page.
- No text sits on a busy picture. There are no generated-image faults.

**9. The mark of a person.**
- In the gutter, the "g" between P and E is set smaller and lighter than R, P, E and M. Only someone who knows that role_definition is the optional section of the PERM model would do that.
- Frame 5's footnote: "The policy never named alice in a p line, so comparing names found nothing. Following g finds her role."
- The "# Not in model.conf" comments in frame 8, which say what Casbin does not do.

**10. Faults.**
- In the ending card (frame 8), the install line wraps mid-path as "github.com/casbin/casbin/v" / "3". The narrow request column also pushes Get Started and the editor link into a cramped stack.
- In frame 5, the "Before the edit" column's "false" is set so faint on purple that it is barely readable.
- The hero "?" only says the page is unresolved if you scroll. Some visitors will read it as a missing result.
- On the phone, the header is one row (logo and menu), and the menu reaches every main link. The first screen shows the headline, the intro and both buttons, then the model card starts, so the page says what it is about.
- The footer's "Unofficial design concept. Not affiliated…" line is a note about the mock-up, not text for a visitor.

**11. Seen before.** The shape is partly familiar. Inter-style bold headlines with tight tracking, a purple hero with a code card under it, and lavender alternating bands are the 2024–26 developer-tool template (Vercel, Resend, Supabase and Linear-style docs homes). What is its own is the PERM letter gutter carried down the page and the "?" → "true" story.

**12. Against the old page.** The old page had two things this one lost:
- A screenshot of the real online editor with its role-inheritance graph (old frame 3). That is the strongest "thing itself" the old page had.
- A much bigger, more confident logo wall (old frame 6).

Its animated "Open-source authorization for clouds / web apps" and "Use Apache Casbin with Java/PHP" also told a skimming visitor the breadth quickly. A regular visitor would know where they are: same nav, same purple, same mascot, same news pill and buttons. The new page looks far more like one person cared about it. The old page is a stack of centred clip-art feature blocks (scales, database cylinders, a stock "network" icon tree in old frames 4–5), and its mobile headline breaks "authorizatio/n". The new page is the one I would remember tomorrow.

## Three changes, in order of effect
1. **Fix the ending card's request column.** Give the request column more width in the final card, or move Get Started and the install line to a full-width strip under the card. Then `go get github.com/casbin/casbin/v3` sits on one line and the green "true" has room to be the peak of the page.
2. **Merge frames 3 and 4 into one "same file, any language, any store" section.** Keep the language table, and show the adapter list as a second column of the same table, not a separate lavender band. Then the run between the problem (frame 2) and the turn (frame 5) is one beat, not two lists.
3. **Bring the real online editor back in frame 7.** Put the actual editor (the old page's screenshot, or the same model loaded in it) next to "Load any of these in the online editor". Pull the logo wall onto one hairline row under it, with the stars and version numbers set as a caption. Then the proof frame shows the product, not a row of stats. Also raise the "false" column in frame 5 to readable contrast.

## One thing to protect
The model card that opens on "?" and closes on "true", tied together by the R/P/g/E/M gutter and the pink underline on whatever changed. Revision must not break that loop.

## One word
**composed**

## Scores
| | score |
|---|---|
| Idea | 8 |
| Reach of the idea | 7 |
| Empty space | 6 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 8 |
| Pictures | 7 |
| Finish | 6 |
| **Overall** | **7** |

**Old vs new: the new page is much better.**
