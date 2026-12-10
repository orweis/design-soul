# AuthZed home page: Design Soul round 3 summary

Status: revised after one round of fresh eyes (verdict: composed). Draft captures are kept in `design-soul-3/draft/`.

## The idea

A SpiceDB permission check is a walk along a chain of relationships, so the page is one line that asks a permission question at the top and walks down, hop by hop, until it gets its answer.

Rules:
- Shape: one vertical path line on a fixed axis, with ring nodes where each section hangs from it. No boxes or cards.
- Behaviour: things are hops. Items are written as `resource#relation → subject` or hang from a node; a found path fills, a revoked relationship is struck through.
- Limit: Inter and JetBrains Mono only; ink, paper and one signal; no cards, icons, glows, gradient text, logo belt or illustrations other than the path.
- Signal: the AuthZed mark's three colours (#FFB471, #F0546C, #A43189), always in hop order as three solid segments, meaning "a path was found: allowed". Its opposite is a strike-through in the text colour.
- Voice: plain and exact, in the API's own words. "Before support-bot runs a tool, check that it may."
- Rule broken once, at the peak: the line leaves the axis and runs edge to edge in the three colours, over `HAS_PERMISSION` at 140px.

## Story

1. Once every service in your stack, from the web app to the AI agent, has to ask "may this subject do this to that?"
2. Every day your engineers rebuild that answer in each service instead of building product.
3. Until SpiceDB, an open-source, Zanzibar-inspired database, stored the answers as relationships and made every check a path to walk.
4. Because of that one schema covers sharing, teams, tenants, search and retrieval; a revoked relationship is gone from the very next check; checks stay fast at scale.
5. Until finally an AI agent asks before it acts, and gets a yes only where a path exists, across billions of documents.
6. Ever since, AuthZed runs that database for you, and the question at the top has its answer.

Turn and peak: beat 6 (strip frames 6 to 7), about 55 to 65% down. It is the only change of ground (dark to paper), the only horizontal path and the only coloured field. The silent beat comes just before it: "Before support-bot runs a tool, check that it may." The first frame asks `can agent:support-bot invoke tool:search_docs ?`. The last frame repeats it in the same place with the three-colour bar and "yes".

## Kept, cut, merged

Kept: the real logo (both colour SVGs from authzed.com), Inter and JetBrains Mono, the top bar (podcast and GitHub star count with read date), the nav including What's new, the tracked mono "Book a demo" button, the headline "AuthZ infrastructure for the AI era", the agent code sample (amplified into the page's motif), the services and IdPs content, the three SpiceDB guarantees, the six use cases, the AI section, the managed-cloud section, all six customer quotations word for word (some shortened with the cut at a sentence end), and the dark ground for the first half.

Retired with a replacement: the logo belt became the customer names set in type in the proof beat. The orange-pink-purple gradient on headline words became the three-segment hop signal, used only where a path is found.

Cut: the cookie banner, chat bubble and newsletter form (the newsletter is now a footer link). Two managed features ("Built to scale" repeated "Never the bottleneck"; "Security patches" merged into "Automated updates and patches").

Merged and moved: the AI section, code sample and OpenAI case study are now one story beat, with the case study at the peak. Use cases moved after SpiceDB because they follow from the schema. The managed cloud and the Turo "pager" quote moved after the peak. The Redpanda quote moved to the voices beat.

## Pictures

None generated. The only picture is the path, drawn in CSS lines and set type. The use-case paths and the services' questions are labelled "illustrative".

## Builder

