# arXiv home page: summary (round 3)

Status: draft. Fresh eyes: not run, packet ready (`design-soul-3/critique/`).

Kind: list page (a directory), done as close to a restraint job as the idea allowed.

## Idea

Researchers know their fields by arXiv's codes, so every row hangs from its code, the way the identifier and category are stamped in the margin of every arXiv paper.

Rules
- Shape: the code margin. One right-aligned column of codes, with every row hanging from one line to its right. No boxes, and no rules between rows.
- Behaviour: every archive has the same three doors (new, recent, search), and every category shows its code before its name (`.GA Astrophysics of Galaxies`).
- Limit: IBM Plex Sans and IBM Plex Mono (arXiv's own design-system faces); mono only for codes and times. Ink, white, link blue and one red. No pictures, cards, icons or gradients.
- Signal: the red of the logo's X means "new" and nothing else: the "new" door and the next announcement.
- Voice: arXiv's own words, verbatim. Example: "New submissions are announced Sunday through Thursday at 20:00 Eastern."
- The break: the announcement clock in the first screen's right column (the column the old page reserves for messages). It is the only thing outside the margin, the only large numerals and the only filled red.

## Row, groups, exception (list score)

- Row: code in the margin (mono, 17px) / archive name (17px, link) / new recent search, with the archive's categories in flowing columns underneath, each set as code then name.
- Groups: the eight groups keep the source's order. A group name sits on the hang line. Between groups there is 80px of space; between rows, 16 to 24px. The margin stays empty beside each group head.
- Exception (the peak): "Next announcement 20:00 ET". The browser works out the weekday and date, plus the time left, from the published schedule and the 2026–27 holiday list. A Sunday-to-Saturday strip strikes through Friday and Saturday. Without scripting the page shows the static schedule.
- Ends: the page opens on "more than 3.2 million scholarly articles … not peer-reviewed by arXiv" and closes with "1991" in the code margin beside the founding sentence.

## Kept / cut

Kept: every archive, category and door link, and all footer and About links. Also kept: the logo file (from static.arxiv.org, not redrawn), the dark header with Search, Submit, Donate and Log in, the tagline, the browse form with all three buttons, the funders sentence and the Operational Status link.

Amplified: the codes, which the old page showed only in bold for archives and only in link addresses for categories. Also amplified: the empty right column, which now holds the clock.

Cut or merged: the bullets, and the "includes:" prefix (the indented list does that job now). "(see detailed description)" became a muted "detailed description" link on the archive line. No section was removed.

Cost: the page is about 4.5 screens against 1.8 before. The categories now sit in columns with their codes instead of in run-on paragraphs. A regular visitor who valued the two-screen page loses that.

## Pictures

None. None were made or generated.

## Builder

Hallmark 2.0.0, custom route, with the stamp in the CSS. Final lint: 0 FAIL, 44 REFLEX, 2 WARN, 2 NOTE.

The first run gave 14 FAIL and 167 REFLEX. Fixes made: literals moved into tokens, select border contrast, "Log in" wrapping, the archive counts in the margin cut (eyebrow rule 54), off-scale spacing, pure white, :active and :disabled states, selection and scrollbar, meta description, and balance on the h2s.

Waived on the record:
- 49b: 40 category links wrap on a phone, because they are real names.
- 39b: the form buttons are 40px, app-UI controls kept from the source form.
- 59, 77 and 78: an index is not a landing strip, so the section-gap, thin-section and 52px-head rules don't apply.
- WARN 23: red display numerals are the planned break.
- WARN 77 and NOTE 58: a directory has 856 words, and they are the owner's.

## Self-check (not fresh eyes; my own cold read of strip and squint)

- Reach: the code margin is visible in strip frames 1 to 5. The final frame shows it only as "1991".
- Figure: in the squint, the tagline block and the clock weigh about the same. The clock wins on contrast, not mass. Later frames have no single dominant; they are a directory.
- Tempo: the strip is one texture (density range 0.14). Only frame 1 differs. That is right for an index, but there is no turn to find.
- Ending: the last frame is thin. "1991" answering "3.2 million" is there, but small; it is a quiet close rather than a visible pair.

## Not checked or unsure

- No fresh-eyes critique yet.
- The clock's holiday logic treats each listed holiday as "no announcement that evening". The help page lists the dates without saying that.
- On a phone, category and door links are under 44px tall (inline text links, as on the old page).
- Not tested in screen readers or Safari. Not tested whether Google Fonts loads offline (the fallbacks are system sans and mono).
- The "Search" header item links to the search page. The live site opens a search overlay instead; that overlay was not rebuilt.
- I built through a generator script in a shared scratchpad that another session overwrote. `after3/index.html` is now the only source; I edited it directly afterwards.
