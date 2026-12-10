# Builders

Design Soul chooses and checks. A builder writes the files. Detect what is installed at intake, read the chosen builder's own entry point at run time, and follow it as written. The notes here were read from Hallmark 2.0.0 and Impeccable 4.13.1 and have not all been exercised. When the installed skill disagrees with these notes, the installed skill wins.

## Choosing

| Surface | Builder |
| --- | --- |
| A new public page or site, or a rebuild of one | Hallmark |
| An interface people work in, a new product surface, a bounded change to an existing interface, a long document built in code | Impeccable |
| A change inside an existing product where the user named neither | The project's own system. Design Soul supplies the intent and the read-back. |
| A deck, PDF or document format | The host's document tool, with `finish.md` |
| Neither installed | The lead builds directly against `finish.md`. This is the least tested route. Say so in the delivery. |

Check the project root first. An existing `design.md` or `DESIGN.md` is a locked system to Hallmark and the visual authority to Impeccable. If one exists, the entry is "approved direction": no sketch round, and the intent card records the locked system as the fixed set.

## One invention per surface

Both builders have a step that widens before choosing, and both guard it. Do not run a second one on top.

- **Hallmark, custom route.** Its `direction.md` asks for three directions sketched far apart and one chosen. Stage 4 of Design Soul is that step, done in pixels. Enter the custom route with the user's agreement to a bespoke page, using Hallmark's own word, `custom`, because silence deals a theme. Carry the intent card as the chosen direction and do not sketch again. Hallmark's Floor, gates, stamp, sweep and both reviews stay in force. Never deal a theme as well.
- **Impeccable, new world.** Its `new-work` flow deals structures with `concept-seed` and asks the user to lock one. It skips the roll only for a direction the user has pinned whole. If the user has seen and agreed the intent card, it is pinned and you may say so. On a headless or inferred run it is not pinned: skip stage 4 of Design Soul, give Impeccable the soul statement as product truth, let its own roll do the widening, and use Design Soul for the reading before and the read-back after. `init` needs real answers about the product. Supply them from `soul.md` with their tiers and do not invent the rest.

## Budgets to respect from the start

Write sketches and copy inside the builder's hard limits, so nothing has to be cut later.

- Hallmark: a first-screen headline of seven words or fewer, one sentence of twelve or fewer, one or two actions, all visible at 1280 by 800. About 80 words on any screen and about 450 on the page. Six to nine sections. Every colour and face through a token. No eyebrow, no tracked capitals, no middle-dot strings, no invented proof. Read its Floor before sketching.
- Impeccable: read `craft-floor.md` immediately before any interface edit, as its entry point requires.

## When the subject and the builder disagree

The builder's limits are defaults for a marketing page. The subject outranks them. In round one the leads cut owners' copy, dropped whole sections and removed a brand gradient to satisfy a lint. Do not. In each case below, keep the subject's material, use the builder's own escape, and record the override in the report.

| Conflict | Resolution |
| --- | --- |
| Word budgets against an index, archive, listing or documentation page | The content is the page. Stamp `copy: verbatim` (Hallmark `gates.md`) and build the index move. Budgets apply to the copy you write, not to the subject's list. |
| Words-per-screen against real code, logs or data shown as a demonstration | Code and data are pictures, not prose. Dismiss the finding with that reason. Do not trim the example. |
| Word or section budget against a long existing home page | Keep every section the owner has, in the owner's order unless the plan argues a new one. Tighten nothing the owner wrote without listing it. Prefer a long page that passes the pacing rules to a short one that lost content. |
| Banned words against the owner's own copy | The owner's sentence stays. Banned lists apply to new copy. |
| Legal, regulatory and licence text | Verbatim and visible, always. A failing gate is reported, not fixed. |
| A brand colour, gradient, face or device the builder lists as spent | Kept equity wins. Waive with the equity audit as the reason. Stage it with more intent than the builder's spent version. |
| The dealt type or ground against a kept typeface or colour | The deal yields. Say so in the sketch note. |
| A product name the lint reads as a cliché | The name stays. Dismiss. |

A clean lint that was bought by cutting the subject is a worse result than a noted override.

## Redesigns

- **Source available, and the user agreed to Hallmark:** `redesign`, full depth unless the user asked to keep the layout or the look. Hallmark keeps every fact, link, field and handler, and forbids adding a claim, a section or a picture the page did not have. So on this route the position changes what is emphasised, ordered and shown. It adds nothing. The equity audit goes in as what must stay.
- **A live URL and no source:** Hallmark can only audit a bare URL. Build from scratch in new files with the old page as the content inventory, and run its brand-truth step for the real brand's colours and faces. Captured facts are carried as found and listed for the owner. Deliver it as an unofficial concept.
- **Restraint.** When the direction is to change little, use the lightest depth that settles the listed changes, or make them in the project's own system.

## Answering the builder's questions

When a builder asks its intake questions and no user is present, the lead answers from `soul.md` and marks the answers as inferred, exactly as the builder's own "go ahead" path would. Facts are never supplied this way.

## What comes back

Keep the builder's records as it wrote them: Hallmark's Picks block, stamp, sweep counts and finish-review word; Impeccable's captures, finish word and the command's own score. Act on a builder's verdict inside that builder's rules. A later edit that the builder did not make is no longer covered by its sweep, so route fixes from stage 7 back through the builder and re-run its check.

The lead's read-back is a separate judgment. It can disagree with `ship`.

## Pictures

Hallmark places credited library photographs in slots and refuses drawn illustrations of the subject and fake product frames. Impeccable has an asset producer with its own provenance rules. Follow the builder. Generated images from `scripts/genimage.py` are allowed as illustrative material under the policy in `composition.md` and `character.md`, and are listed in the delivery. When the subject's signature is an illustrated world, extending it is expected, and it outranks a builder's refusal of illustration.
