# OpenFGA home page (redesign concept): fresh-eyes review

Strip frames used below: 1 hero and logo row · 2 "Three steps. No if statements." with steps 01–02 · 3 end of step 03 and "Run it on your machine in one command" · 4 the docker command, port row, "Next" button, start of "The four questions teams ask first" · 5 the four boxed answer cards and the start of the light band · 6 the light band ("Without a model, every new sharing feature is one more `if` in every service") and "Run your first check today" · 7 footer.

## 1. The idea
With frame 1 covered: permissions become one readable model and one question, *can anne view new-roadmap?*, and the page proves it with the same three objects all the way down. This is a real idea, not just a style. The hero card makes it concrete: a `check()` call, a small graph of anne → folder planning → document new-roadmap, three switches for the facts, and `allowed: true` with a plain-English reason.

## 2. Reach
The idea is visibly at work in frames 1, 2, 3 (model, tuples and `fga.check` all use anne, planning and new-roadmap) and again in frame 6 (the `if` chip in the light band, and "a line in the model"). Frame 4 holds up partly: the docker command and port row are specific to the product, but they no longer use the example. Frame 5 could be lifted onto any dev-tool site unchanged. It is four boxed "FAQ" cards with an eyebrow quote, a heading, body copy and a link. The footer in frame 7 is generic, as footers are.

## 3. Figure
Squint: the headline "Permissions you can read." is the one figure, and the diagram card is a close second. They nearly tie, which is acceptable because they are one statement and its proof. Later frames:
- Frame 2: one dominant thing, the "Three steps" headline, with the code stacks as the body.
- Frame 3: "Run it on your machine" dominates.
- Frame 4: several things of equal weight (command bar, four port cells, a gradient button, a new section heading).
- Frame 5: four cards of equal weight, with no figure.
- Frame 6: one figure, the light band's sentence, the strongest single moment below the fold.
- Frame 7: none, correctly.

## 4. Emptiness
On the first screen the empty space is one shape: the dark field under and around the headline and between the two columns. It is calm and whole. The light band in frame 6 is the quiet frame, and it earns its quiet. The fault is frames 2–3: the left column holds the "How it works" intro and then sits empty for about 1,300px beside steps 01–03. It frames nothing and reads as a sticky element that failed to stick. The same happens above "Run it on your machine" in frame 3, where a wide band of nothing sits between the last code card and the next section's eyebrow.

