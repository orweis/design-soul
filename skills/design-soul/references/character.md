# Character

Added after the first trial round. Fourteen redesigns came back true, tidy and lint-clean, and most had less character than the page they replaced. A mascot in a painted castle became a white page with a card. A dot-grid artwork became a green rectangle. The loudest car-leasing site in Britain became a dark product list. Each choice was defensible alone. Together they are the failure this skill exists to prevent: the method subtracted until nothing could be wrong.

Removing things is not a direction. This file is the counterweight. Read it at stages 3, 4 and 7.

## The character ledger

At stage 3, after the equity audit, write down the subject's **signature**: the one to three things that make the current piece feel like somebody's. It is often not on the equity list because it is not a discrete asset. Look for:

- a world (an illustrated place, a recurring cast, a photographic habit);
- a temperature (loud, deadpan, ceremonial, homemade, severe);
- a habit of excess or of refusal (everything at once; nothing but links);
- a texture (pattern, grain, hand lettering, a gradient the makers clearly chose).

For each, write one of three verdicts, and never a fourth:

| Verdict | Meaning |
| --- | --- |
| **Amplify** | It is the subject. The new piece has more of it, staged better. |
| **Carry** | It stays at about the same strength in the same role. |
| **Retire, replaced by …** | It goes, and a named thing of equal or greater character takes its place. A retirement with no replacement is not allowed. |

"Cleaner" is not a replacement. Neither is a product screenshot or a code panel on its own: those add truth, and truth is a different column.

**Amplify what, exactly.** Say whether the place or the cast is amplified, and at what size. Two round-2 heroes staged a larger world and shrank the mascot inside it. If the mascot or the figure is what people remember, it does not get smaller than it was.

**Look for a latent world first.** A subject often has pictures of its own that never reached the home page: syntax diagrams in the docs, a pattern on the login screen, a hero video whose frames tell a story, an old poster. Open the video and read the docs before deciding there is no world. That material outranks anything generated.

A subject whose character is its plainness or its disorder keeps it. Tidying Ling's Cars is the same error as decorating Berkshire Hathaway.

## The hero must be worth looking at

The first screen answers "what is this?" (the five-second read) and also "why would I keep looking?". Round one passed the first and skipped the second. Before a sketch is accepted, it must have a **spectacle**: one thing at a scale or of a kind that the cohort does not have. Examples: a scene that fills the frame; type large enough to be the picture; the subject's own object at ten times the expected size; a live thing that moves or answers; a colour field with a job.

Rules for the round:

- **The split is spent.** Headline on the left and a panel on the right, on a white or near-white ground, is the layout a model reaches for first. Four of nine marketing heroes in round one were this. At most one of the three sketches may use it, and it wins only if the judge can say what the other two lacked.
- **Truth and spectacle are staged together.** A real decision, a real file, a real query is good material. Set small in a card it is a feature screenshot. If the demonstration is the idea, it gets the frame.
- **The category's obvious demonstration is a convention.** If every peer could open on the same kind of proof (an allow/deny answer for an authorization product), that proof is the generated baseline for the category. Use it lower down, or stage it in a way only this subject can.
- **Restraint may be one of the three.** For a subject whose signature is refusal or plainness, one sketch is the page as it stands with its short list of fixes, and its spectacle is the refusal itself. It wins when the others only perform the plainness or decorate it. Gate a restraint build with a pixel comparison against a faithful replica of the old page, so a fix cannot quietly cost density or texture.
- **The subject's own words or data at scale count.** A tagline at poster size, a day's real numbers, a file set as architecture, or a real working thing is a spectacle. A picture is not required.
- **The full-bleed scene is the next default.** Seven of round two's fourteen heroes were a generated landscape with the headline in its sky. It beat the white split and it is already a habit. Ask what in the scene only this subject could have, and put the product in the scene, not after it.
- **Use the subject's world at full strength.** If there is a mascot, an illustration world or a pattern, at least one sketch makes it the hero, and that sketch is built with as much care as the others.

## Making pictures

When the signature is a world and the existing art does not fit the new frame, extend it. Use `scripts/genimage.py` to make new scenes in the subject's established style, for the hero and for one or two places lower down. This is allowed on an inferred run under three conditions: it shows no invented product, person, customer or fact; it is listed in the delivery as generated and as needing the owner's approval; and a version exists with the subject's own art in the slot. Never generate a face presented as a real person, a fake screenshot, or a logo. Where the signature is a real person's face, leave a labelled slot and ask the owner.

- **A world drawn by a program is extended by a program.** A dot grid, a facet field or a graph is redrawn in code from the subject's real data. Keep the image model for atmosphere.
- **Compose for the frame.** Prompt for empty sky or ground where the type and controls will sit, and keep the picture's box at the picture's ratio so anything placed over it lands where intended.
- **Inspect every result.** Image models add marks, emblems, lettering and extra figures. Regenerate anything with a redrawn logo, pseudo-writing in a prominent place, or a count that contradicts the copy beside it.
- **Declining is a verdict.** If the subject refuses pictures, or its own material already gives the frame, generate nothing and say so.

Round one generated nothing, in fourteen runs, with a working image model available. Atmosphere was removed and not replaced. Do not repeat that.

## The character check

Stage 7 adds a fifth check to the four in `soul.md`. It is run by a fresh reader, never the lead.

The reader gets the old first screen and the new one, side by side, unlabelled, in random order, and answers:

1. Which of these was made by people who care about this thing? Why?
2. Which would you remember tomorrow? What would you remember?
3. Which looks more like other sites you have seen?

The new piece must win 1 and 2 or tie them, and lose 3. If the old page wins on memory, the redesign has failed at its purpose whatever else passes. Go back to the character ledger: something marked Amplify or Carry was weakened, or something was retired without a replacement.

**Restraint branch.** When the ledger says the signature is amplified by protecting it and the new first screen is meant to be near-identical, a tie on all three questions is a pass. A reader who can tell them apart and prefers the old one is a fail.

**A mascot that is also the logo** cannot be masked without removing the idea. Skip the "whose is this?" question for it and rely on this check.

For new work with no predecessor, the comparison is against the generated baseline from stage 2.

## The human pass

After the build is clean, spend one pass adding, not fixing. A person finishing this piece would leave marks. Pick three to five and make them, each tied to the subject:

- one optical adjustment a grid would not make (a hung quote, a figure that breaks the column, a headline rag set by hand);
- one moment of motion with a reason, and stillness elsewhere;
- one small pleasure in an ordinary place (the 404, the empty state, the footer, a hover, the favicon);
- one line of copy only this subject could have written, taken from its own material;
- one deliberate imperfection or asymmetry the system would have ironed out.

List them in the report. If none can be named, the piece is finished but not authored.
