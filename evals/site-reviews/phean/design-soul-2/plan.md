# Plan: Phean home page, round 2

Builder: Hallmark 2.0.0, custom route (`direction.md`), started from `theme.mjs scaffold --custom`. Stage 4 of Design Soul is Hallmark's "go wide, then choose"; no theme dealt.

## Storyboard (owner's section order kept)

| # | Question now | Answer | Evidence | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 1 Hero | What is this? | Agents push the work; at the top they stop and ask you | Site's own sample decision "from 3 agents"; site headline and lede; MCP command | Full-bleed clay scene; headline in the sky; the request card on the crest, answerable (1/2); the command pill on the hill | Loud | What happens when I answer, and who are these agents? |
| 2 Agents | Does it work with mine? | Made for the agents you already run | Site's list, docs links | One line of names as links, two groups, on dusk-to-paper seam | Quiet | Why the name? |
| 3 Why Phean | Why a hill? | The work is Sisyphean; it comes back every morning | Site's name story, 3 beats, Camus line | Dusk ground, generated "next morning" clay scene large, three beats keyed 1 2 3, the Camus line set large | Loud | What changes for my tasks? |
| 4 Flipped | How is that different from a tracker? | Agents write the tasks; people stop being data entry | Site's before/after: the typed form vs. four agent-written tasks | Paper; a two-column compare, the form greyed, the list live | Medium | Is it only for engineers? |
| 5 Personal assistants | And my assistants? | One inbox for every "should I?" | Site's 4 points and 3 sample decisions | Paper; the Decisions sample as a phone-width column beside four short points | Medium | What about a whole fleet? |
| 6 Fleet / Decisions | Ten agents, ten windows? | One page to ask on | Site's 4 agents, 4 requests, 4 properties | The Decisions page sample full-width, apricot badge, keys | Loud (product) | How does work move between them? |
| 7 Handoffs | Do they pass work along? | Each handoff carries a note and wakes the next agent | Site's six-step Dana/Acme sample and the routine log | Generated "handoff" clay scene + numbered 6-step sequence + the log as mono | Medium | Which teams? |
| 8 Use cases | Is this for my team? | Shape is the same: agents do the work, calls come to one place | Site's five team names; personal-assistants panel and sample morning | Tab names as links (others link to the site); the sample morning as a timed log | Medium | Can I see all the work? |
| 9 Timeline | Where does everything stand? | Every task on one line | Captured timetable render (sample) | One image, wide, captioned | Medium | What else is in it? |
| 10 Features | What else? | Built for agents first, readable by people | Site's six features with their samples | Two-column list, each feature with its tiny sample | Quiet | How do I start? |
| 11 Connect | How do I start? | Three steps, or one prompt | Site's steps, the prompt, the isolation line | Keys 1 2 3, the command | Quiet | |
| 12 Close | | Your agents are already doing the work. Give them one place to ask. | Site's close | The owner's own hero art (`hero-light-1600.webp`) full-bleed with the line and actions | Loud | |
| 13 Footer | | Every link group, blog posts, MIT line | Site's footer | Paper, columns | Quiet | |

## Copy
All headings and body text are the site's own (`../before/before-text.txt`). New lines written by the lead, listed in `summary2.json`:
- Hero card status after answering: "Sent to the agents. The next one is waiting." / for hold: "Held a week. The boulder rolls back down; they will ask again." (built from site phrases "Hold a week", "the boulder rolls back down the hill", "The next one is waiting").
- Label "Sample" on the hero request.
- Use-case tab note: "The other four open on phean.ai." (pointer, not a claim).

## States
Hero request: waiting (default) → shipped (ship scene) / held (hold scene) → "Ask again" restores. Keyboard 1/2 when focus is not in a field. No script: the card shows its options as plain buttons that do nothing visible; content complete. Missing hero image: sky gradient token behind it keeps the text legible. Reduced motion: crossfade is instant. 404, share card: out of scope for one page; favicon is the site's mark as captured.

## Images
| Slot | Source |
| --- | --- |
| Hero wide / tall | Generated: `crest-wide.webp`, `crest-tall.webp` |
| Hero ship / hold states | Generated: `scene-ship.webp`, `scene-hold.webp` |
| Name section | Generated: `scene-morning.webp` |
| Handoffs | Generated: `scene-handoff.webp` |
| Timeline | Captured site render (round 1 capture) `timeline-capture.webp` |
| Close | Owner's art `hero-light-1600.webp` |
| Mark | Owner's `phean-icon.svg` as captured |

## Motion
One authored moment: the hero answer (crossfade, 600ms, opacity only). Nothing else moves.
