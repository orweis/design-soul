# Open Policy Agent home page: final review

Strip frames: 1 hero with the live policy card. 2 adopter logos, then the dark "Every place a decision happens" band with four tabs. 3 "Write the rule. Ask the question. Keep the record." with three numbered columns. 4 the "Rules inside the code / Rules in OPA" comparison box, then a giant `default allow := false` closing. 5 the closing call to action, community links, and the footer.

## 1. The idea
With frame 1 covered, the idea is still there: a policy is code that answers "allowed?", and the page shows that answer being given. Rego is the subject, and the typeface, the cards and the last line are all built from it. This is an idea, not only a style.

## 2. Reach
- **Where the idea is at work:** frame 1 (the hero card: request toggles, the rule, a green ALLOW band), frame 2 (four real policies, each with its input and its decision), and frame 4 (the closing `default allow := false` in red, black and grey mono). The page ends on the line the hero card opened with.
- **Where the content could sit on any site:** frame 3's three numbered columns (01 / 02 / 03, a rule above each) and the two-column before/after box in frame 4. Both are generic SaaS furniture holding OPA-specific words. The logo band in frame 2 is generic too, though it is honest.
- **The thinnest spot:** in frame 2 the decision is a static `{ "allow": false }` box. The hero let me change the input and watch the verdict move. The middle only shows an answer someone else got.

## 3. Figure
- **Squint:** two figures share the first screen. The three-line headline on the left and the dark card on the right weigh about the same. Inside the card, the grey ALLOW band is the brightest block. In colour that band is the one green on the page and it wins. In grey, headline and card tie.
- **Frame 2:** one dominant thing, the large light headline on black. The tab content below it is evenly weighted, and nothing marks the decision as the point.
- **Frame 3:** the stacked three-line headline dominates. The three columns are equals.
- **Frame 4:** at first the comparison box and the giant code line compete. Then the code line wins clearly. It is the best single figure after the hero.
- **Frame 5:** none. It is links and footer, as it should be.

## 4. Emptiness
- **First screen:** the empty space is one shape. A clear channel runs between the headline column and the card, with air above the eyebrow and under "Runs in your browser". It is not scattered.
- **Quiet frames:** the dark band (frame 2) has generous top and bottom padding, and the gap before `default allow := false` is a deliberate breath.
- **Gaps that read as broken:** there are about 250 px of empty cream between the comparison box and the closing line. It holds, because the giant mono line arrives to fill it. In the dark band, the space under the tab panel is a little deep and frames nothing. No gap reads as a failed load.

## 5. Grouping
- **Containers doing what distance could do:**
  - The comparison in frame 4 is a rounded box split into two tinted panels, with a rule between each pair of lines. Three containers are stacked for six sentences.
  - In frame 3, the rules above each numbered column add a fourth system of separation.
  - The tab pills in frame 2 are boxes on boxes: a pill row above two bordered code panels and a third bordered decision panel.
- **Rows that are not real equals:**
  - In frame 3, column 03 ("Enforce it, and keep the log") carries the audit story, which is the real reason a platform team buys OPA. It is weighted the same as "Write the rule once".
  - In the logo band, row one has six names and row two has five, so Intuit hangs at the end of a row with an empty slot beneath it.
- **Left edges in the worst frame:** frame 3/4 has about six (112, 533, 848, 955, then 161 and 768 inside the comparison box). The intro paragraphs park at x≈848 under nothing in every section, so a second spine appears that only text uses.

## 6. Tempo
The strip moves.
- **The turn:** frame 2, from cream to near-black, and from one policy to "every place a decision happens".
- **The peak:** the closing `default allow := false` in frame 4. Typographically it is the page's loudest moment, and it comes late, where a peak belongs.
- **The slack run:** frame 3 and the top of frame 4 ("How it works" columns, then the comparison box). They restate what the hero and frame 2 already showed, in a calmer template. Either could swap places with the other and nothing would be lost.

## 7. The ending
First and last side by side: the hero says "Take the rules out of your code" and shows a card whose first comment is "everything is denied until a rule says yes". The end sets `default allow := false` at headline size and says "Everything is denied until a rule says yes. Write your first one." The same two buttons return. The ending answers the opening at the same weight, not as a footnote. This is the best-made part of the sequence. The community links beside it are tidy, but they are a list sitting next to a climax.

## 8. Pictures
- **Is the thing itself shown?** Yes, in the only way a policy engine can be shown: real Rego, real input and a real decision. The hero card is the product, not an illustration of it.
- **Made pictures:** there are none, so there is no second style and no generated-image faults.
- **Logos:** greyed and quiet, which is right.
- **What is missing:** any person or any place. The old page had a maintainer on video; this one has no human face. Nothing sits on a busy picture.

