# Soul and position: Hacker News front page (round 2)

Inferred run, no owner. The soul statement written in round 1 (`../design-soul/soul.md`) was re-read against the before captures and HN's live `news.css` (fetched again 10 Dec 2026, `work/news.css`). It holds. It is repeated here in four lines with tiers, followed by what round 2 changes in the position.

## The statement (four lines that carry the direction)

| Line | Statement | Tier / confidence |
| --- | --- | --- |
| Who, when | Someone technical who already reads HN, opening the front page between other work, several times a day, to see what has moved. | 5 prior + 2 (no onboarding, only `login`) / inferred-high |
| The belief | Nothing on the list should look more important than its rank. "Please don't do things to make titles stand out, like using uppercase or exclamation points, or saying how great an article is." | 2 / observed (guidelines) |
| The one detail | The gray domain in parentheses after every title, and visited titles turning the same gray: provenance and the reader's memory in one colour. | 2 / observed |
| The refusal | No thumbnails, avatars, cards, badges, hero, sign-up prompt, or picture of any kind. Who misses it: first-time visitors expecting a feed; people who choose by image. | 2 / observed |

Also carried from round 1 unchanged: enemy (emphasis bought rather than earned, "HN is for sharing between humans", observed), tension (exact ranking, unmaintained look, inferred-high), voice (plain, never cute; terse, never curt; lowercase chrome, never shouting), equity list (proxy, not measured), life (years, many visits a day).

New observation this round (tier 2, observed): HN's own stylesheet already carries a gray ramp for faded comments (`.c5a #5a5a5a`, `.c73 #737373`, `.c82 #828282` … `.cdd`). The makers already use several grays to mean "less". A darker secondary gray is a step along their own scale, not a new colour.

## Character ledger

See `character.md`. S1 plainness: amplify by protecting. S2 density: carry exactly. S3 deadpan texture: carry. Nothing retired.

## Position, round 2

1. **Codes kept.** All of round 1's list: the ranked list of 30; title then gray domain; points · user · age · comments line; nav order; `login` right; `More`; footer row and search; visited gray; the orange bar and Y mark; `#f6f6ef`; Verdana at HN's sizes.
2. **Code broken.** None. Reason, now with evidence from pixels: round 1's three sketches and round 2's three (see `directions/`) each lose to the current first screen on recognisability or on density. A reader who never chose HN may find it forbidding; that reader is not the one the page serves.
3. **What changes from round 1.** The fixes stay; their cost goes. Round 1 paid for target size and semantics with about one row on a phone and with the hanging ranks. Round 2 rebuilds the page on HN's own geometry (a shared max-content rank column, 5 px spacers, HN's phone sizes) and puts every fix outside the layout: hit areas as pseudo-elements, focus as outline, the gray as the smallest step that passes AA (`#707070`, 4.56:1, not round 1's `#6b6b6b`).
4. **The claim.** None in words. Behavioural: story 1 looks like story 30.
5. **The device.** The orange bar, already owned, and, once, in an ordinary place: the vote triangle warming to that orange when a reader reaches for it.

## Verdicts on the moment (changed lines only)

| Current | Verdict | Shows in | Because |
| --- | --- | --- | --- |
| Generated imagery to extend a brand world | refuse | no image beyond `y18.svg` and the triangle | the signature is the absence of pictures; an HN-style picture is either a fake screenshot or decoration |
| Accessible target size (WCAG 2.2) | ride, invisibly | 24×24 px hit area drawn outside the flow; row pitch unchanged | the target must grow; the row must not |
| Non-text contrast for controls (WCAG 1.4.11) | ride, minimally | triangle from `#999` (2.62:1) to `#8e8e8e`-class gray at 3:1 | round 1 missed this; the triangle is a control |
| Honour dark preference | ride (kept from round 1) | `prefers-color-scheme: dark`, bar unchanged | expectation for a page opened at night |

## The three inferences this depends on

1. Most visits are returning readers scanning for change. Overturned by data showing many first-time visitors on `/news`.
2. The plainness is policy, not neglect. Overturned by the owner saying the look is simply unmaintained.
3. Density is what readers value. Overturned by evidence that readers would trade rows for larger type on phones. (Round 2 protects density on the evidence of the guidelines and the page's long life; this is the inference most worth testing with real readers.)

## Paper pre-check (self-review)

- Only-ness, substituted: "the only news front page where every story is set the same size and the reader's own history greys it out." arXiv: same size, no reader memory beyond browser defaults, not a news page. Lobsters (not seen, tier 5): likely shares much of this; inferred-low against it.
- Refusal and who misses it: above.
- Ordinary place for the deep check: the vote triangle's hover/focus state, and the footer row.
