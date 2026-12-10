# Character ledger: LINGsCARS (round 2)

Lead, one agent, no subagents. Intake, field captures and the equity audit are reused from round 1 (`../design-soul/intake.md`, `field.md`); re-checked 10 Dec 2026: museum.lingscars.com still refused by the network (HTTP 403 from the proxy), so the earlier, louder site is still not seen. New material found this round: the nine FAQ answers, carried in the home page's own JSON-LD (`raw/home.html`), so the FAQ can now show answers verbatim.

## What round 1 did to the signature
Round 1 kept every asset on its equity list and still lost the character: it put a dark, ordered deal list first, shrank the one face-in-car slide to a thumbnail under the search, turned paisley into one band lower down, dropped the shouting lettering entirely (Figtree 900 instead), dropped "INSANE DEAL!", "WANNA LEASE FAST?", "OBSESSED", the emoji, and trimmed the owner's paragraphs. Every item was defensible. Together it was a normal broker. The reviewer: "Tidying this site is the failure."

## The signature (what makes the current page feel like somebody's)

| # | Signature | Kind | Where it is today | Verdict | How it shows in round 2 |
| --- | --- | --- | --- | --- | --- |
| 1 | **Paisley** behind everything | texture | full-bleed behind the hero slide and search; band behind every page head | **Amplify** | The first screen is a paisley wall, edge to edge, at both widths. A second, hotter colourway of the same paisley (generated, in the slides' blue / magenta / yellow) runs behind the twelve offers. Paisley returns under the footer. It is never a band you scroll past. |
| 2 | **Hand-lettered shouting**: heavy yellow caps with a black outline, "INSANE DEAL!", "IN STOCK NOW!", "WANNA LEASE FAST?", "OBSESSED", "BEST" | temperature + type | baked into the four slides; capitals inside the tile copy | **Amplify** | The slides' lettering becomes the page's display voice (Luckiest Guy as a free stand-in, yellow fill, black outline, hard shadow): every price, every section head, every car name. The owner's shouts are carried verbatim, set as shouts, and run as the one moving thing on the page (the shout ticker, pausable). |
| 3 | **Ling's face in the car** (the cut-out face in the driver's window) | cast | every hero slide, one at a time in a carousel | **Amplify** | All four slides shown at once, at poster size, stuck on the paisley wall at slightly different angles, the lead one the largest thing on the screen. No carousel: nothing hidden behind arrows. The face is never cropped, recoloured or redrawn. Limit: the twelve offer cars have no face (platform renders); I do not paste a real person's face onto new pictures. Listed as an ask to the owner. |
| 4 | **The caricature cast** (Ling on a rocket truck, on a motorbike, in a tank) | world | logo; three category tiles | **Carry, louder** | Logo as captured on a white sticker so its blue reads; the three tiles at full width as big coloured doors (yellow, blue, magenta), with the owner's full copy, not shrunk to cards. No new drawings of Ling (a real person's likeness is not generated). |
| 5 | **Everything at once** (habit of excess) | habit | slide + search + Feefo + tiles + why-us + 12 offers + FAQ + 51 makes + legal, one long page | **Carry**, staged | Every section the owner has stays, in nearly the owner's order (offers moved above the "why" text: the reason is in plan.md). Excess is staged as volume: loud wall, loud offers, a quieter cream reading break for the "why" and FAQ, loud close, plain legal. A piece that is loud all the way through has no loud part. |
| 6 | **Blue / magenta / yellow** at full strength | colour | slides' term blocks, tiles, prices, buttons | **Amplify** | Full-palette posture. The slides' own tall rounded blocks, in the slides' own order and colours (magenta contract, blue upfront, magenta miles), are used on every offer, so captured art and built blocks agree (round 1's open fault: its device used blue / magenta / yellow beside slides that say magenta / blue / magenta). Yellow with a black outline is kept for money only. |

No retirement this round. The carousel is retired as a *mechanism* (rotation, arrows), not as character: its content (four slides) gains force by being shown all at once.

## Spectacle (the one thing in the first screen the cohort does not have)
A fly-posted paisley wall: four of Ling's own deal posters, face in every car, slapped up at angles and at poster scale, under a shouting outlined headline, with the search pinned on as the fifth poster. No broker opens on a wall of the owner's face.

## Making pictures (genimage, both listed as generated, both need owner approval, both have an own-art fallback)
- `after2/assets/gen-paisley-hot.webp`: a second colourway of paisley in the slides' blue, magenta and yellow. Mirrored to a seamless 900 px tile. Fallback: the site's own `paisley.webp`.
- `after2/assets/gen-tyne-bridge.webp`: a cartoon of the Tyne Bridge with a car transporter crossing, in the flat, black-outlined manner of the caricature tiles, no people. Illustrates the owner's own line "Proudly North East. Delivering Across The UK." It shows a region, not the company's premises. Fallback: the caricature rocket-truck tile.
- Not generated: any picture of Ling, any car offered (the offers use the platform's real renders), any logo.

## Character check (stage 7)
Not run, packet ready (`readback/pair-*`). The question that matters: does the new first screen beat `before/before-desktop-fold.png` on "made by people who care" and "would remember tomorrow"?
