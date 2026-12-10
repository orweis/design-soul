# Cerbos home page, round 1 (fresh eyes)

## Answers

**1. The idea.** The page is an authorization log that runs from top to bottom. It opens with no policy loaded, so every request is struck through and denied. Policy gets loaded section by section, an agent is revoked, and the page ends with every request answered. The motif is the principal / action / resource / effect ledger in monospace. This is an idea, not just a style.

**2. Reach.** The idea is visibly at work in frames 1 (deny ledger), 2 ("none yet" rule table), 4 and 5 ("Policy loaded", `principal: security_team`, allow chips), 6 and 7 (the live quickstart with none / owner / public rule toggles), 9 (the struck "allow" row becomes "deny, revoked"), 10 ("Logged." who/what/when/which policy) and 12 (the same ledger with policy loaded). Frames that could be lifted onto any other site unchanged: most of 3 (a standard PEP/PDP/PAP architecture spread; only the "request → / ← effect" labels tie it in), the comparison table in 5 and 6 (a generic us-vs-them table, with strike-through added on top), and 11 (four quotes, an "Audit-ready for" list, a "Recognized" paragraph).

**3. Figure.** In the squint, the figure of the first screen is the three-line headline. The ledger above it blurs to grey lines and does not register, so the idea is missing from the squint. Later frames: 2 has none (headline, rule table and 2x2 text grid at equal weight); 3 has one (the yellow PDP tile); 4 and 5 have none (rows of equal weight); 6 has the headline on the dark band; 7 has one (the code block); 8 has one (the interstitial line); 9 has one (the mascot, more strongly than the revoke table, which is the actual point); 10 has none; 11 has two quotes of equal weight; 12 has one (the closing headline).

**4. Emptiness.** On the first screen the empty space is one large L: the right 35 to 40 percent of the viewport beside the hero, plus a band of about 130px under the buttons that runs into a further 300px gap before frame 2. It is one shape, but it reads as a missing right column, not as space someone chose. It does nothing for the headline, which is pinned left and ends near x=790. Frame 8 ("Then an agent goes beyond its scope.") is allowed to be quiet, and that is the best use of space on the page.

**5. Grouping.** Rules do almost all the grouping. Frames 1, 2, 4, 5, 6, 10, 11 and 12 are all hairline-ruled tables, so a rule no longer means "ledger" when everything is a ledger. The tinted band in frame 3 does work that distance could do. Rows of equal items that are not really equals:
- The 2x2 problem grid in frame 2: "AI agents blur identity lines" is the headline's point but gets the same weight as the other three.
- The nine identical team rows in 4 and 5, each with the same yellow "allow" chip.
- The four quotes in 10 and 11: Chuck Hardy's "7 figures" claim is the strongest and is set smallest.

Worst frame for left edges: 3 has seven (64, the request arrows near 430, the PDP near 540, the policy arrows near 900, Hub near 1018, plus the 512 and 960 starts of the footer row). Frames 10 and 11 put the right-hand quote at 960 in one row and 736 in the next, so the two rows do not line up.

**6. Tempo.** The strip does move. It is cream ledger in 1 to 5, the tint shifts in 3, it goes dark in 6 and 7, quiet in 8, saturated yellow in 9, and back to cream in 10 to 12. The turn is frame 8 and the peak is frame 9. Two runs are interchangeable: 4 and 5 (the team lists, which are three of the same block), and 10 and 11 (log table, quotes, audit list: a pile of proof with no shape). Frames 2 and 4 are also near-twins in layout (mono kicker, two-line headline, ruled table on the left).

**7. The ending.** Yes, frame 12 answers frame 1 directly. The same ledger returns with the strike-throughs gone, allow / allow / deny, and "Every identity authorized. Every action governed." It is the best structural move on the page. One weakness: the closing table is set smaller and lighter than the opening one, so the answer is quieter than the question.

