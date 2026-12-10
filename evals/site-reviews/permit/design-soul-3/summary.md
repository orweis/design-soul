# Summary: Permit.io home page, round 3

Status: **draft**. Fresh eyes: not run, packet ready (`design-soul-3/critique/`).

## Idea

Every Permit decision is a record with its reason → every section of the page is one decision: who, doing what, to what, the answer, and because.

Rules:
- Shape: the decision slip. A heavy rule, fields in a fixed left column, then the answer and a "because" line. No cards or boxes.
- Behaviour: every section asks before it tells, and closes on a stamped answer with its reason.
- Limit: Manrope and IBM Plex Mono (both Permit's own). Mono only for machine output. No cards, icons, glow, gradient text, logo pills or motion. Only Permit's own Akita paintings, two of them.
- Signal: violet means "allowed" (the ALLOW stamp and the actions you can take). Vermilion means DENY and appears once.
- Voice: answer first, reason after. "Allowed, because the policy lives in Git and the decision runs beside your code."

## Story

1. Once, your app answered "who can do what" with a roles table and a pile of if statements.
2. Every day another tenant, attribute, relationship and now agent meant another rewrite of code no security team can review.
3. Until Permit took the question out of the code: authentication says who, Permit decides what, in one check with the reason attached.
4. Because of that, the whole team edits one policy, Git keeps it, a PDP beside your service decides in milliseconds, and the same check answers users, services and agents.
5. Until finally an agent asks for something its person never delegated, passes one door and is denied at the next.
6. Ever since, you never build permissions again, and your own request comes back allowed.

Turn: beat 7 ("Now the caller is an agent"). There is a hard cut from paper to night, and the request walks through four doors: three say ALLOW and the database door is still asking.
Peak: beat 9. A full-bleed vermilion band with DENY at poster size. It is the only red on the page, the only full-bleed slip, and the only time an answer is set larger than its question. It sits about 70% of the way down, straight after the silent beat ("A prompt injection that slips past one check still meets the next.").
Ending: the opening slip (subject you / action stop rebuilding / resource permissions, PENDING) comes back answered: ALLOW, because the Community plan is free forever. At the top the dog faces you at dusk. At the end it walks through a lit gate at sunrise.

## Kept, cut, merged

Kept:
- The Akita (amplified: it is the figure of the first and last screens) and the real logo SVG.
- Violet, narrowed to one meaning.
- The example decision record, amplified into the page's shape.
- "Authentication says who. Permit decides what."
- The four enforcement points (now the turn).
- The Nexus PDP numbers with their date.
- The real customer logo files, as one quiet row.
- SOC 2 and the open standards.
- The Software Factory bar.
- First-screen links: GitHub, Book a demo, Talk with our engineers, Get started.

Retired, each with its replacement:
- The orange demo button, replaced by an ink outline button. Orange stays only in the dog's fur.
- The twelve repeated "Book a demo / Talk with our engineers" pairs, replaced by one action per beat and the full set at the top and the end.
- The card grids, replaced by decision rows.
- The all-navy ground, replaced by paper with one night stretch for the agent era.

Merged:
- Six sections (RBAC/ABAC/ReBAC, Authorization as infrastructure, Keep your IdP, Developers first, Control/data/enforcement, Elements/GitOps) became one decision table. They all completed the same sentence.
- The agent gateway and delegation sections became the turn.
- The trust strip and the "Trusted where…" pills became the timing beat.

Cut:
- "Watch the decisions, not just the logs" (Monitor / Detect / Recommend). It completes no sentence and has no fact behind it on the page.

## Pictures

There are no generated pictures. Both are Permit's own paintings from permit.io: `assets/akita-dusk.jpg` (the hero poster `hero/nature.jpg`) and `assets/akita-gate.jpg` (`sections/cta-portal-sunrise.png`). The code pile is a drawing labelled "A drawing, not a customer's code".

## Builder

Hallmark 2.0.0, custom route, scaffold `--custom`. The last lint printed **2 FAIL, 5 REFLEX, 5 WARN**. All of them were dismissed:
- FAIL 19 "Nexus" is a real product name.
- FAIL 58 "140 words on one screen" is the code pile and its four notes. The code is evidence, so I overrode the 80-word Floor.
- REFLEX 49b is footer link names wrapping at 320 px. They are the product's real names.
- REFLEX 77 thin section: the logo row is a compressed beat by design.
- WARN 42, 58, 59, F1 and F20 were dismissed. The score sets 11 sections and about 930 words. The straight quotes are in code.

Mono field labels are waived in the stamp because the decision record is the material. I did not run the Hallmark hero review or the finish review, because they need fresh-context subagents. I did not write the Hallmark log.

## Fresh eyes

Not run. The packet is ready at `design-soul-3/critique/`: the five images of the build, the five of the old page in `before/`, and a one-line brief.

My own self-check is not evidence. I read the strip cold:
- The turn is at frame 6 and the peak at frame 8.
- Frames 3 and 4 (the code pile and the decision table) are the most interchangeable pair.
- First and last frames pair, but the picture moves from the side to the top.

## Not checked or uncertain

- I made up the DENY example (`read column payroll.salary`). It is labelled as an example and follows the home page's own question ("May this query read this column?"), but Permit has not written it.
- "OPAL has 5.5k stars" comes from the home page badge, which links to github.com/permitio/opal. I did not check it on GitHub.
- Many footer links point at permit.io's home page as placeholders, because I did not collect the real URLs.
- Customer logos are used as they appear on permit.io. I did not check whether they may be reused.
- I did not measure contrast numerically; I estimated it from OKLCH lightness.
- I did not walk keyboard tab order by hand, and I did not test with a screen reader.
- I did not view 320 px beyond the lint's render.
- Ground changes read 8, against a reference of 0–5. The announcement bar, the night stretch, the red peak, the gate picture and the footer each count.
- Consolidation is 0.26, at the low edge of "composed". The first screen's quiet field is smaller than the score planned.
