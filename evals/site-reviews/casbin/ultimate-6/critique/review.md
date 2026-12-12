# Apache Casbin home page: fresh-eyes review

Strip frames are numbered 1–11. "Old page" means `before/`.

## The fresh-eyes questions

**1. The idea.** One small Casbin model (R, P, g, E, M), a three-row policy and one question ("Can alice read the article?") are taken apart section by section. Then one line of the matcher changes and the same question comes back `true`. This is an idea, not a style: the page is the worked example from the docs, told as a plot.

**2. Reach.** The idea is clearly at work in frames 1, 2 (R: handlers versus one `Enforce` call), 4 (P: the same five CSV rows, enlarged), 5 (M: the diff with the before/after truth table, the best frame), 6 (the model table, where each model is one underlined line) and 10 (the same card, now answered). It works more weakly in frame 3: the language table repeats `"model.conf", "policy.csv"` in every row, which is the right point, but the two "unchanged" file cards beside it are filler. Three blocks could sit on any site unchanged. The first is the embedded online-editor screenshot (frames 6–7). The second is the logo wall (frames 8–9), and the third is the footer (frame 11). The "#" note in frame 9 ("Not in model.conf: checking a password…") is in the idea's own voice, which is good.

**3. Figure.** In the squint, the white R/P/E/M card under the headline is the one figure. The headline comes second, and the white "Get Started" button is a small third spot. Later frames, one by one:
- Frame 2: the handlers code block dominates, a clear single figure.
- Frame 3: the language table, with the side cards competing weakly.
- Frame 4: the big CSV block, though the four-row facts table beside it has nearly equal weight.
- Frame 5: the magenta `+` diff bar, unmistakable.
- Frame 6: the model table, then the editor screenshot fighting it as the frame turns.
- Frame 7: the editor screenshot, dark and dense, the heaviest thing on the page after the hero. It is not the idea.
- Frames 8–9: the logo grid, many items of equal weight, as a wall should be.
- Frame 10: the card with the big green `true`.
- Frame 11: none, which is right for a footer.

**4. Emptiness.** On the first screen, the empty space is one shape: the upper-left block above the headline, between the News pill and "Change who can do…". It is a little arbitrary, because the headline sits low to line up with the intro at right rather than for a reason. Frame 9's "#" band is allowed to be quiet, and it works. Gaps that frame nothing:
- under the "unchanged" file cards in frame 3 (the left column ends about 400px before the table does);
- the empty lower half of the request column in the hero card (under the "?" note);
- in frame 10, the model.conf rows are stretched apart to match the tall right column, so the code looks dropped rather than set.

**5. Grouping.** The rules and boxes doing distance's work:
- Frame 3: the two "unchanged" cards are boxed when a caption could do it.
- Frame 4: the CSV sits in a white box on a lilac band, beside a ruled table. That is two containers for one statement.
- Frames 6–7: the screenshot carries its own frame, header and footer bar, so it is a page inside the page.
- Frames 8–9: the logo grid has hard cell rules, plus an outer box, plus a stats panel boxed inside the same box.

Rows of false equals:
- In the logo grid, AWS and Microsoft sit at the same weight as an unreadable wordmark (row 3 far right), a near-invisible VMware and a speck-sized "phereon".
- In frame 6's model table, ACL and RBAC are the lesson, while Bell–LaPadula and Priority are reference. They are set as equals.

The worst frame for left edges is frame 3: section letter at 160, heading at 232, file cards at 232, table icons at 580, language names at 624, code at 750. That is five or six edges.

**6. Tempo.** The page moves:
- Frame 1 sets the question.
- Frame 2 is the pain.
- Frames 3–4 are the slower middle (languages, storage).
- Frame 5 is the turn and the peak: the strike-through line, the magenta added line and the falses turning true.
- Frame 6 is the payoff ("RBAC was one line. So is the model you need next."), which is a good second beat.
- Frames 7–9 drop out of the story into stock site furniture (editor screenshot, logo wall).
- Frame 10 returns.

Frames 3 and 4 are close to interchangeable ("it works in X languages" / "it works with Y databases"). Frames 7 and 8 are a long flat run between the payoff and the ending.

**7. The ending.** Frames 1 and 10 are the same card, the same purple and the same type size. Frame 1 has a dashed "?" and the plain `r.sub == p.sub` underlined. Frame 10 has a green `true`, the path "via editor → viewer", and `g(r.sub, p.sub)` underlined. That answers the first frame at full weight, and it is the right ending. Two things weaken it. Frame 10 repeats the "Get Started" button and adds a gopher with a `go get` box in a cramped column. And the headline "One line changed. Alice can read." gives away the answer before the eye reaches the `true`.

**8. Pictures.** The thing itself, Casbin's model file and policy, is shown everywhere. That is the page's strength. The made pictures are not by one hand. The hero card, the diff and the tables are by one hand. The editor screenshot is another hand entirely: a condensed, squashed-looking font, dark panels, a 2014-style graph. It reads as a bitmap of another product dropped in. The dashed "?" circle in the hero is a sticker; it stands for "unknown" and shows nothing particular. No text sits on a busy picture. There are no generated-image faults. The logo wall has several marks too small or too faint to read: VMware, Microsoft, Bose, row 3 far right, "phereon".

**9. The mark of a person.** The left-margin letters R / P / g / E / M match the `[request_definition]`… sections of a real model file. The lower-case, greyed `g` is right, because `g` is optional, unlike the other four. The wavy underline moves from `r.sub == p.sub` to `g(r.sub, p.sub)`. In frame 5, the truth table keeps `bob, article, edit` false and says why ("bob is a viewer"). Only someone who knows Casbin would choose those details.

