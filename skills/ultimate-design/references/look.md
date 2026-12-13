# Look: derive it from the subject, choose it by looking

The idea is found in the subject. The look must be found there too. A page whose idea is its own and whose type, palette and chrome are this year's defaults reads as a template with a clever centre. This stage gives the look the same treatment the idea gets: gather, derive, render options, choose with your eyes, write the system down.

Do it after the idea is chosen and before the plan. Write no page markup until the Look block is in the brief.

## What may change and what may not

| Identity: stays, and is amplified | Template habit: may change |
|---|---|
| the logo and marks, as the real files | the live site's default font stack |
| the brand's colours | its card chrome, pill buttons, shadows |
| its mascot, artwork, photographs, emoji that are its voice | its grid, section order and spacing |
| a typeface the brand chose and is known by (a wordmark face, a face named in its guidelines) | a system face or a framework's default face |
| its loudness or quietness | a dark or light ground chosen by a theme |

When unsure whether a face is identity, ask: would a regular visitor notice it gone? If not, it is a habit.

## A. Category audit: the do-not-use list

1. Capture the first screens of six to ten peers: direct rivals, and the sites a visitor would have open in the next tab. Use `look.js`. If a peer cannot be reached, work from what you know of it and say so in the summary.
2. For each, write one line: display face, ground, accent, first-screen layout, picture habit.
3. Whatever three or more share is the category's uniform. List it under **Do not use**.
4. Add this skill's own two house looks by name, because pages made by one method drift to them:
   - **the dark developer-tool kit:** near-black ground, heavy grotesk headline, monospace eyebrow labels, a code panel on the right, pill buttons, one acid accent;
   - **the data-journalism kit:** a big number or pull quote alone on a colour band, a serif headline with one italic word.
5. Add the first-screen and whole-page habits in `core.md`, "The sameness check".

A listed habit may be used only with a reason from a specimen, written beside it.

## B. Specimens

Collect fifteen to thirty pieces of the subject's own visual material. Save captures or crops to `ultimate-design/specimens/` and number them.

Where to look:

- **its documents:** reports, forms, letters, invoices, licences, the plain-text file, the changelog;
- **its lettering:** the wordmark, signage, labels, old packaging, old pages of the site;
- **its diagrams and notation:** the syntax, the schema, the chart it always draws;
- **its interface and tools:** the real screen, the terminal output, the instrument;
- **its objects, place and people:** the thing it makes, where it is made, photographs it has published;
- **its archive:** the first version of the page, the founding document.

For each specimen note what is striking: a letterform, a colour, a ruled line, a numbering format, a proportion, a texture.

## C. Design code

Turn the strong specimens into five to eight rules. Each rule cites its specimen by number.

| The specimen | Becomes |
|---|---|
| lettering already on its objects | the type direction |
| a colour recurring in three or more of its images | a palette colour |
| a document format | the layout grammar: its margins, its columns, its numbering |
| a process or tool | a shape, or the one motion |
| a notation | the way labels, numbers and captions are set |
| a material | the one texture, or the picture treatment |

A rule with no specimen is taste. Cut it.

## D. Three territories, rendered

Write three directions for the look, one sentence each, far apart. Take them from different kinds of specimen: one from the archive or documents, one from the material or process, one from the place or people. "The site as its own ledger." "The page as the workshop wall." None may be on the do-not-use list.

Render each as one board, a single HTML tile captured at 1200 × 800, in `ultimate-design/boards/`:

- the real headline, in the direction's display face, at the size it would have on the page;
- the signature object in its opening state, drawn at full ink (`wow.md`);
- the palette in use, not as swatches;
- one decorative device from a specimen (`ornament.md`);
- one picture, treated as every picture would be.

A board is a composed first screen, not a mood board. It takes about as long as one sketch frame. Do not polish it.

## E. Choose by looking

Open the three boards beside the peer captures. Apply four tests to each.

- **Logo swap.** Put the nearest rival's name on it. If it still works, it fails.
- **Provenance.** Point to the specimen behind each element: face, colour, shape, device, picture.
- **Thumbnail.** At 200 pixels wide, set among the peers' thumbnails, is it still unlike them?
- **Squint.** Does one figure win, and is it the signature object or the headline, not both?

The choice is better made by someone who has not seen the brief. If you can start another agent, give it the three boards, the peer captures and these four tests, and nothing else; it returns a ranking with one sentence per test. If you cannot, set the status to `boards ready` and hand the boards back to whoever called you. If you are told to choose yourself, do it from the captures, and write which test decided.

You may combine: the winner's composition with another board's device. Render the combination and look again before accepting it.

## F. The Look block

Write the chosen board down as a system in the brief. The template is in `craft.md`. It fixes:

- **spacing:** three tiers, as tokens;
- **type:** the faces and their roles, the display-to-body ratio, the sizes;
- **grid:** twelve columns and the two or three lines the page hangs on;
- **enclosure:** the one method;
- **colour:** in OKLCH, with where the one saturated colour may appear;
- **pictures:** one style line and one treatment.

Everything built afterwards uses these tokens. A value that is not a token needs a reason.

## Choosing a display face

The face comes from the type direction in the design code, not from a list of favourites.

1. Name what the specimen's lettering does: condensed and stamped; wide and engineered; a bookish old-style with a soft italic; typewritten; hand-painted.
2. Find a free face that does that. Places to look: Google Fonts (Fraunces, Big Shoulders, Syne, Bricolage Grotesque, Young Serif and many more); Velvetyne (Karrik, Basteleur, Le Murmure); Collletttivo; Fontshare (check each face's licence). Use variable axes as voice where the face has them.
3. Check what the peers use, and avoid it.
4. Load it properly: `woff2`, `font-display: swap`, a fallback with matched metrics.

A system face is a legitimate choice only when a specimen points to it: a subject whose own documents are typewritten or plain text may be set in monospace or a plain serif, on purpose, at scale. "It is what the live site uses" is not a specimen.

## What goes in the brief

```
## Look
Do not use (from the category audit and the house looks):
Specimens (number — what is striking):
Design code (rule — specimen):
Three territories (one sentence each):
Chosen, and which test decided:
```

Then the Look block and the Ornament block.
