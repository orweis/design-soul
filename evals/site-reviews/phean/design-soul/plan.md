# Plan: Phean home page (unofficial concept)

Note on order: the storyboard and copy below were settled before the build and are written to disk here after the first build pass, then corrected to what shipped after the screen-budget cuts (sloplint 58). Every cut is listed in "Changed copy" in `../summary.json` and review.md.

## Storyboard
| # | Question the reader has now | Answer | Evidence shown | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 1 Call | What is this? | A question from an agent, waiting for you | The site's own sample request (Copywriter agent, subject lines, recommendation) built at full size, pressable by 1 2 3 | one large question on the apricot waiting field, three keyed options | loud | Who asked, and what is this product? |
| 2 Lead | Whose is this, and what do I do? | "AI agents do the tasks. You make the calls." Phean is the decision center for agents and assistants | the site's headline and sentence, the `claude mcp add` command | headline left, sentence right, actions and command in a row | loud-medium | Is there more than one question? |
| 3 Queue | What if I run ten agents? | Every agent asks on one page; keys and J/K move through it | four sample requests from four agents (site's sample) | a ruled ledger list, type tag, question, agent | medium | Who writes the tasks? |
| 4 Flipped | Do I still type tasks in? | No: the agents write, keep and close them | a typed form beside three captured tasks; the Timeline capture | paired columns, then one wide product capture | medium, then loud picture | What about my personal assistants? |
| 5 Morning | Does this work for assistants, not just code? | One inbox for every "should I?" | the site's illustrative sample morning, the 7:40/9:15 call with keys | a timed log, the waiting row tinted | quiet | What do agents get from it? |
| 6 Loop | What do agents and people each get? | Capture, claim, ask, complete, remember | five facts from the site, the webhook payload | ruled two-column definition list, one code block | quiet | Why the odd name? |
| 7 Name | Why "Phean"? | Short for Sisyphean | the site's paragraph, the site's boulder picture, the Camus line | dark band, picture beside text, statement set large | loud | How do I start? |
| 8 Connect + close | How do I start? | Three steps, the agents it works with, one prompt | keys 1 2 3, docs links per agent, connect.md | three ruled columns, then the site's closing line large | medium | (end) the footer |
| 9 Footer | Where else can I go? | Docs, MCP reference, self-hosting, llms.txt, blog, GitHub, privacy | the site's own links; MIT and trademark lines; concept note | mark over three link groups | quiet | |

Ending: returns to the idea with the site's own line "Your agents are already doing the work. Give them one place to ask." and the primary action, not a sign-up band.

## States and ordinary places
- Hero request: resting, option hover/focus/active/pressed/disabled, picked (outcome line in an `aria-live` region), next request arriving, **cleared** ("0 waiting on you" on a neutral chip, "Nothing waits on you. Your agents will ask here when they need a call.", "That was a sample; nothing was sent.", "Show the sample again"). Without script: the first request renders and nothing claims to be sent.
- The ordinary place named in advance: the cleared state of the first-screen request (the empty Decisions inbox). Second: the footer's last lines.
- Copy button: "Copied" or, on failure, "Select and copy".
- Favicon: the captured mark. Title and description: the site's own words. 404 and share card: out of scope for a single concept page (not built).

## Motion
One authored moment: a picked request moves up and out, the next moves in, the field clears to paper after the last. Transform and opacity, 420 ms; instant under reduced motion. Nothing else moves.

## Copy (as shipped, headings in order)
Which subject line goes out on Monday? / AI agents do the tasks. You make the calls. / Ten agents, one place to ask. / Task management, flipped. / One inbox for every “should I?” / Capture, claim, ask, complete, remember. / Phean is short for Sisyphean. / Connect your first agent in three steps. / Your agents are already doing the work. Give them one place to ask.

Welcome (site's): "Your agents are already doing the work. Give them one place to ask." Wait: "You picked “…”. In Phean the answer goes back to Copywriter agent. This is a sample; nothing was sent." Recovery/empty (proposed, hypothesis): "Nothing waits on you. Your agents will ask here when they need a call."

## Assets
| Asset | Source | Use |
| --- | --- | --- |
| `after/assets/phean-mark.svg` | downloaded from phean.ai `/icon.svg`, unchanged | nav, footer, favicon |
| Hero request | built in HTML from the site's sample text | first screen, labelled "A sample request" |
| `after/assets/timeline-capture.webp` | Playwright capture of the Timeline render on phean.ai home (sample data as the site shows it), cropped | section 4, captioned as captured sample data |
| `after/assets/boulder-dusk.webp` | the site's own `/marketing/hero-light-2400.webp`, resized | name section, captioned "The boulder, from phean.ai." |
| Generated images | none | |
| Library photographs | none (library unreachable, and not needed) | |
| Owner ask | a screenshot of the signed-in Decisions page with real (non-private) requests | would replace the built hero sample as evidence |

## Dropped from the current page (listed for the owner)
- The "Made for the agents you already run" mark row (names kept as text links to each agent's docs page; marks not reproduced).
- The Agent handoffs section (Grok Bot and Claude walk-through) and the Use-cases tabs (Marketing teams, Software factories, Finance and operations, Founders and chiefs of staff). Facts not contradicted; simply not carried, to keep one idea per screen. Both stay reachable from the footer (links to phean.ai/#handoffs and phean.ai/#use-cases), but the page itself no longer explains them: a loss.
- The three-step "Agents push / You make the call / The next one is waiting" band and the clay robot scene.