**8. Pictures.** There are almost none: the app-tile mascot in 3 and the giant black mascot silhouette in 9, both in one flat hand that matches the logo. The giant one is a sticker. It shows nothing particular, and it takes the dominant position in the peak frame away from the revoke row, which is the real picture. No text sits on a busy picture and there are no generated-image faults. The page has no product screenshot of Hub at all; for a product with a UI, that is a gap.

**9. The mark of a person.** The quickstart in frames 6 and 7 has `bugs_bunny`, BUGS001 and DAFFY002, `derivedRoles: owner`, the `resource_album.yaml` path and "version 0.58.0". Only someone who had actually run the Cerbos quickstart would put that there. `principal: iam_team` under each team name in 4 and 5 is a smaller instance of the same thing.

**10. Faults.**
- On the phone the header keeps only the logo and "Book a call". There is no menu, so Solutions, Product, Docs, Pricing, Try Cerbos and the GitHub stars cannot be reached from the first screen.
- In frame 1 the "deny" values sit about 8px to the right of the "effect" header.
- In frame 3 "← policies" and "← context" run straight into "Policy Administration Point" with no gap.
- In frame 7 the highlighted YAML lines use ragged dark bars of uneven length; they look like an accidental text selection.
- The struck-through principal, action and resource in the hero read as "deleted", not "denied". The strike lands on the nouns, and the effect column, which carries the meaning, stays plain.
- The visitor sees disclaimers that read as scaffolding: "Drawing of what a Cerbos decision record holds... Not a real log." in 10, and "Example requests, after the diagram on cerbos.dev." in 12.

**11. Against the old page.** The old page had customer proof that this one lost: the logo marquee directly under the hero (Blockchain.com, Salesroom, Wizeline and others), faces on the testimonials, award laurels, and a wall of integration and SDK logos. All of that is now one line of grey text. It also lost a hero image: the old mascot-in-a-box with ✓/✗ identity chips. A regular visitor would still know where they are from the logo, the headline and the mascot, though the brand yellow is nearly absent until frame 9. The new page looks far more like one person cared about it, and it is the one I would remember tomorrow (the struck-through deny ledger and the yellow revoke frame). The old page is a generic stack of rounded cards.

## Three changes, in order of effect

1. **Make the ledger the figure of the first screen.** Move the deny table into the empty right half of the hero at about twice its current type size, with strike-through only on the effect cell. The headline sits to its left, and the dead band under the buttons closes so frame 2's kicker starts on the first screen. The squint should then show headline plus ledger as one figure.
2. **Turn frames 10 and 11 into one shaped proof frame.** Restore the customer logos as a single row, and set one quote at display size (Chuck Hardy's "7 figures", or Rob Crowe's "millions of times a day"). The other three quotes go small, all on one shared column grid, and the compliance list and awards fold into that frame instead of trailing as separate ruled rows.
3. **Merge the three team lists in frames 4 and 5 into one nine-row ledger.** Make the team the principal column, and take the yellow "allow" chip off every row. Save yellow for the moments that change state: the quickstart response, the revoke in 9, and the closing table. The run from 4 to 5 collapses into one frame and the yellow regains its meaning.

## One thing to protect

The ledger arc: the struck, all-deny table in frame 1, the live rule toggles in 6 and 7, the "deny, revoked" row in 9, and the same table answered in frame 12. Every revision has to keep that thread intact and in the same monospace grammar.

## One word

composed

## Scores

| | |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 7 |
| Use of empty space | 5 |
| Grouping | 5 |
| Tempo | 7 |
| Ending | 8 |
| Pictures | 4 |
| Finish | 6 |
| **Overall** | **6.5** |

## Old page or this one

This one is **better** than the old page. It has a real idea, a turn and an ending that answers the opening. It is not "much better" because it threw away the customer logos and faces the old page used as proof, it left the first screen half empty, and on the phone it has no navigation at all.