## 5. Grouping
- Frame 5's four questions are each boxed in a bordered card. Distance and a rule would do the same job, and the boxes make the frame the most template-like on the page.
- The cards are not equals. "We already have roles" is the real objection and carries the Zanzibar lineage. "Will it fit our stack" is a list of SDK chips, and "Who owns this" carries a hatched CNCF glyph that no other card has. The 2+2 layout with unequal widths (wide/narrow, then narrow/wide) shows the unevenness without resolving it.
- The four port cells in frame 4 are rightly separated by top rules only.
- Worst frame for left edges: frame 5, with about five (section text at 100, card inner text at 133, right cards' inner text at about 870 and about 660, and the glyph).
- Frame 2 has three: the intro at 100, the step numerals at about 655, and the step text and code at about 742.

## 6. Tempo
The strip does move. The turn is frame 6, where the page goes from dark to pale and from instruction to argument: "Without a model, every new sharing feature is one more `if`." That is also the peak. Frames 4 and 5 are the slack run: "Next" button, a section break, then four interchangeable cards. Frame 5's cards could be shuffled with no loss. The order also stalls. The page asks the visitor to run docker (frame 4) and then argues why they should care (frames 5–6), so the argument arrives after the action.

## 7. The ending
Frame 1 asks `check(user:anne, viewer, document:new-roadmap)` and answers `allowed: true` in a drawn card. Frame 6/7 ends on "Run your first check today." at large weight with one button, plus a ruled list of GitHub, CNCF Slack and Contribute. The words answer the first frame ("your first check" echoes the hero's check), and the heading carries real weight, so it is not a small note above the footer. But it answers in type only. The picture that made frame 1 is absent, and the right half is a link list.

## 8. Pictures
The thing itself is shown: the hero graph is OpenFGA's own model drawn and evaluated, with a dotted, inactive "viewer (direct)" edge that shows the difference between direct and inherited access. It is particular and one hand made it. All the code blocks share its palette and type. Two stickers: the hatched CNCF square in frame 5, a lone icon in an otherwise imageless set, and the logo row, where Canonical's mark renders as a grey box next to the word and so looks unlike its neighbours. No text sits on busy imagery. There are no generated-image faults. After the hero the diagram is never drawn again, so the page has one picture.

## 9. The mark of a person
Several details, and they are the page's strength:
- The dotted, off "viewer (direct)" edge, which shows that anne's access is inherited and not granted.
- The tuple comments ("// the roadmap lives in that folder").
- Step 03's aside, "Need a list instead of a yes or no? Ask which objects a user can see". This is ListObjects, which only someone who has used the API would mention.
- The port row's ":3000 Playground, to model and test locally" and "memory — default store".

## 10. Faults
- Step 03's code card clips: `"document:new-roa` is cut at the right edge, with no wrap and no fade. Step 02's first tuple line also runs flush to the card edge.
- The caption under the hero card ("Illustration computed in this page from the model below, not a live server.") reads as the maker explaining themselves and not as something for a visitor. Shorten it to "Toggle a fact; the answer follows the model below."
- The Canonical logo shows a grey square artifact.
- The empty left column in frames 2–3 (see 4).
- Phone:
  - The header is one row (logo and Get started), but Docs, Modeling, API, Blog and GitHub do not appear, and there is no menu icon. The main links cannot be reached from the header.
  - The first phone screen does say what the page is about (headline, the one-model/one-question sentence, CTA).
  - The diagram only begins at the very bottom of the first phone screen, and its "viewer" label collides with the edge line.

## 11. Seen before
Yes, largely. This is the 2024–25 dev-tool landing page:
- a near-black ground with a green-to-cyan gradient pill CTA
- monospaced lowercase eyebrows ("How it works", "Try it now", "Before you commit")
- a geometric grotesque display face with tight leading
- a code-card hero on the right, a greyscale logo strip, then a bordered-card grid

You see it on Supabase, Resend, Turso, Neon and many Vercel templates. What lifts it above the template is the working permission graph and the single example that carries through the steps. The single light band is also a good, slightly rarer move.

## 12. Against the old page
What the old page had that this one lost:
- The dot-and-connector grid art. It was decorative, but it was a recognisable brand image of nodes and relations and the one picture you would remember.
- The GitHub star count in the header.
- A visible Twitter/Slack/GitHub cluster and "Ask AI".
- A dedicated "ReBAC resources" block. Zanzibar Academy, the Playground and the podcast survive only in the footer.

A regular visitor would know where they are: the logo, the green-to-cyan palette, the dark ground, the docker command, the logo row and the same four feature themes all carry over. Which looks cared for: clearly the new one. The old page is a stack of an icon-grid of features under a generic "Fine-Grained Authorization" headline. The new one argues, teaches with one example, and has a turn. Which would you remember tomorrow: the new page's "Permissions you can read" plus the anne/roadmap graph, though the old dot grid was the stronger standalone image.

## Three changes, in order of effect
1. **Pin the hero's graph in the empty left column of frames 2–3 and light it step by step.** At step 01 draw the types and edges; at step 02 switch on the two tuples; at step 03 show `allowed: true`. That fills the void with the page's own picture and carries the idea through the steps.
2. **Replace the four boxed cards in frame 5 with an unboxed list spaced by distance and rules, and give "We already have roles" a drawing.** Make that the exception: a small drawing in the hero's style that shows a role as one more relation on the same anne/planning/new-roadmap graph (for example a `member` of a team that is `viewer` of planning). Let the other three answers be plain rows. Then move the light band ("Without a model…") ahead of the docker section, so the argument comes before the action.
3. **Close on the hero's own picture.** Put the `check(user:anne, viewer, document:new-roadmap)` line and its `allowed: true` result beside "Run your first check today", at the hero card's size, in place of the GitHub/Slack/Contribute list. Move that list into the footer's Community column, which already holds the same links. In the same pass, wrap or fade the clipped code lines, give the phone header a menu, and rewrite the hero caption for the visitor.

## One thing to protect
The hero card: the evaluated anne → planning → new-roadmap graph with its switches, its dotted inactive direct edge, and `allowed: true` with a plain-English reason. Protect the single example that runs from it through the three steps.

## One word
**composed**, narrowly. The idea, the quiet and a real turn are all present, but frames 4–5 sag back into a stack.

## Scores (1–10)
| | |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 6 |
| Use of empty space | 6 |
| Grouping | 6 |
| Tempo | 6 |
| Ending | 6 |
| Pictures | 6 |
| Finish | 6 |
| **Overall** | **7** |

## Old vs new
**Much better.** The new page has an idea, a teaching example that runs through the page, and a turn. The old page has none of the three. The only loss that matters is the old dot-grid brand image.
