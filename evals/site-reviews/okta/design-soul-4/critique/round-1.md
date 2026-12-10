# Fresh eyes, round 1: Okta home page redesign

Strip frames (new): 1 hero · 2 Blueprint Alliance + the four questions · 3 "1 of 4 Where are my agents?" + inventory · 4 "2 of 4 / 3 of 4" pair · 5 "4 of 4 How do I respond?" + Aurora Auditor card · 6 deactivation toasts, "Stop a risky agent", "Every identity, in one directory" · 7 identity rows + logo row · 8 McLaren 100% + analysts + closing headline · 9 closing buttons + newsroom list · 10 footer.

## 1. The idea
Without frame 1: the page walks an agent out of the dark. The ground goes from black to navy to electric blue to pale periwinkle to off-white as the four Blueprint questions (where, what can they do, what are they doing, how do I respond) are answered, and it closes on "Every identity out of the shadows". This is an idea, not just a style.

## 2. Reach
The idea is at work in frames 2, 3, 4, 5 and 6. In 8 it comes back only as the closing line. Frames 7, 9 and 10 could go onto any SaaS site unchanged: three ruled product rows, a logo strip, a "Start a free trial / Expert webinars / Talk to an expert" column, and a newsroom list. Most of frame 8 (the McLaren 100% and the Gartner and Forrester rows) is generic too.

## 3. Figure
In the squint, the figure is the bright tilted cluster of product cards on the right. The headline is a close second. They nearly tie, but the cards win.
- 2: one figure, the four-question index, with the orange fourth question.
- 3: one figure, the inventory picture.
- 4: two pictures of equal weight. That is deliberate, and it rightly makes questions 2 and 3 lesser than 1 and 4.
- 5: one figure, "How do I respond?" and the oversized Deactivate card.
- 6: the toasts, then a quiet field.
- 7: none. Three rows and six logos all weigh the same.
- 8: "100%" on the left, but it competes with the analyst column and then with the closing headline, which arrives in the middle of the frame.
- 9: none.
- 10: none.

## 4. Emptiness
First screen: the space is a black L around the headline. It runs above the headline and down the left under the buttons, and it is one shape. The black also bleeds into the picture side, so the cards float. That is good.

The quiet frame is 6: the periwinkle field after "Stop a risky agent in one action." It is earned.

Gaps that frame nothing:
- The dark band between the hero and the Blueprint block, at the bottom of frame 1 and the top of 2.
- The blank under "Explore customer stories" in frame 8.
- The roughly 200 px under the closing column before the newsroom rule in frame 9. It reads as padding waiting for something.

## 5. Grouping
Rules are doing what distance could do in three places:
- the identity rows (7)
- the analyst pair (8)
- the closing right column and the newsroom list (9)

That makes four ruled lists in a row, so the bottom third becomes table after table.

Rows that look equal but aren't:
- The three identity rows in 7. Agentic identity is the subject of the whole page above, yet it gets demoted to one row among three, and its link repeats "Explore Okta for AI agents" from frame 3.
- "Start a free trial" in the closing column of 8 and 9. It is a heading sitting right beside an identical blue button, and none of the three right-hand rows shows a link or an arrow, so they look like dead items.

Worst left edges: frame 7 has four (64, 744, and the ragged starts of the right-aligned links at about 1118 and 1165). Frame 1 has three: 64, the picture at about 770, and the caption at 820, which aligns with nothing.

## 6. Tempo
Yes, the strip moves.
- The turn is frame 2: the index of four questions, with the fourth set in orange.
- The peak is frame 5: "How do I respond?" at display size over a card blown up to fill the width, with Deactivate in blue.
- Frame 6 is the exhale.
- Frames 7, 8 and 9 are interchangeable. They share the same off-white, the same two-column split, the same light type size and the same ruled rows. The rhythm that 3 to 5 built dies here.

## 7. The ending
Side by side, frame 1 "Bring agents out of the shadows" and the closing "Every identity out of the shadows" are a true answer, at the same size and weight. That is the best structural decision on the page. But:
- It is not the ending. The newsroom list and the footer follow it.
- It arrives halfway down frame 8, under analyst blurbs.
- It has no picture, where frame 1 has the product.
- The ruled three-row column beside it splits the attention.

So it answers at the same weight but in the wrong place, and it sounds like one item among several.

## 8. Pictures
The thing itself is shown throughout: the AI agents table, the agent inventory, the directory, the Agent Gateway configuration and the deactivate flow. These are real product screens, and they are a big step up from the old page's Midjourney office.

They are not quite by one hand:
- The hero is a tilted 3D glass cluster.
- Frames 3 and 4 are flat cards on blue squares.
- Frames 5 and 6 are a raster blown up to full width. Its type is visibly soft ("Aurora Auditor", "agentDescription").