## 9. The mark of a person
Someone who knows OPA put these here:
- The comment `# everything is denied until a rule says yes` inside the hero policy.
- The green dots beside each satisfied condition, so you see which line made the decision.
- "Alice asks to update Bob's pet. OPA says no.", which turns the stock docs example into a sentence.
- "Test them with `opa test` like any other code".
- "An auditor asks why a request was allowed, and someone reads source code." That last line is the real pain, written by someone who has lived it.

## 10. Faults
- **Mobile header:** it is one row, but it holds only the mark and "Playground". Docs, Ecosystem, Projects, Community and GitHub cannot be reached from the header at all.
- **Mobile first screen:** it shows what the page is about (the headline and the lede), but the card and its ALLOW verdict start below the fold. The phone visitor gets words, not the demo.
- **Maker's notes to themselves:** "All 18 combinations were evaluated by OPA in the Rego Playground; the results are stored here so they appear instantly" under the hero card, and "each policy taken from the OPA site and evaluated in the Playground" in frame 2. Both explain how the page was built, not what OPA does.
- **Orphan:** the heading "Only the owner may update a / pet." breaks with "pet." alone on its line.
- **Small mismatches:**
  - The hero card's "Run this request ↗" and the "Playground" button say the same thing in two voices.
  - The footer text column starts at x≈290 while the content above starts at 112.
- **Nothing is broken, clipped or colliding.**

## 11. Seen before
Yes, mostly.
- **The hero:** a warm off-white ground, a geometric grotesk in tight large sizes, a big left headline against a dark code card on the right, and a pill CTA with an arrow. That is the 2024–26 developer-tool hero (Resend, Vercel templates, a dozen infra startups).
- **The middle:** 01/02/03 columns under hairlines and a "before vs after" two-panel box are stock.
- **What is its own:** the interactive verdict band, and the ending set in Rego at display size. Coherent, partly this year's template, with two moves of its own.

## 12. Against the old page
- **What the old page lost:**
  - The maintainer video, the only human face and voice.
  - The live "Evaluate" buttons in the tabbed section, where you could edit and re-run in place. The new page shows stored answers.
  - The full Docs / Resources / Search / Ask AI header. On the phone the new header drops all of them.
  - The orange survey banner, which is now a quiet "News:" line at the bottom. That is probably correct.
- **Would a regular know where they are?** Yes: the same mark, the same payments policy in the hero, the same four tabs (API, Envoy, Kubernetes, agents), the same logos and the same three community destinations.
- **Which looks more like one person cared?** The new one, clearly. The old page is a docs-theme assembly with clip-art emoji icons (gear, lightning, magnifier), a centred logo-plus-paragraph and an unanchored stack.
- **Which would I remember tomorrow?** The new one: the green ALLOW and `default allow := false`.

## Three changes, in order of effect
1. **Let the four tabs in frame 2 work like the hero card.** For each tab, show the two or three input fields as toggles and swap in the stored Playground result as a green ALLOW / dark DENY band, exactly as the hero does. Then the idea "change the question, watch the answer" reaches the middle instead of stopping at a static `{ "allow": false }`. The results already exist, because the maker evaluated these policies.
2. **Replace frame 3's three numbered columns and the frame 4 comparison box with one drawing in the card's language.** Draw a single request travelling service → OPA (rule) → decision band → decision log line. Hang "write once in Rego", "`opa test`" and "replay for audit" on it as annotations, and put the three "rules inside the code" pains in a muted strike-style margin beside it. That turns the slack run into a second figure and removes two container systems and three left edges.
3. **Fix the phone.**
   - Put Docs, Ecosystem, Community and GitHub behind a menu control in the one-row header.
   - Bring the verdict into the first phone screen: cut the lede to its first two sentences and put a compact strip under the headline with one toggle (`transaction.amount` 1000 / 1500) and the ALLOW/DENY band.
   - While there, rewrite the two maker's notes as visitor copy, for example "Results from the Rego Playground."

## One thing to protect
The hero card with its green ALLOW band, and its echo at the end, `default allow := false` / "Everything is denied until a rule says yes." Those two moments are the page's idea, made of the product itself.

## One word
**composed**: idea, space and sequence are all present. The middle sags toward stack, so it is composed with a template-shaped waist.

## Scores
| | Score (out of 10) |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 6 |
| Use of empty space | 7 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 8 |
| Pictures | 5 |
| Finish | 7 |
| **Overall** | **7** |

## Old vs new
New is **much better** than the old page. It has a real idea carried from first screen to last, one typographic voice instead of a docs theme with emoji icons, and an ending that answers the opening. It loses the maintainer video, live in-place evaluation in the tabs, and full navigation on the phone.
