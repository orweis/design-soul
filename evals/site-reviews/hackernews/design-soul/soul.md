# Soul and position: Hacker News front page

Inferred run. Every line carries tier and confidence (`inference.md`). Hypotheses steer emphasis only; none enters the copy.

## The statement
| Line | Statement | Tier / confidence |
| --- | --- | --- |
| **Who, when** | Someone technical who already reads HN, opening the front page between other work (a tab, a phone in a queue), several times a day, to see what has moved since last time; before this they were in an editor, a terminal or another feed. | 5 prior + 2 (nav has no onboarding, `login` only) / inferred-high for "returning", inferred-low for the scene |
| **The job** | Scan thirty things fast, pick the one or two worth opening, and decide whether the discussion is worth more than the article. | 2 (each row puts points and comment count beside the title) / inferred-high |
| **The belief** | Nothing on the list should be made to look more important than its rank. Quoted: "Please don't do things to make titles stand out, like using uppercase or exclamation points, or saying how great an article is." and "anything that gratifies one's intellectual curiosity". | 2 / observed (guidelines) |
| **The enemy** | Emphasis bought rather than earned: linkbait titles, promotion, generated text. Quoted: "don't editorialize", "Don't solicit upvotes", "HN is for sharing between humans." | 2 / observed |
| **The tension** | Rigorous and indifferent: the ranking is exact (points against time) while the page looks unmaintained. | 2 (FAQ, news.css) / inferred-high |
| **The one detail** | The gray domain in parentheses after every title, and the visited link turning the same gray: provenance and memory in one colour. | 2 / observed |
| **Only-ness** | "The only news front page where every story is set the same size and the reader's own history greys it out." Substitution: arXiv listing (same size, but no reader memory beyond browser default blue/purple, no votes); Berkshire (not a news front page); sqlite (no). Unreachable rivals (lobste.rs, Reddit, Slashdot, Techmeme) not seen; lobste.rs is known to share much of this (not seen, tier 5), so this line is inferred-low against them. | 2 + 5 / inferred-low on uniqueness |
| **The refusal** | No thumbnails, avatars, cards, badges, hero, sign-up prompt or dark ornament. Who misses it: first-time visitors who expect a modern feed; people who want images to choose by. | 2 / observed |
| **The feeling, in order** | 5 s: "the list has changed" (or not). 30 s: one title opened, one thread opened. Carry away: the thread, not the page. | 5 / inferred-low |
| **Voice** | Plain, never cute. Terse, never curt. Lowercase in chrome ("new", "past", "login"), never shouting. Welcome line as found: none; the page opens on story 1. Error line, from the site's own register: "Unknown or expired link." (HN's real message for stale `More` links; seen in common use, not captured this run: tier 5, not used in copy). | 2 / observed for the first three |
| **Equity** | Orange `#ff6600` bar; Y mark with white border; `#f6f6ef` ground; Verdana; gray subtext row; triangle; pipe-separated links; gray visited; domain in parens; rank numbers. All proxy, not measured. | 2 / observed |
| **Absent proof** | Readership numbers, any statement of purpose on the front page, testimonials, any image. None will be added. | — |
| **Life of the piece** | Years. The current design has lasted since about 2007 (tier 5, not seen). Seen by one person many times a day. | 5 / inferred-high |

### The three inferences the direction depends on
1. **Most visits are returning readers scanning for change.** Overturned by: data showing a large share of first-time visitors arriving at `/news` without context (not available here).
2. **The plainness is policy, not neglect.** Overturned by: the owner saying the look is simply unmaintained and they want it modernised. The guidelines' title rules support "policy".
3. **Density (30 rows per screen on desktop) is what readers value.** Overturned by: evidence that most reading is on phones where only ~7 rows fit anyway, and that the gray subtext is unreadable to many. Partly confirmed: the phone rendering is the weakest part.

## Position
1. **Codes kept.** The ranked 30-item list; title then gray domain; second line of points, user, age, comments; top nav order; `login` at right; `More`; the footer link row and search; visited gray; the orange bar. Everything that tells a reader "this is HN" and where things are.
2. **The code broken.** None. The subject's plainness is its character and its rules forbid emphasis; a returning reader reads familiarity as working. The only departures are below the threshold of the look: contrast, tap size, semantics, a dark-preference rendering. Reason this might be wrong: a reader who never chose HN may find it forbidding, and a concept trial invites a bolder answer. Reopen if a sketch beats the current page for this audience in pixels (stage 4).
3. **The claim.** None set in words; the page makes no claim. The claim is behavioural: every row the same size.
4. **The demonstration.** The list itself, at full density, on the first screen.
5. **The device.** The orange bar and the gray-on-paper second line, already owned. Survives at favicon size (the Y mark) and in monochrome (the list rhythm).

## Zeitgeist verdicts (life: years; audience: returning technical readers)
| Current | Stage | Evidence | Verdict | Shows in |
| --- | --- | --- | --- | --- |
| Card feed with thumbnails | saturated (generated baseline) | baseline in field.md | refuse | the list stays a list: no card, no image, in every row |
| Plain index pages (arXiv, sqlite, Berkshire) | long-lived convention | cohort 3/3 | keep | first frame is story 1, not a header block |
| Honour dark preference | expectation (snapshot "ride") | zeitgeist.md snapshot; not on HN today (observed) | ride | `prefers-color-scheme: dark` rendering of the same page, orange bar kept |
| Honour reduced motion | expectation | snapshot | ride, trivially | page has no motion; nothing added |
| Accessible contrast and tap targets | expectation | WCAG 2.2 AA; subtext 3.54:1 observed | ride | subtext and visited gray darkened to `#6b6b6b`; vote hit area 44px on phones |
| Mono as voice / ASCII-dither | saturated / peaking | both lists | refuse | no mono anywhere except the search input HN already sets in monospace |
| Web fonts / revival grotesques | rising | snapshot | ignore | Verdana stays; no font request |
| Real product in the hero | rising | snapshot | keep (already true) | story 1 is the first thing under the bar |

Self-review pre-check: only-ness substituted (holds against reachable cohort, unverified against rivals); refusal named and who misses it; ordinary place for the deep check: **the footer row and the empty/expired state of `More`**.
