# Summary: Internet Archive home page, round 3

Status: one round of fresh eyes run (verdict: composed) and revised. Draft captures kept in `design-soul-3/draft/`.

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

Cut or merged: the big columns logo in the white card (it repeated the bar's logo); the colours of the media icons (now ink, with the one red elsewhere); the collection tile grid (rebuilt as 12 collections on a time line, each with its own thumbnail); the help carousel (now a list beside Save Page Now); the large donation banner (split: one line at the top, a whole yellow screen at the end); Events, Projects, Contact, Jobs, Volunteer moved from the first-screen sub-bar to the footer, reached by "More".

## Builder and lint

Hallmark 2.0.0, custom route, scaffold `--custom`, tokens filled with the score's colours and faces. Final lint, after revision: `1 FAIL, 3 WARN, 8 WAIVED, 1 ANSWERED, 1 DISMISSED`.
- FAIL 58 (111 words on the first screen) is a Floor house rule and is not fixed. Override: the first screen carries the old page's habit and Keep list (both searches, media counts, three news titles), and the Keep list outranks the word budget (builders.md). Recorded in the CSS stamp as a copy note. Floor gates cannot be waived.
- WARN 58 x3 (page words, h1 of 10 words, hero paragraph of 17 words): the h1 and paragraph are the owner's sentences, kept.
- Waived 39b (72px Wayback field: it is the figure) and 49b (news links are the blog's own titles). Dismissed F4 (the second search button is outlined). Answered F15 (column gaps follow three vertical lines).

## Pictures

None made. Real files only: `ia-logo.svg` and `ia-wordmark.svg` (the page's own SVGs), `wayback-logo.svg` (the page's own inline SVG), nine media icon SVGs from the home page, and twelve collection thumbnails from archive.org/services/img/<id>.

## Fresh eyes

Round 1 (`critique/round-1.md`), one word: **composed**. Protect: the timestamp device (the fold rule leading to the giant red readout) and the yellow "You scrolled past it." ending. Both are untouched.

1. Rebuild frame 2 in the motif, with pictures. **Done, with real data only.** The collections now hang on a vertical time line, oldest first. Each has the 14-digit second it was created on archive.org (metadata `publicdate`), the archive's own thumbnail (archive.org/services/img), its name, and a linear bar for its item count. The repeated 4,751,728 numeral is gone. "1T web pages" now leads the first-screen counts at a larger size.
2. Show the four captures of archive.org as screenshots. **Declined.** web.archive.org resets every connection from this environment (proxy: tunnel closed mid-exchange), so no real capture could be fetched. A drawn or generated one would be a fake screenshot. The captures stay links to the real Wayback copies.
3. One grid, no hairlines. **Done, except one item.**
   - Done: the peak rule sits inside 96 to 1344 with a 1996 start tick; the ending's "next" is a dashed continuation of the rule inside the margin; row rules are gone from news, help and collections; the dead band under the fold is closed; the soft PNG is replaced by the site's own Wayback SVG.
   - Declined: making Go the same red as Save page. Red means "saved", and Go is a search, not a save.

Also fixed from the critic's faults: the credit line under the quote is lighter. Advanced Search is back. The site's own serif INTERNET ARCHIVE wordmark (SVG) is restored. Donate shows in the phone bar.

Strip comparison: the draft had 6 frames and frame 2 looked like a spreadsheet. The revision has 7, and frame 2 shows the red-ticked time line with pictures. First-screen consolidation went from 0.22 to 0.25, and its largest quiet rectangle from 0.15 to 0.17.

## Not checked, unsure

- `look.js` crashed on the live page (shadow DOM gives it no text blocks, then an empty array is indexed). The before readings come from a copy with one guard added, kept in the scratchpad, not in the skill. The before type readings are empty and its strip shows blank lazy-loaded frames.
- Search `sin` values (TXT, TV, RADIO) and the Wayback `/web/*/` query form are from memory of archive.org's URLs. I did not check them by submitting.
- News links point to blog.archive.org, not to the individual posts (their URLs were not captured).
- Collection rows now link to each collection's real page.
- The capture timestamps come from the availability API's "closest" answer. 19970126045828 is the closest to 1 January 1996, which I read as the oldest. I did not cross-check it against the CDX index, because web.archive.org was unreachable from here.
- Home-page counts (53M texts) and About-page counts (56 million books and texts) differ. Only the home-page counts are on the page.
- No screen reader pass. Keyboard focus and contrast were checked by the lint only.
- Collection start dates are archive.org `publicdate` values, which I read as the moment each collection was created there. They are not the dates the underlying material was first gathered, and the page words it that way.
- Thumbnails are the archive's own images in mixed hands (logos, photographs, a film still). This is the same mix as the old page.
