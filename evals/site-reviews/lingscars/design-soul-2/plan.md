# Plan: LINGsCARS home page, round 2

Builder: Hallmark 2.0.0, custom route (`theme.mjs scaffold --custom`), stamp `copy: verbatim` for the owner's words. Built from scratch in `after2/` with the live page as inventory (no source available).

## Storyboard

| # | Question now | Answer | Evidence | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | Who is this, can I ring? | Logo, nav with sub-links, phone, WhatsApp | captured header | white sticker strip, phone in the shout face | medium | |
| 1 | What is this? | UK car leasing deals from Newcastle, shouted; four deals at once; search | 4 slides, paisley, search | **the wall**: headline as picture, lead poster huge, three more posters, search pinned as a poster | LOUD | three posters and a ticker lead down |
| 2 | Is it always like this? | Yes: the owner's shouts | slide captions, tile copy | black ticker, yellow caps, moving, pausable | loud, narrow | "special offers" |
| 3 | What else is on? | Twelve special offers, each a small Ling poster | 12 offers, platform renders | grid of tilted posters on hot paisley, price + three tall blocks each, in-stock sticker | LOUD | three doors |
| 4 | Where are more? | Electric, in stock, special offers | the three caricature tiles and their copy | three big coloured doors, image and words, alternating sides | loud | why |
| 5 | Why these people? | Four statements, North East | owner's paragraphs | cream reading break, statements in two columns with shout heads; Tyne Bridge picture full width under "Proudly North East" | quiet | questions |
| 6 | Questions? | Nine questions with answers | page's JSON-LD | disclosure list on cream | quiet | brands |
| 7 | My make? | 51 makes | brand list | big chunky name tags on blue | medium | ring |
| 8 | Ring them | 0191 460 9444, hours, email, WhatsApp | contact | the number at sign scale on paisley | LOUD close | |
| 9 | Who is regulated? | Legal links, quick links, legal paragraph, BVRLA, socials, motorcomplete | footer | cream, body face, full size | quiet | |

Order change: offers move from after "why choose" to straight after the wall (two places up), because the four slides and the three tiles both promise deals and the visitor's next question is "what else?". Every other section keeps the owner's order. The tagline "UK Car Leasing Deals from Newcastle" becomes the h1.

## Copy (new or changed only; everything else verbatim)
- h1: "UK car leasing deals from Newcastle" set in caps by CSS (owner's line; site title-cased it).
- Search tabs, labels and options: the site's own. Budget options were not captured on the live site: "Any budget / Up to £250 / Up to £300 / Up to £400 a month" (round 1's, listed).
- Offers h2: "LING's special offers" (the tile's words).
- Offer blocks: owner's labels: "60 month contract", "£4,087 initial payment", "5,000 miles per annum". "Special offer" label dropped from each card (the heading says it once).
- Result line: "All 12 special offers." / "N of 12 special offers match." Empty: "No special offers match that yet. Ring 0191 460 9444, or see every deal."
- Tile copy: the visible text carried verbatim up to the last whole sentence; the truncated fragment ("EVs have fewer moving parts, meaning less hassle and ...", "No endless waits—most arrive in 4 to 12 week...", "Our expert team sorts the boring stuf...") is dropped rather than completed. Listed.
- Ticker: the slides' own captions, verbatim.
- Pause control: "Pause the shouting" / "Play the shouting" (lead's words).

## States and ordinary places
Empty search (magenta block, phone); van or business search goes to the live site's van or business deals pages; result count; ticker paused; images blocked (alt text carries the deal); favicon (three tall blocks).

## Motion
The ticker only.

## Assets
See `character.md` "Making pictures" and `intent.md` Image row. Car renders and slides from round 1's download (`raw/dl/`), recompressed to WebP. Fonts self-hosted in `after2/assets/fonts/` (Luckiest Guy, Figtree; both OFL, Google Fonts).
