# Building with Hallmark and Impeccable

Design Soul decides what the page is: the idea, the rules, the score and the space. A builder supplies craft discipline while the files are written, and its own checks afterwards. Use one when it is installed. When neither is, build directly and say so in the summary.

These notes were read from Hallmark 2.0.0 and Impeccable 4.13.1. If the installed version disagrees, read its own entry file and follow that.

## Which one

| The work | Builder |
|---|---|
| A public page or site, new or rebuilt | Hallmark |
| An interface people work in, or a bounded change to one | Impeccable |
| A change inside an existing product with its own design system | the project's system; Design Soul supplies the idea and the critique |

## One act of invention

Both builders have their own step that proposes directions and picks one. Design Soul has already done that, on paper and in the two-frame sketches. Do not run it twice.

- **Hallmark:** take the custom route, using its own word `custom`, and give it the idea, the rules and the score as the chosen direction. Do not let it deal a theme. Its floor, gates, stamp and lint stay in force.
- **Impeccable:** give it the idea and rules as a direction the user has already fixed, so it skips its own roll. Read its craft floor before editing, as its entry file requires.

When a builder asks intake questions and nobody is there to answer, answer from the score and mark the answers as inferred. Never supply a fact this way.

## When the builder and the subject disagree

A builder's budgets are defaults for a marketing page. The score and the subject outrank them. Use the builder's own escape and record the override.

| Conflict | What to do |
|---|---|
| Word or section budgets against the score | The score decides length and section count. A silent beat of one sentence and a dense table are both planned. |
| Word budgets against a list, archive, listing or documentation index | The content is the page. Stamp `copy: verbatim` in Hallmark and build it. Budgets apply to copy you write. |
| Words-per-screen against real code, logs or data shown as evidence | These are pictures. Dismiss the finding with that reason. |
| Banned words or patterns against the owner's own sentences | The owner's sentence stays. |
| Legal, licence and regulatory text | Verbatim and visible, always. A failing gate is reported, not fixed. |
| A colour, typeface or device on the Keep list that the builder calls overused | The Keep list wins. Stage it with more intent than the overused version. |
| A lint that reads a product name or a real term of art as a cliché | The name stays. Dismiss. |
| A builder's refusal of illustration against a subject with its own illustrated world | The subject's world is extended, in its own hand. |

A clean lint bought by cutting the subject is a worse result than a noted override.

## Their checks

Run the builder's lint on the finished page and report the counts as it gives them. For Hallmark:

```
node <hallmark>/scripts/sloplint.mjs <file> --render
```

Fix what it finds unless the table above applies. A fix made after the builder's sweep is not covered by that sweep, so run it again.

The builder's verdict and the fresh-eyes critique are separate judgments. A page can pass every lint and still be a stack with an idea in its first screen. That is what step 7 is for.

## Redesigning a live site you do not own

Build in new files, with the captured page as the content inventory. Carry facts as found and list them. Use the real brand's colours and typefaces where you can identify them, and never redraw a logo. Deliver it as an unofficial concept and say so on the page or beside it.
