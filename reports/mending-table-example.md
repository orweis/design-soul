# The Mending Table

A worked example for the [Design Soul plan](../PLAN.md). The workshop, client brief, photograph description and booking records below are fictional fixtures. The three services compared are real. This is a design exercise on paper. The review at the end specifies what a builder and a participant would have to demonstrate.

## The commission

A neighborhood workshop wants a bespoke public page, a refinement to its existing booking app and a printable visit slip. The organizer says visitors bring one garment with an open seam or loose hem and sew alongside a volunteer. The supplied image description shows a denim cuff, the visitor holding the fabric open and the volunteer starting a stitch in blue thread. The same cuff appears throughout the image. The fixture provides session times, availability, a venue name and address, and a booking-status lookup. It supplies no repair success rate or testimonials.

The design question is whether a first-time visitor with a split sleeve can tell who does the mending and find a session they can attend. The possibility that they expect a drop-off counter is a hypothesis. A short conversation with someone who recently considered coming would establish whether it is the right one.

## What else could the visitor do?

Desk review, 9 December 2026. Starting question for each service was “I have an open seam. Who will do the work, and where do I start?”

| Alternative | What the public path actually offers | Consequence for this brief |
| --- | --- | --- |
| Repair Café | Its overview describes bringing an item and repairing it with help. The visit page offers a local search. | People need both a description of participation and a way to reach a place. Preserve a direct route to the schedule. [About Repair Café](https://www.repaircafe.org/en/about/) · [Find a location](https://www.repaircafe.org/en/visit/) |
| iFixit | The clothing directory leads to an open-seam guide with photographed steps. Someone can start the repair where they are. | A tightly cropped seam and step numbers could make this workshop look like a self-guided tutorial. Show the other person in the frame. [Clothing directory](https://www.ifixit.com/Device/Clothing) · [Open-seam guide](https://www.ifixit.com/Guide/Repair+an+open+seam+%28ladder+stitch+-+invisible+stitch%29/175028) |
| Patagonia | Its repair page offers care guides and an entry to a mail-in repair form, where the visitor can send an item away. | An immaculate finished cuff would also suit a send-away service. The handoff in the middle of the repair is stronger evidence for this offer. [Product care and repair](https://www.patagonia.com/repairs/) · [Mail-in form](https://www.patagonia.com/start-repair/) |

Leaving the sleeve in a drawer is another plausible alternative. Only a visitor could tell us whether it mattered in their decision. The desk review establishes what the other services offer. It leaves their usability and customers' motives open.

## Two sketches from the same material

| Direction | Opening and next move | Where it earns its place |
| --- | --- | --- |
| Find your repair | Open on the cuff close up. Offer “Open seam” and “Loose hem,” then show which session covers the selected repair. | Strong if visitors already understand the workshop and mainly doubt whether their garment qualifies. It spends the first click on diagnosis. |
| Sit at the table | Open on two people holding one cuff. Give the visitor a direct link to the schedule, then explain which garments people can bring. | Strong if participation is the uncertainty. It spends the best image on evidence of working together. |

Choose **Sit at the table** for the stated question. Keep the garment language from the first sketch for the eligibility section. Retain the first direction as an alternative if interviews show that eligibility dominates. The choice changes the photograph, first action and order of information.

## Carry the choice through the website

Use the two hands and the open seam as the focal point. Give the photograph room for the viewer to understand where each hand comes from. Keep the worktable's daylight and actual marks. The blue thread can connect an image detail to its caption. Set the words in an upright humanist sans, with enough weight to hold their own beside denim. Align titles to the text column and session times by their numerals. Use plain names for actions. Save the warmest language for the invitation.

| Moment | Composition and content | Detail to inspect |
| --- | --- | --- |
| First encounter | Place the photograph beside “Mend that sleeve with us.” Follow with “Bring one garment and sew alongside a volunteer.” The primary action is “Find a session.” On a phone, keep the invitation, action and a crop showing both roles close together. | Do the two people still read as collaborators? With the image missing, the sentence should still explain the offer and the link should work. |
| “Can I bring mine?” | Give a concrete example. “If the edge of a sleeve or trouser leg has come unstitched, bring it in.” Pair it with the open seam from the photograph. Leave a pause before the schedule so a reader can finish this answer. | A visitor with a loose hem should be able to recognize the category in everyday words. |
| “When can I come?” | Arrange session times in a quiet list. Give the day, time, venue, availability and booking action a consistent order. This is where precision earns the reader's trust. | The fullest venue name must fit. A full session reads “Full” in text. Only an available session offers booking. |
| “What happens next?” | Close with what to bring and what the volunteer will do. Return to the schedule if someone reached this section while deciding. | The invitation promises help starting a repair. A finished result depends on the garment. |

In a real commission, source and inspect the approved photograph before judging the crop. If it is missing, the honest first pass is the specific invitation and a working schedule. A generic photograph of a pristine coat cannot provide the missing evidence.

## Carry less of it into the app and the slip

**Booking app.** The first view after choosing a time leads with the selected session, venue and confirmation action. Keep the existing controls, type scale and back behavior. A last seat can disappear while the form is open. In that state, say “That session has filled up. Choose another time,” keep the visitor's details and offer available sessions. If a submission times out, use the existing status lookup before offering to submit again. Confirmation appears only for a recorded booking. The photo has already done its job.

**Printed visit slip.** Put the confirmed date, time and full address together at the top. Put “Bring the garment with the open seam or loose hem” below them. A small detail of the cuff may sit with that instruction if it still reads at print size. The slip should give someone standing at the bus stop the information needed to arrive, even in grayscale and without a connection. Check the exported page at actual size and read its text in order from the title through the address and packing instruction.

**Builder handoff.** The commission asks for a bespoke public page. Choose Hallmark and pass the shared-work idea and available material through its custom route. Give the existing app's owner the selected session and failure cases for a scoped Impeccable `harden` pass. Use the project's document authoring tool for the slip. Each owner gets the same service facts and its own deliverable. [Upstream routing in the plan](../PLAN.md#working-with-hallmark-and-impeccable)

## What would send it back

| Trial | A finding that would change the work | Correction and retest |
| --- | --- | --- |
| Show the first screen briefly and ask “What happens here?” Then give a representative visitor the task of attending a session. | They describe a mail-in repair. On the phone, the crop shows only the volunteer's fingers. | Widen or replace the crop so both people's roles read clearly. Keep the factual invitation. Repeat on the same phone width and check the wide image again. A fresh participant can test the interpretation. |
| Select the last seat, let a second visitor book it, then try to confirm the first selection. Separately simulate a lost response after the service has saved a booking. | A false confirmation appears, or retry creates a second reservation. | Reconcile availability or the existing booking. Keep the visitor's input. Repeat both sequences and verify the resulting record count and visible status. |
| Print the slip in grayscale with the longest supported venue name. Navigate the digital export by heading. | The address breaks across pages or the caption is read between the street and city. | Keep the address block together and correct the source reading order. Re-export, inspect the same record, and find the venue again using only the slip. |

If the booking and print tasks work but visitors still expect a drop-off service, another round of spacing adjustments will do little. Reopen the assumption about participation and compare the two sketches with visitors.
