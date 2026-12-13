# Ornament: a decorative system that belongs to the subject

A page with an idea, good type and sound pictures can still feel bare: every section a clean rectangle, every boundary a change of background. What makes a page feel made by a hand is a small family of devices that return, in changed roles, from top to bottom.

The rule is Owen Jones's, from 1856: **"Construction should be decorated. Decoration should never be purposely constructed."** On a page, construction is the real structure: the section order, the numbering, the boundaries, the main action, the data. Decorate those. Never add structure in order to have somewhere to put a decoration.

So decoration is wanted here. What is banned is **untraced garnish**: blobs, orbs, sparkles, dot fields, glows, waves, stock icons, a gradient with no source. The test is always whether the device can be traced to the subject.

## Deriving the system

1. **Inventory.** From the specimens (`look.md`), list about fifteen candidates: the subject's tools, documents, materials, notation, marks, place, history.
2. **Sift.** For each, ask:
   - Do people in this field actually look at it?
   - Does it have a structural job: numbering, measuring, separating, stamping, filing, pointing?
   - Can it be reduced to line and geometry?
   - Would a rival have it too? If so, go to this subject's specific case.
3. **One generator.** Choose the single unit, stroke, corner or notation that every device is built from: the logo's angle, the ledger's double rule, the perforation, the catalogue number's format, the notation's bracket.
4. **Three to five devices,** each with a job. For example: the record format becomes the section numbering; the separator becomes the divider; the stamp becomes the mark on the main action and the colophon; the material becomes the one texture.
5. **Write the block.**

```
## Ornament block
Generator (and its specimen):
Devices (device — specimen — structural job — where it appears):
1.
2.
3.
Ornament ink(s), one or two:        Stroke weight, one:
The motif at three sizes — giant:      medium:      small:
Rich sections:        Quiet sections:
Hand-overs (boundary — method):
```

## The catalogue

Pick from these by job. Each names the generic version to avoid and a way to build it.

| Place | Device | Avoid | Method |
|---|---|---|---|
| **Section openers** | the section number in the subject's own format (a catalogue number, an offset, a clause, a route number); a running head in its notation; a drop cap for long text | bare 01 / 02 / 03 | CSS counters; `initial-letter` |
| **Dividers** | the subject's own rule: a ledger double rule, a perforation, a dimension line, a tape edge; a small mark cut from the logo; an edge in the object's profile | a grey hairline; a wave | `repeating-linear-gradient`; SVG markers; `clip-path` |
| **Edges and frames** | a ticket, stamp or film edge; crop or registration marks; a frame from the logo's geometry | a rounded card with a shadow | `mask` with radial gradients; corner SVGs |
| **Grounds** | the subject's grid or ruled paper; hatching; material grain at low opacity; the mark at giant scale, cropped | a dot field; a gradient mesh | SVG `pattern`; `feTurbulence` |
| **Margins** | marginalia holding real metadata: timestamps, coordinates, revisions, page numbers; leader lines to a real part of a figure | decorative code fragments | a grid column kept for notes |
| **Type** | the trade's notation set as the trade sets it; an underline or highlight that echoes the device | a gradient on a word | `text-decoration`; an SVG background |
| **Lists and tables** | ledger rules; leader dots; markers in the subject's symbols | a tick in a circle | `::marker`; `leader()` or a dotted flex fill |
| **Controls** | a stamp or tag shape on the one main action; a focus ring in the device's style | a pill with an arrow | `clip-path`; `outline` |
| **Footer** | a colophon; an edition or folio line | a plain link farm | ordinary text, set with care |
| **Motion** | a line that draws on scroll where it means a path or a measure; a hover that reveals data | things floating | `stroke-dashoffset` on a scroll timeline |

## Budget and rhythm

- **One or two devices per section.** A section with four is a costume.
- **The motif at three sizes across the page:** giant once (the first screen or the close), medium as divider or frame, small as bullet, marker or focus ring.
- **One stroke weight and one or two ornament inks.**
- **Rich and quiet sections alternate.** The wow screen and the ending are rich. The densest proof section is quiet.
- **Nothing behind reading text, data or form fields.** Texture stops where reading starts.
- **Hide decoration from screen readers** (`aria-hidden`, empty `alt`).

## Hand-overs between sections

A boundary that is only a change of background colour is undesigned. Design each one, and write the method in the beat table's Hand-over column.

- **A crossing element:** a picture, a figure or a line of type that sits across the boundary.
- **A shaped edge** in the object's profile.
- **A ground hand-over:** the lower band of one section takes the next one's ground early.
- **One line that runs the page,** with a node at each section, when the subject has a path, a route or a timeline.
- **A folio:** "continued", a page number, the next record's number.

Use two or three kinds across a page. The same hand-over at every boundary becomes a tic.

## The signature object and the ornament

They are relatives. The signature object appears three times, large, in three states (`wow.md`). The ornament's devices are its small echoes and share its generator: the object's outline becomes the divider; its unit becomes the bullet; its number format becomes the section numbering. Together they make the page read as one thing.

## Tests

On a capture of each section:

- **Removal.** Take the device out. Does the section lose information or identity? If neither, it was garnish.
- **Competitor swap.** Would it sit as well on the nearest rival's page?
- **Trace.** Which specimen is it from?
- **Structure.** Is it on a structural moment: a number, a boundary, the action, the data?
- **Generator.** Is it built from the one generator?
- **Squint.** Does the hierarchy still read with the ornament in place?

On the whole page: can a visitor shown one section with the logo hidden tell whose page it is?

## Counted by the critic

The look critic counts devices with no visible source and boundaries with no designed hand-over, and reports whether the decoration reads as one family.
