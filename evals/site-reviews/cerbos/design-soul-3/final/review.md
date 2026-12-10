# Cerbos home page, redesign (design-soul-3, final): review

Images opened: fold, full (in eight crops), mobile, squint, strip; and the same five in `before/` (full looked at in crops).

## 1. The idea
With the first frame covered: the page is one authorization log that fills in as you scroll. It starts with no policy and every request denied. Then a policy is loaded, a rule changes the answer, an agent's action is revoked, the revocation is logged, and the same three requests end answered. It is an idea, not just a style: the principal / action / resource / effect table is both the thing being sold and how the page is built.

## 2. Reach
The idea is visibly at work in frames 1 (deny, deny, deny), 2 (the "principal / rule: none yet" table), 4 ("Policy loaded." over a principal / can now / how table), 6 (the real quickstart YAML and its responses), 8 (the allow row struck through, "deny, revoked"), 9 ("Logged." and the who/what/when/which-policy record) and 11 (the hero table again, now allow, allow, deny). Frame 3's request → / ← effect arrows half-carry it.
The content could be lifted onto any site unchanged in frame 5 (a strikethrough comparison table that any vendor has), frame 10 (a logo row, one big quote, three small quotes), the proof row at the top of frame 11 (audit-ready, recognized, standards), and the 2×2 problem grid on the right of frame 2.

## 3. Figure
Squint: the four-line headline on the left is the one figure. The table on the right is lighter and reads as its companion, not a rival. That is right.
- 2: two things of equal weight, the "none yet" table and the 2×2 grid of problems. Neither leads.
- 3: one figure, the yellow mascot tile at the centre of the PEP / PDP / Hub diagram.
- 4: one, the nine-row team table.
- 5: one, the comparison table. The yellow highlights lead the eye correctly.
- 6: one, the dark quickstart panel (YAML next to the response).
- 7: one, a single centred sentence in a lot of space.
- 8: one, the yellow band with the "deny, revoked" chip. The big mascot is a second, smaller weight, which is fine.
- 9: one, the decision-record table, though it is small for its frame.
- 10: several of equal weight: the logo row, the big quote, and three small quotes.
- 11: one, the closing table and headline. The proof row above it is a second, weaker band.
- 12: the footer, none, as it should be.

## 4. Emptiness
First screen: the empty space is one clean shape, a channel between the headline column and the table, plus the band under the table on the right. It is not scattered.
Quiet frames: frame 7 is allowed to be quiet, and that is the right instinct before the yellow band. But it is about 600px of off-white around one centred line, the only centred text on the page, and on its own it reads more like a gap than a held breath.
The gap that frames nothing: under frame 2 (top of the second crop) the four-row "none yet" table ends, and there is about 180px of off-white before the beige band starts. It looks like a block that didn't load. There is also a smaller dead patch under the comparison table in frame 5, before the dark panel.

## 5. Grouping
Mostly done with distance and hairlines, which suits the log idea.
- Bands doing distance's work: the beige band in frame 3 and the dark band in frame 6 both earn their place. The beige one changes the ground for no reason the page explains. The proof row in frame 11 uses three top rules that add nothing a gap wouldn't.
- Rows that are not really equals: the three small quotes in frame 10 (a CEO, a principal engineer and a staff engineer saying three different kinds of thing, set as triplets). The three proof columns in frame 11 (a compliance list, an awards list, one sentence about a working group). In frame 5, the five comparison rows are equals, and they are made well.
- Worst left edges: frame 2 has four (headline/table at 64, the problem grid's two columns at 624 and 1016, and the grid's internal text). Frame 3 has five across the diagram (64, ~425 arrow labels, 557, ~913, 1051). The diagram earns them, but the bottom row of "models / runs / identity providers" sits at 64 / 512 / 960, which is a different grid from the diagram above it.
- Misaligned: in frame 5 the last row's bottom rule starts at the second column (x≈320), not at 64 like the others.

## 6. Tempo
It moves. The turn is frame 4, where "Policy loaded." is the first state change and the page goes from problem to capability. The peak is frame 8, the yellow band where the allow row is struck through and "deny, revoked" appears in red. Frame 6 (dark) and frame 7 (pause) wind up to it well.
Interchangeable run: frames 10 and 11 (top). Logos, a big quote, three quotes and three proof columns are four proof blocks in a row, in any order. Frame 5 could also swap with frame 4 without anyone noticing.

## 7. The ending
First and last side by side: frame 1 is "Authorize every identity. Govern every action." over deny, deny, deny, under "No policy loaded." Frame 11 is "Every identity authorized. Every action governed." over allow, allow, deny, under "Policy loaded. Every request answered." It is the same layout at the same weight, and the agent keeps its deny. The last frame truly answers the first and is not a note above the footer. That is the best thing on the page.

