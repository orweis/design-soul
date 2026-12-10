# AuthZed home page: Design Soul round 3 summary

Status: draft. Fresh eyes: **not run, packet ready** (`design-soul-3/critique/`).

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

Not run. The packet is in `design-soul-3/critique/`: five captures of the new page, five of the old page in `before/`, and a one-line `brief.txt`. A self-check (not evidence) is in the score. It suggests that frames 4 and 5 (guarantees, use cases) and frames 9 and 10 (managed, voices) are interchangeable pairs, and that frame 4 has two competing figures.

## Not checked, unsure

- Link targets beyond the home page are guessed from authzed.com's link patterns (for example /use-cases/sharing, /customers/openai) and were not each fetched.
- The 7,270 star count is from the capture date; the docs header showed "7.3k" on the same day.
- The code sample is shortened (the `ref` helper and token lines are removed, and `HAS_PERMISSION` is not destructured), and it is labelled as shortened.
- The first path segment's colour (#FFB471) has under 3:1 contrast against the paper. The path is labelled in text beside it, so no meaning rests on the colour alone.
- Contrast was estimated from the colour values and not measured with a tool. Keyboard focus was not walked by hand. Reduced motion is safe because the page has only hover transitions.
- Phone captures exist only for the first screen. Only the lint's 375px full-page render covered the rest of the phone layout.