Hallmark 2.0.0 custom route. Final sloplint `--render` printed: `2 FAIL, 3 WARN, 14 WAIVED, 1 ANSWERED, 1 DISMISSED, 1 NOTE`.
- FAIL 67 (tracked uppercase mono on the button) is overridden: that button style is AuthZed's own and on the Keep list.
- FAIL 58 (168 words on one screen at y=7750) is overridden: most of that screen is the real SDK code sample, shown as evidence.
- Waived: 1 (Inter, a Keep face), 38iii (muted lead line in the h1), 59 (tight question-to-asks hand-over; 12 sections, as the score sets), 77 (the silent beat is thin on purpose), 49b (footer names wrap on small phones).
- WARNs left: 995 words on the page, a 10-word h1, and a 17-word hero sentence (the hero sentence is AuthZed's own).
- Avoided rather than overridden: Hallmark bans purple-to-pink gradients outright (2a), so the brand colours appear as three solid segments, not a gradient.

## Fresh eyes

Round 1 (critique/round-1.md). The critic's word was **composed**. The thing to protect was frame 7: the resource / permission / subject colour bar over the full-width HAS_PERMISSION. It is unchanged.

Their three changes, and what I did:
1. **Carry the check through #runs and #trusts.** Done:
   - #runs is now the opening check walking down one path. AuthZed's operations hang on it as four annotations: the engine answers it; every check and policy change is logged; updates, migrations and patches are run by AuthZed; AuthZed carries the pager, with the Turo quote at that last node.
   - #trusts is four quote rows on the line, each with the company's real logo file as its subject, at equal size, plus a quiet "Also trusted by" row of real customer logo files.
   - **Declined:** the critic's latency, ZedToken and audit-log annotations, and "the same check run by named teams" (for example `can openai:chatgpt check 37B documents`). None of these is on the True list, and a check shown as run by a customer would be invented.
2. **Make the pause real, and merge frames 4 and 5.** Done:
   - The silent sentence now opens the cream frame at question size and leads straight into the check, the colour bar and HAS_PERMISSION. The 780px of black is gone.
   - Guarantees and use cases are one beat: the struck relationship and NO_PERMISSION, set larger, head it; the guarantees follow as one row of three true peers; the use-case table uses spacing only.
   - "Replacing legacy authorization" left the table and became a closing line, because it is not a path.
3. **Fix the answer and strip the scaffolding.** Done:
   - "yes" replaces the "?" at the same size and on the same baseline, in the signal's magenta, with no dash.
   - All sourcing notes are removed. One sentence written for visitors remains, in beat 2: "The checks, schemas and code on this page are examples, written in SpiceDB's own notation."
   - The SOC and CNCF badges (real files) sit in a quiet row in the footer.
   - The phone has a Menu control, a matching header button and a one-line top bar.
   - **Declined in part:** the star count keeps its month ("7,270 stars, Dec 2026"), because the skill requires a date on any number that changes.
   - **Declined:** moving customer marks back into the first screen, to protect the single emptiness the critic praised. That loss of first-screen proof is real.

Also fixed from the critic's faults list: the lighter panel behind SpiceDB is gone, the code's left rule is gone, and the IdP column is aligned to the top.

Not taken up: the old system diagram (the critic's question 8). The services list carries its content, and a drawn diagram would be a second kind of picture.

Strip comparison (draft/ against after3/): the change is visible without reading. There is no black band before the turn; frame 9 is a path, not a grid; frame 10 is rows of logos, not a quote column. The page has 9 sections instead of 11, and section height variation rose from 0.20 to 0.29. The fold is unchanged on desktop.

Customer and badge logos are the unaltered files from authzed.com. The white ones are shown monochrome in ink on the paper ground through a CSS filter. The files were not edited or redrawn.

Lint after revision: `4 FAIL, 3 WARN, 14 WAIVED, 1 ANSWERED, 1 NOTE`. The FAILs are 67 three times (the Keep-list button, and HAS_PERMISSION, which is the API's own enum value) and 58 once (the code-sample screen). All are recorded as overrides.

## Not checked, unsure

- Link targets beyond the home page are guessed from authzed.com's link patterns (for example /use-cases/sharing, /customers/openai) and were not each fetched.
- The 7,270 star count is from the capture date; the docs header showed "7.3k" on the same day.
- The code sample is shortened (the `ref` helper and token lines are removed, and `HAS_PERMISSION` is not destructured), and it is labelled as shortened.
- The first path segment's colour (#FFB471) has under 3:1 contrast against the paper. The path is labelled in text beside it, so no meaning rests on the colour alone.
- Contrast was estimated from the colour values and not measured with a tool. Keyboard focus was not walked by hand. Reduced motion is safe because the page has only hover transitions.
- Phone menu works without script (a details element) but was not opened in a capture. Phone captures exist only for the first screen. Only the lint's 375px full-page render covered the rest of the phone layout.