## 8. Pictures
The thing itself is shown: real policy YAML and real responses from the Cerbos quickstart (frame 6), and the request/effect table throughout. For software, that is the product.
Made pictures: only the mascot, in two places. It appears as the PDP tile in frame 3 and as a large silhouette cut off at the bottom of the yellow band in frame 8. They are by one hand (the brand's). In frame 3 it means something (it *is* the decision point). In frame 8 it is closer to a sticker, a mascot posing next to the point and not making it.
No text sits on a busy picture, and there are no generated-image faults. What is missing: integration and SDK logos are now a mono text list (frame 3 bottom). The old page showed them, and readers do scan for "does it work with Okta / Envoy / Kong".

## 9. The mark of a person
Three spots:
- "No policy loaded. Every request is denied." Default-deny is how the Cerbos engine actually behaves.
- The quickstart: `bugs_bunny`, `BUGS001` / `DAFFY002`, the derived role `owner`, `importDerivedRoles: - common_roles`, and "version 0.58.0".
- The audit table's "time of the decision, at the PDP that made it".

Only someone who has run the product writes these.

## 10. Faults
- Maker's notes to themselves: "Example requests, as in the diagram on cerbos.dev." under the hero table (frame 1). A visitor *is* on cerbos.dev, so this reads as a source citation for the designer. "The same example requests, now with a policy." in frame 11 is fine. The footer's "Unofficial design concept. Not affiliated with Cerbos." is a mock-up disclaimer that must not ship.
- Frame 5: the bottom rule of the Audit row starts at the second column. The struck-through competitor text is hard to read at that size, and readers have to read it to see the contrast.
- Frame 6: "bugs_bunny … asks to view:public and comment on two albums" but the response rows are labelled BUGS001 / DAFFY002 with no hint that these are album IDs. Of the selector buttons ("none / + owner rule / + public rule"), the selected one is a light fill, and it is not obvious that it is the active state.
- Frame 2: the gap after the "none yet" table (see 4).
- Phone: the header is one row (logo plus a "Menu" button), with the promo bar above it on two lines. Main links are reachable through Menu. The first phone screen shows the headline, subline and both buttons, so it says what the page is about. The "No policy loaded" table starts just under it and only its first row shows. That is acceptable, but the hero's best idea is mostly below the fold on the phone.
- The mascot in the logo still wears a Santa hat. That is seasonal, but check it is meant.

## 11. Seen before
Yes, in its parts. A geometric sans (Poppins-like) on warm off-white with monospace labels and hairline tables is the 2024–26 developer-tool editorial look (Linear-, Vercel-, Tailscale- and Oxide-adjacent pages, and many YC infra sites). The split hero with a headline on the left and a live-looking data table on the right is common. A full-bleed yellow band with a brand mascot is the stock "accent section".
What is not stock is the through-line: the same three requests going from deny to allow across the page, with a revocation in the middle. The shape is this year's. The sequence is not.

## 12. Against the old page
**What the old page lost:**
- The identities → PDP → actions diagram with green ticks and a red cross (old frame 5). It was the clearest single picture of what Cerbos does. The new frame 3 diagram is more accurate but less legible at a glance.
- The integration logos (Kong, Envoy, Okta, Auth0, language marks).
- The role tabs (Security / Engineering / IAM) as an interactive way in. The new team table replaces them well.
- The award laurels and headshots on the quotes, which gave people faces.

**Would a regular visitor know where they are?** Yes. They would see the same headline, the yellow, the mascot, the same "Purpose-built authorization, not a generic policy engine" comparison, the same quotes, and the same nav and buttons.

**Care and memory:** the new page looks like one person cared about it. The old one is a centred stack of rounded cards, icon tiles, a cookie banner over the hero, and a chat bubble. The new one is the one I'd remember tomorrow: no policy, a struck-through allow row, "deny, revoked", and every request answered.

## Three changes, in order of effect
1. **Make frame 7 carry the request that frame 8 revokes.** Under "Then an agent goes beyond its scope.", set the live row `ai_agent  approve  transfer  allow` in the hero's table style. The yellow band then strikes through a row the reader just watched pass, not one it introduces itself. This also fills the 600px pause with exactly one thing, and the quiet keeps its point.
2. **Tell frame 2's problems in the table, not beside it.** Fold the four problems (over-permissioned access, blurred agent identity, standing access, no kill switch) into the "principal / rule" table as its rule column or as notes under each "none yet". Then delete the separate 2×2 grid and the dead gap below it, so the frame has one figure, in the motif.
3. **Collapse the proof run in frames 10–11 into one band.** Keep the logo row and the Chuck Hardy quote at full size. Set the other three quotes as a single, smaller row with their companies' logos. Move "Audit-ready for…" and the AuthZEN line into the closing frame as one mono line under the final table ("Logged for SOC 2, HIPAA, ISO 27001…"). Bring back the real integration logos (Okta, Auth0, Envoy, Kong, language marks) along the bottom of frame 3, where the mono list now sits. They are real assets the old page already had.

(Before shipping, also remove "as in the diagram on cerbos.dev" and the "Unofficial design concept" footer line, and fix the short rule in frame 5.)

## One thing to protect
The bookend: the hero table of three requests all denied under "No policy loaded.", answered in the last frame by the same three rows (allow, allow, deny) under "Policy loaded. Every request answered." Do not let a revision restyle one without the other, or turn the last one into a CTA strip.

## One word
**composed**

## Scores
| | score |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 7 |
| Use of empty space | 6 |
| Grouping | 7 |
| Tempo | 7 |
| Ending | 9 |
| Pictures | 6 |
| Finish | 6 |
| **Overall** | **7** |

## Old versus new
This one is **much better** than the old page. The old page was a centred stack of interchangeable card sections behind a cookie banner. The new one has an idea, a turn, a peak and an ending that answers the opening. It loses some at-a-glance clarity, which needs restoring: the identities → actions diagram and the integration logos.