None of them is a sticker, and no text sits on a busy picture. There are no generated-image faults.

The lower half (frames 7 to 10) has no picture at all.

## 9. The mark of a person
The Blueprint Alliance's four questions are turned into the page's spine ("1 of 4" through "4 of 4"), and the fourth is set in the page's only orange. The captions read like someone who knows the product:
- "every agent listed with a status and an owner"
- "Agent Gateway, configured to admit one agent"
- "532 agents found; 72% already managed in Okta. Example inventory."

## 10. Faults
- **Hero glow seam.** The hero's purple glow stops on a hard horizontal edge exactly at the fold (y≈900, right half).
- **Clipped toast.** The blue stage in frame 6 ends on a straight line that cuts off the "Deactivation is running" toast at its bottom edge.
- **Hero baselines.** The hero caption ("Okta for AI Agents: …") and the three chips sit on different baselines, about 20 px apart. They read as near-misses.
- **Mobile caption edge.** On the phone, the hero caption is indented to about 80 px while everything else sits at 40 px.
- **Soft raster.** The Aurora Auditor card is an enlarged raster with soft type.
- **Orphaned word.** The Workforce identity description wraps "human." onto a line of its own, which makes that row taller than its siblings.
- **Dead-looking rows.** The closing right column has headings with no visible link.
- **Footer note.** The footer line "Unofficial design concept. Not affiliated with Okta." is a note from the maker, not something written for a visitor. It is fine for a concept, but it has to go before anything ships.

Phone: the header is one row (logo, Search, Login, Menu), Menu reaches the main links, and the first screen shows the headline, the subhead, both buttons and the top of the product. That is good.

## 11. Seen before
Yes:
- The black hero with an oversized thin grotesk headline on the left and a tilted isometric cluster of UI cards on the right is the 2024–26 dev-tool and security template (Linear, Vercel and many others).
- The scroll from dark to light and the "1 of 4" chapters are familiar from Stripe-style launch pages.

What keeps it from being only the template is that the chapters are the industry's own four questions, and the darkness is the subject itself.

## 12. Against the old page
What it lost:
- The old page's one real photograph: the McLaren car behind the 100% story. The new 100% is a bare number.
- The newsroom thumbnails.
- The warm red-orange edge in the gradients, which gave the old page some heat.

A regular visitor would know where they are: the headline, nav, logo and blue are unchanged.

The new page looks like one person cared about it. The old one is a pile of rounded cards and carousels around a generated stock scene. The new one is the one I would remember tomorrow, because of the four questions and the deactivation peak.

## Verdict

**Three changes, in order of effect**

1. **Make the closing the last word, and give it the product.** Move the newsroom list above the analysts, or cut it to one "More from the newsroom" line, so "Every identity out of the shadows" sits directly above the footer, alone, on the fully lit ground. Bring back the hero's AI agents table under it, now flat, front-on and in daylight, as the answer to the tilted one in the dark. Replace the right-hand column of three ruled rows with one line of text links under the two buttons ("Expert webinars · Talk to an expert"). That also removes the duplicate "Start a free trial".
2. **Draw "Every identity, in one directory" as the directory, not three ruled rows.** Use the directory screen the page already owns (frame 4's sidebar has People and AI Agents). Make Agentic, Workforce and Customer its entries, and lead with Agentic. That way frame 7 carries the motif instead of being a product list any site could have. While in the proof block (frame 8), put the real McLaren photograph back behind or beside the 100%, so the lower half holds one picture of the world.
3. **Fix the seams.** Let the hero's purple glow fade into the next band instead of stopping on a ruled edge at the fold. End the blue stage below the second toast so "Deactivation is running" is whole. Export the Aurora Auditor card at the resolution it is shown at. Put the hero caption on the chips' baseline, and move the phone caption to the 40 px edge. Shorten or widen the Workforce description so all three rows are one line.

**One thing to protect:** the four-question spine. That is the index in frame 2 with its orange fourth question, carried through "1 of 4 … 4 of 4" to the full-width Deactivate peak, on ground that lightens as it goes.

**One word:** *composed*. The idea, the space and the sequence are all there for the first two-thirds. Its last third is a stack that the first two change above would fix.

## Scores

| | |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 6 |
| Use of empty space | 7 |
| Grouping | 6 |
| Tempo | 7 |
| Ending | 6 |
| Pictures | 7 |
| Finish | 6 |
| **Overall** | **7** |

**Old vs new:** the new page is **better** than the old one. The top two-thirds is much better. The bottom third is roughly the same, and it lost the old page's one real photograph.
