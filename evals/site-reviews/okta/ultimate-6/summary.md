# Summary: Okta home page, round 6 (ultimate-design)

Status: **final**. Draft and critique packet first; then one outside critique and one revision.

**Idea.** Okta's own line is "Bring agents out of the shadows", so the page is a directory whose rows come out of the shadow as you read. The ground also moves one way, from navy at the top to paper-white at the end.

**Signature object: the identity directory** (Identity, Kind, Owner, Can reach, Doing now).
- Opening (first screen): one person's row lit. Five agent rows sit in shadow, every field "Unknown".
- Middle: the same rows, with the columns relabelled as Okta's Blueprint questions and four of the six rows lit.
- Decisive (peak, about 60% down): ten rows, all lit, and one agent's row cut in Okta orange: "Revoked. Tokens revoked." The Restore/Revoke button works. The revoked state shows without a click.
- Answered (ending): the opening composition at the same headline size, "Every agent answers to someone". All rows are lit, travel-booker is restored with narrower access ("Concur, read only"), and a last row reads "your-organization · You · Pending" with **Start free trial** inside it. That row is now the last thing above the footer.

**One action.** Start free trial. The old first screen had 19 competing exits. Contact sales stays as a text link.

**Objections and proof.**
- Timing: Gartner's prediction as Okta quotes it (fewer than 15 agents in 2025, over 150,000 by 2028), drawn as 150,000 two-pixel cells.
- Fit: Okta's four questions, 8,000+ integrations, Cross App Access, "no code changes", and the three identity kinds.
- Trust: more than 128 attacks denied a second (derived), plus 255M+ blocked and 99.99% uptime.
- Control: the kill switch, shown working.
- Peers: McLaren 100%, PGA, Gartner Leader, Forrester 211%, four more customer marks, two thirds of the Fortune 100, 20,000+ customers.
- Price: $6 and $17 per user per month, the $1,500 minimum, Agent SSO included in core SSO, and a 30-day trial with no commitment.

**Kept, cut, merged.**
- Kept and carried: the logo (real SVG), the full utility bar and nav, the headline and its sentence, the three hero tabs, and the Blueprint Alliance lockup.
- The three identity types: first a pillar row; after the critique, folded into the directory as Kind cells that link to the three product pages, plus a Customer row (storefront-login).
- Carried as directory rows: the customer marks, Gartner and Forrester.
- Articles block: first compressed below the ending; after the critique, cut to one line of article links inside the ending. The topic tabs are dropped, and the newsroom stays reachable through "every article".
- Kept as Okta's own dark ground: the footer.
- Merged into the ending: Dive deeper (into the "Okta secures AI" tab link) and the closing trio of trial, webinars and expert.
- Retired: the Midjourney hero scene, replaced by the directory as the figure. Its four-point star is kept as the agent glyph.
- Dropped: the Midjourney disclosure line, because no Midjourney images remain.

**Pictures.** All are real files from okta.com: the logo, six customer marks, Gartner, Forrester, the Blueprint lockup, and three article thumbnails. The directory, the dot field and the glows are drawn in code. No generated pictures.

**Derived figure.** 1,000,000,000 ÷ (90 × 86,400 s = 7,776,000 s) = 128.6. The page says "128 … on average", and the source says "1 billion+", so the true rate is at least that.

**Critic.** Word: *composed*, overall 7, "much better than the old one". Review at `ultimate-6/critique/review.md`.
1. *Make the dot field visible and tie it to the directory.* Done:
   - The dots are at near-full opacity, so 150,000 reads as a texture in the strip.
   - The marked cluster is labelled in mono with the five agents from the first screen.
   - The dead navy band under the caption is cut.
   - On the phone the field is necessarily a haze, with its labels moved outside it.
2. *End on the your-organization row.* Done: the blog cards are removed and replaced by one line of article links inside the ending.
3. *Fold the pillar row into the directory and fix the copy faults.* Done:
   - A Customer row (storefront-login) is added, and the Kind cells link to the Agentic, Workforce and Customer pages.
   - Each column has a single-line header, and the column notes are one sentence under the table.
   - The empty blue band before "128" is closed.
   - "Revoked: tokens revoked, sessions ended" replaces the repeated wording.
   - "Organization" uses US spelling.
   - Also from the review: the first-screen shadow rows and the "Example directory" label were raised in contrast.
- Protected: the directory's life story, and orange as the only loud colour. Nothing else was made orange.
- Declined: the critic suggested a McLaren fan login as the customer row. That would imply McLaren's real setup, so I used a generic example row instead.
- Not addressed: the critic missed the McLaren photograph and the warm orange-pink of the old page. Neither was among the three changes.

**Overrides.**
- Okta's own faces (SeasonMix, Aeonik, Aeonik Mono) are not on a public font host. Newsreader, Hanken Grotesk and DM Mono stand in.
- Hallmark FAIL 19 is left as is: "seamless" is Okta's own sentence. ("Empower" went with the pillar row.)
- Hallmark FAIL 58 is left as is: the four-questions section holds about 165 words. It is the planned dense beat, and the words are Okta's.
- Hallmark Floor 11 is not applied: the blue, purple and orange glow is Okta's own gradient.
- The hero is still a few pixels past 900 at 1440. The rail links fall at the fold edge.

**Finish list (after the revision).**
- True: every figure on the page is on the True list. The directory is labelled "Example".
- Kept: every control from the old first screen is reachable, and the logo is the real file.
- Maker's notes: none on the page. The only "concept" is the footer line.
- Scripting off: the revoked state shows and the button is hidden.
- Controls: Revoke/Restore toggles, and the phone menu opens and reaches every main link.
- Assets: no failed requests.
- Phone at 390: one 64 px header row, no sideways scroll, and the directory and action are on the first screen.
- Hallmark lint, confirming run: 2 FAIL, both owned overrides.

**Not checked.**
- Live link targets were not all verified. Some URLs, such as /resources/, /company/ and the Forrester "Read more", are best guesses.
- No screen reader pass.
- The text-alternative for the dot field was not tested with assistive technology.
- Hallmark gave contrast warnings on the lit-row gradients. These look fine by eye but were not measured.
- Web fonts may not load offline, so the fallbacks would show.
