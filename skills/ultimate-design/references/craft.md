# Craft: the system, space, grouping and finish

Finish is not polish added at the end. It comes from writing the system down before building, holding to it, and then looking for faults with fresh eyes.

## The Look block

Copy this into the brief after the look is chosen. Fill every line. Encode each as a CSS custom property before any section is built.

```
## Look block
Spacing     base 4 or 8 px. Three tiers:
            inside a group  --s-in:
            between groups  --s-between:   (at least twice --s-in)
            between sections --s-section:  (at least twice --s-between)
Type        display face — role:
            text face — role:
            third face (labels, data) or none:
            body size:        display size:        ratio (6:1 or more, or "calm: the object is the figure"):
            sizes used, on one ratio (five or six for the page; three or four on any one screen):
Grid        12 columns, gutter:      max width:
            the two or three vertical lines the page hangs on:
Enclosure   the one method (distance | a ground change | one rule style). Cards: none, or the one place and why:
Colour      ground, ink, two tints, in OKLCH, neutrals tinted toward the brand hue:
            the one saturated colour, and the only places it may appear:
Radius      two or three values:        Shadow: none, or one light source, two layers:
Pictures    one style line (medium, palette, light, texture):
            one treatment for every image (ratio family, duotone or grain or plain):
```

A good block is short and strict. If it allows everything, it decides nothing.

## Space

- **One figure and one shaped emptiness per screen.** The emptiness is a single region beside the figure, not gaps scattered between blocks.
- **The holes rule.** No column leaves more than a fifth of its row empty. When a column runs out before its neighbour, fix it: let the taller block span, move a picture or marginal note into the hole, shorten the taller side, or change the split. An empty half-row reads as a section that failed to load, and it outranks every detail fault.
- **Every large gap sits beside the figure it frames.** A gap with nothing large beside it is a hole.
- **Hang the page on two or three vertical lines** from the grid. Count the left edges in each frame. More than three, and blocks are being placed by eye.
- **Density alternates.** An open screen is followed by a fuller one.

## Grouping

- **Distance first.** Things that belong together are closer to each other than to anything else: `--s-in` inside, `--s-between` outside. Then alignment, then a shared ground.
- **Boxes are the last resort.** Default to no cards and no ruled rows. Remove any border that only separates; distance does that job. If the count of bordered boxes on a screen is above two, ask what each border says.
- **A lead item in every row of three or more.** One item is larger, first, or set differently, unless the items are true peers (a price list, a table of contents). Rows of false equals are the commonest fault in pages made by agents.
- **Vary treatment down a list.** The first item may carry a picture, the rest only a line.
- **One enclosure method per page,** from the Look block.

## Length

Six to eight sections, about five or six screens on a desktop. When the objection table has more objections than that, merge them into one section with a lead item. Do not add frames. Each extra middle frame is another place for a hole.

Reference pages and lists follow `list-pages.md` instead.

## The beat table's two craft columns

The plan's beat table carries two columns from this file.

- **Emptiness:** where the screen's one open region is (right of the figure, above the headline, none because it is the dense screen).
- **View:** how the visitor sees the thing here (from far, close up, from the side, as a list, as one item). Two neighbours with the same view are merged or changed.

## The finish checklist

Used by the finish critic (`process.md`), and by the lead before sending the page out. Look at the captures at full size, section by section, and at the phone capture.

**Collisions and holes**
- Nothing overlaps by accident. Nothing is clipped by its container or the screen's edge unless the crop is designed.
- No row with an empty half. No orphaned last item alone on a row.
- No element touches a neighbour or an edge that others keep a margin from.

**Text**
- No truncated or overflowing text. No headline with one word alone on its last line: use `text-wrap: balance` on headings and `pretty` on paragraphs.
- Body 16 to 20 px; measure 45 to 90 characters; line height about 1.5 for body and 0.9 to 1.05 for display.
- Display tracking −0.02 to −0.04 em; capitals +0.05 to +0.12 em.
- No label under 13 px. No grey-on-grey below 4.5 to 1.
- Curly quotes and apostrophes; a non-breaking space before units; tabular figures in columns of numbers.
- Three or four sizes on any one screen. Count them.

**Alignment**
- Edges that should share a line do. Large display type is pulled left optically so its stem meets the line.
- Icons and text share a baseline or a centre, consistently.
- Nested radii are concentric. One light source.

**Colour**
- The saturated colour appears only where the Look block allows.
- Borders and shadows on coloured grounds are tinted, not grey.

**Pictures**
- The product or the real thing is shown at a size where it can be read.
- Every picture has the one treatment. No second drawing hand.
- No faulty generated art: wrong text, melted detail, extra fingers. Retouch it, regenerate it or drop it.
- Emoji that are not the brand's own voice are replaced by drawn marks in the page's stroke.

**Controls**
- Visible focus rings. Tap targets at least 44 px on the phone. Every control does something.

## Lint

If a builder skill provides a lint, run it twice: once after the build and once after the finish pass. With spacing and type in tokens, its spacing and size warnings are real signal: fix each one or write why it stands. Do not dismiss them as noise.