**10. Faults.**
- The hero note "The matcher decides. Its first test is underlined." reads as the maker explaining their own diagram, not as copy for a visitor.
- "M and E" as a section label (frame 6) reads like a note to self.
- The theme toggle at top right is a tiny half-moon glyph in a large empty box; at a glance it reads as a broken icon.
- In frame 10, the model.conf rows are spaced unevenly to fill height.
- On the phone, the header is one row (logo plus menu), and the first screen says what the page is about. The hero card stacks model.conf then goes straight to "request"; I can't see policy.csv between them in the frame I have. If it has been dropped on mobile, the `g, alice, editor` row that the whole story needs is missing there.
- The diff bar in frame 5 runs wider than the content column on both sides. That is deliberate, but it is the only element on the page that breaks the column.

**11. Seen before.** The shape is this year's developer-tool landing page. It has the news pill above the headline, a tight grotesk headline in white on indigo, a code card that overlaps the hero band, alternating white and lilac bands, a logo grid and a four-column dark footer. Vercel, Resend, Turso and a hundred Docusaurus redesigns use it. The headline typeface and the gradient diff bar are stock too. What is not stock is the R/P/g/E/M spine and the single example carried from the first screen to the last.

**12. Against the old page.** The old page was a generic hero with a rotating "for web apps / clouds" word, icon-row features, clip-art databases, scales and a "role manager" circuit tree. The new page lost the dark-mode toggle's clarity, the logo strip in the first screen (social proof now waits until frame 8), and the old page's centred simplicity. A regular visitor would know where they are: the same nav, purple, gopher, News pill and editor screenshot. The new page clearly looks like one person cared about it, and it is the one I would remember tomorrow because of the alice question and the diff. The old one I would forget by the time I closed the tab.

## The brief's four questions

**1. Novelty.** I have seen the shape before. Frame 1's layout (pill, two-column hero, overlapping code card), frame 4's lilac band, frames 8–9's logo wall and frame 11's footer are this year's template. Two frames could only belong to this subject: frame 5, where one matcher line is struck and replaced and the falses turn true, and frame 6, where each authorization model is reduced to the one line that defines it, with its file name. Frame 10 belongs to the subject only because frame 1 set it up.

**2. Wow.** Frame 5, the diff with the before/after truth table and the reasons ("alice → editor → viewer"). Second choice is frame 6's model table. The first screen is not one of them. It is clear and well made, but the "?" sticker and the explanatory note make it read as a diagram waiting for a caption, not a moment.

**3. Cohesion.** Yes. The R/P/g/E/M model card, and especially its `[matchers]` line with the wavy underline, returns in a changed state:
- Frame 1: the full card, plain matcher underlined, answer "?".
- Frame 2: the underline moves to the `Enforce(u.Name, "article", "read")` call, which maps to `r = sub, obj, act`.
- Frame 3: model.conf and policy.csv "unchanged" beside every language.
- Frame 4: the policy rows enlarged, the underline on `adapter`.
- Frame 5: the matcher line struck and replaced.
- Frame 6: every model's matcher line, each underlined at its defining test.
- Frame 10: the full card again, new matcher underlined, answer `true`.

The section letters in the margin (R, ↳, P, M, M and E, ✓, #) carry it too. Frames that could go without loss:
- Frame 7's editor screenshot. A link already exists in the hero, and the ending's "Or try this model in the online editor" link carries it better.
- The "unchanged" file cards in frame 3.
- Most of the logo wall's second half.

**4. Compelling.** The page wants me to Get Started (install) or open the online editor. I do feel a reason. The moment is frame 5's bottom row: `bob, article, edit`, false before, false after, "bob is a viewer". It shows the change is precise, not just permissive. That line makes me trust the one-line edit. The rest of the page, the logos especially, is just cool.

## Three changes, in order of effect

1. **Cut the embedded online-editor screenshot (frames 6–7).** Put the "Open the editor" link under the frame 6 model table, as one line: "Load any of these in the online editor". The page goes straight from the model table into proof of use, the flat run in the middle disappears, and the only second visual hand on the page goes with it.
2. **Make the hero's request column show the question as an open result.** Put `alice, article, read → ?` in the same large type that frame 10 uses for `true`. Delete the dashed "?" circle and the "The matcher decides. Its first test is underlined." note. Then change the frame 10 headline to something that does not give away the answer before the card does, for example "One line changed." alone, and let the big `true` say "Alice can read". Frame 1 and frame 10 then become a true before-and-after at identical weight.
3. **Shrink the logo wall into one ruled row of the 12 most legible marks, with no cell borders, under the stats.** Drop the boxed stats panel and the illegible marks. Keep the "See all users" link. Also remove the "unchanged" file cards from frame 3 and let the language table span the column. Together these fix the worst left-edge count and the false-equal rows.

## One thing to protect

Frame 5: the struck-through matcher, the single added line, and the truth table whose third row stays false with its reason. That is the page's argument in one frame. Revision must not decorate it, shorten the table, or swap the real policy rows for something generic.

## One word

**composed** (with a stack in the middle: frames 3–4 and 7–9)

## Scores

| | |
|---|---|
| idea | 8 |
| reach | 7 |
| space | 6 |
| grouping | 5 |
| tempo | 7 |
| ending | 8 |
| pictures | 6 |
| finish | 7 |
| overall | 7 |
| novelty | 6 |
| wow | 7 |
| cohesion | 8 |
| compelling | 7 |

Against the old page: **much better.**
