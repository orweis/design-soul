# Summary: Internet Archive home page, round 3

Status: draft. **Fresh eyes: not run, packet ready** (`design-soul-3/critique/`). Revision after the critic is still to come.

## The idea

Every page the Archive saves carries the second it was saved, so every part of this page is stamped and hangs on one time axis from 1996 to today.

- Shape: a hairline time axis with ticks; each section begins or ends on it.
- Behaviour: things are stamped: each section opens with when it was saved or counted, in the Wayback form (YYYYMMDD, or all 14 digits where a real capture exists).
- Limit: Archivo (condensed for display) plus IBM Plex Mono only for stamps and addresses; no cards, shadows, gradients or generated pictures; only the archive's own logo and media icons.
- Signal: Wayback logo red means "saved" (stamps, ticks, the Save button). The carried donation yellow means only "the ask".
- Voice: plain, library-like, dated: "Counted on 10 December 2026. The numbers go up every day."

## The story and the score

1. Once you came looking for something: a page that used to be there, a book, a film, a record, a program. (first screen: the two searches, media counts, news)
2. Every day pages change or vanish, and nobody was saving the web. (silent beat)
3. Until in 1996 the Archive began; the oldest copy of its own front page is from 26 January 1997. (peak)
4. Because of that, a trillion web pages and millions of items are free today, collection by collection. (ledger)
5. Until finally you can save a page yourself and it gets its own stamp. (Save Page Now)
6. Ever since, it runs on donations of about $14: "You scrolled past it." (yellow ending)

Order on the page: first screen, ledger, turn (silent, dark: their About-page sentence), peak (dark: `1997 01 26 04 58 28` read out at display size, then four real captures of archive.org on a full-bleed axis), Save Page Now, yellow ending, footer.

Turn: beat 3, the hard cut to dark where the page stops counting and goes back to 1996. Peak: beat 4, the stamp at display size and the only full-bleed axis.

## Kept, cut, merged

Kept: Wayback URL box and its real logo file; the IA logo SVG and black bar with media links; archive search with a filter; nine media icons (the site's own SVGs) with the same counts; Archive News (same three titles); "New to the Archive?" help links; collections with item counts; "Please Don't Scroll Past This" as a top strip; About, Blog, Help, Donate in the bar; the Terms of Service line.

Cut or merged: the big columns logo in the white card (it repeated the bar's logo); the colours of the media icons (now ink, with the one red elsewhere); the collection thumbnails and tile grid (rebuilt as a ruled ledger of 12 real counts); the help carousel (now a list beside Save Page Now); the large donation banner (split: one line at the top, a whole yellow screen at the end); Events, Projects, Contact, Jobs, Volunteer moved from the first-screen sub-bar to the footer, reached by "More".

## Builder and lint

Hallmark 2.0.0, custom route, scaffold `--custom`, tokens filled with the score's colours and faces. Final lint: `1 FAIL, 3 WARN, 8 WAIVED, 1 ANSWERED, 1 DISMISSED`.
- FAIL 58 (110 words on the first screen) is a Floor house rule and is not fixed. Override: the first screen carries the old page's habit and Keep list (both searches, media counts, three news titles), and the Keep list outranks the word budget (builders.md). Recorded in the CSS stamp as a copy note. Floor gates cannot be waived.
- WARN 58 x3 (page words, h1 of 10 words, hero paragraph of 17 words): the h1 and paragraph are the owner's sentences, kept.
- Waived 39b (72px Wayback field: it is the figure) and 49b (news links are the blog's own titles). Dismissed F4 (the second search button is outlined). Answered F15 (column gaps follow three vertical lines).

## Pictures

None made. Real files only: `ia-logo.svg` (from the page's own data URI), `wayback-logo-small.png` (archive.org/images/WaybackLogoSmall.png), nine media icon SVGs from the home page.

## Fresh eyes

Not run, packet ready. Packet: `critique/fold.png, full.png, mobile.png, squint.png, strip.png`, `critique/before/` (the same five for the live page), `critique/about.txt` (one line).

## Not checked, unsure

- `look.js` crashed on the live page (shadow DOM gives it no text blocks, then an empty array is indexed). The before readings come from a copy with one guard added, kept in the scratchpad, not in the skill. The before type readings are empty and its strip shows blank lazy-loaded frames.
- Search `sin` values (TXT, TV, RADIO) and the Wayback `/web/*/` query form are from memory of archive.org's URLs. I did not check them by submitting.
- News links point to blog.archive.org, not to the individual posts (their URLs were not captured).
- Collection rows all link to the collections index, not to each collection (identifiers not captured).
- The capture timestamps come from the availability API's "closest" answer. 19970126045828 is the closest to 1 January 1996, which I read as the oldest. I did not cross-check it against the CDX index, because web.archive.org was unreachable from here.
- Home-page counts (53M texts) and About-page counts (56 million books and texts) differ. Only the home-page counts are on the page.
- No screen reader pass. Keyboard focus and contrast were checked by the lint only.
- The wordmark is set in type (Archivo 600), not the site's spaced-caps lockup, because Hallmark's Floor gate 67 rejects tracked caps. This weakens a Keep item.
