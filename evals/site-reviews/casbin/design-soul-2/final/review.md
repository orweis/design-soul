# Apache Casbin home page (redesign): review

Strip frames: 1 hero with the four model section names; 2 language picker, one-line code sample, three features; 3 online editor; 4 editor's lower half, then numbered list items 1 and 2; 5 item 3 (Role Manager) and "Who's using"; 6 logo wall and the start of the footer; 7 footer with the Apache Incubator notice.

## 1. The idea
With the first frame covered: a Casbin policy is four bracketed sections in one small file, so the page opens by printing that file, `[request_definition] [policy_definition] [policy_effect] [matchers]`, as headline type with the real line of each on the right edge, and an ACL/RBAC switch above it. That is an idea, not a style. The subject is a config format, and the hero is the config format.

## 2. Reach
The idea works in frame 1. It comes back in frame 2, where `path/to/model.conf` in the one-line `NewEnforcer` call gets the same wavy underline as "applications", which ties the file in the hero to the file in the code. It comes back again in frame 3, where the editor's Model pane shows the same four bracketed sections, extended with `[role_definition]`. After that it stops. The three feature columns (frame 2), the numbered list Policy Persistence / Enforcement at Scale / Role Manager (frames 4 and 5), the logo wall (frames 5 and 6) and the footer (frames 6 and 7) could be lifted onto any other open-source library site unchanged. The numbered items cry out for the motif: persistence is where `p` lines live, and the role manager is what `g = _, _` means. But they are set as plain prose with big numerals.

## 3. Figure
In the squint the figure is plain: the four white bracketed words stacked on the left, a heavy block that outweighs "Apache Casbin" itself. Later frames: frame 2 has none. The language icon row, the dark code bar and three equal columns compete. Frame 3 has one, the editor screenshot. Frame 4 has the role graph at the top, then nothing. The numbered list is a column of grey text with no dominant thing. Frame 5 has "Who's using Apache Casbin?" as headline, then the grid. In frame 6 the logo grid is 34 equal tiles, so nothing dominates. Frame 7 has none.

## 4. Emptiness
On the first screen the empty space is one shape: the upper right, above the buttons, and the band of right-aligned code beside the huge words. It works because the code lines sit at the far edge and leave the field between them open. Quiet frames: the three-feature band in frame 2 has generous air above and below, and that is fine. Failed space: the numbered list (frames 4 and 5) is set in a column about 880px wide, and the right third of the page, about 500px by 1,400px, is empty lilac with nothing to frame. It reads as a missing illustration, and the old page had pictures exactly there. There is also about 120px of dead band under the code sample (end of frame 2) before the grey feature band starts.

## 5. Grouping
Rules carry the hero well: the hairlines under each section name make it a file. Elsewhere the boxes do distance's work. The code sample is a full-width dark slab for a single line. Each of the 34 logos sits in its own bordered white tile, and a grid of cards for marks that are already distinct shapes is pure noise. In the language row, each icon also gets a white tile. The three feature columns are true equals. The three numbered items are not: Role Manager is the one that ties to RBAC and to the hero's switch, and it gets the same weight as filtered loading. Left edges: the worst frame is 5/6, with text at 64, the numbered-list body at 152 and the logo grid starting at about 84, not 64. The grid is centred, with a two-tile orphan row (an unnamed house mark and a nearly invisible "sphereon"). So that frame has three left edges where one would do.

## 6. Tempo
The strip does move: dark hero (1), light (2), dark editor (3), light list (4 and 5), lavender logos (5 and 6), dark footer (7). The turn is frame 3, the editor, where you stop reading about the model and see it run, with `true`/`false` results and the alice/bob role graph. The peak is frame 1, which is a problem, because the page climaxes on its first screen and then walks downhill. Frames 4 and 5 (numbered list) are interchangeable with the feature columns in frame 2. That makes two runs of "three things Casbin does" in prose, in two layouts, saying overlapping things: storage appears in both.

## 7. The ending
First frame: four section names at display size, a statement about what an authorization model is. Last frame: a logo grid, then a dense footer with three link columns, star counts, and a centred Incubator disclaimer. It does not answer the opening. There is no closing call (Get Started / Try the editor) at the hero's weight. The page ends on other people's logos and legal text. The small Gopher-with-shield in the footer is the only echo of the brand.

## 8. Pictures
The thing itself is shown: the editor screenshot in frame 3 is the real product, with a caption that explains how to read it ("requests on the left of the result pane, true or false on the right"). That is the best picture on the page. The hero's "picture" is the model text itself, which is right. The language icons and customer logos are third-party marks, so they are stickers by definition, though honest ones. The violet network-mesh background behind the hero and the editor is a generic "tech" texture. It is by no particular hand and shows nothing particular, and the `[ ]` hero type sits directly on it. Legibility holds because the type is huge, but the right-hand code lines (`m = r.sub == p.sub && ...`) sit on the busiest, pinkest part of the mesh. Several logo tiles are near-invisible: vmware, Bose, a pale swoosh logo, the tiny Hewlett Packard Enterprise mark, and sphereon. Each needs a dark or resized version. The Apache Incubator logo in the footer is dark grey on dark purple and almost disappears, a fault carried over from the old page. No generated-image faults.

## 9. The mark of a person
The ACL/RBAC switch with the note "The minimal ACL model, from How It Works", and the choice to print `e = some(where (p.eft == allow))` as the hero's supporting line. Only someone who knows Casbin would know that the four-section file is the thing users must learn first, and that this effect line is the default everyone copies. The editor caption is another such detail.

## 10. Faults
- Desktop header: the search box's "Ctrl K" key hint wraps onto two lines and overflows its little box (top right of frame 1).
- In the code sample, `path/to/model.conf` is set in a visibly smaller monospace than the rest of the same line, and its pink wavy underline reads as a spellcheck error, not emphasis. The same squiggle under "applications" and "Golang" has the same problem.
- The hero's opening bracket `[` hangs left of the 64px content edge, at about 46px. That is deliberate optical hanging, but the hairlines below start at 64, so the brackets look as if they overshoot their rule.
- The logo grid is off the page's left edge and ends with an orphan row of two.
- The Incubator logo is unreadable on the footer purple.
- Phone: the header is one row (logo, language, search, theme, menu). The first screen says what the product is, shows both buttons, and reaches the first two sections of the model, which stack well with code under each name. Main links sit behind the hamburger, which is acceptable.
- No maker's notes to self, though "From Get Started" / "Open the Golang repository" in tiny type above a one-line code sample reads as plumbing.

## 11. Seen before
The shell is this year's developer-tool template: violet gradient with a network-mesh texture, a "News / v3.11.0 Released" pill, a big bold grotesque, a two-button pair, "Who's using" logo cards, and a three-column dark footer with star counts. The one move that is not template is the hero's set-in-type config file. Oversized code tokens as display type have been done before (some language and framework sites set syntax as headlines), but using the product's own four-part model as the page's structure is particular to Casbin.

## 12. Against the old page
The old page had a rotating "Open-source authorization for clouds / web apps / ..." line, a centred hero with a logo marquee under it, one large illustration per feature (database stack, scales, a "tree" of icons), and a full-width editor. This one lost:
- the logo strip in the first screen. Social proof is now pushed to frame 5.
- the pictures beside the three numbered items. The illustrations were clip-art, but their slots held the right half of the page, and now that half is empty.
- the larger, full-bleed editor.

A regular visitor would know where they are. The nav, Gopher logo, violet hero, buttons, editor and logo list are all intact, in roughly the same order. The new page looks more like one person cared: the hero is about Casbin, not about "authorization for clouds", and the switch and caption are considered. The old page's clip-art (generic scales, a stock icon tree with a dollar sign and a dress) was by three different hands. You would remember the new first screen tomorrow. You would not remember the old one.

## Three changes, in order of effect
1. **Carry the four-section file down the page.** Recast the numbered list (frames 4 and 5) so each item is pinned to the line of the model it governs. Show Policy Persistence beside the actual `p, alice, data, read` lines of a policy file, set in the hero's type. Show Role Manager beside `[role_definition] g = _, _` and the real `g, alice, reader` lines from the editor sample. This fills the empty right half with the product's own text, not with new pictures.
2. **End on the model, not the logos.** After "Who's using", close with a frame that answers the hero at its weight. Set the RBAC version of the same four sections at display size, with `[role_definition]` added. That is exactly what the editor in frame 3 shows. Put Get Started and Try Online Editor under it at hero size, so the page's last word is the file it opened with.
3. **Strip the boxes from the logo wall and the language row, and fix the weak marks.** Set the logos as one uncarded grid aligned to the 64px edge, with no orphan row (34 marks fit in rows of 17 or of 7 + 7 + ...). Swap in dark-background or larger versions of vmware, Bose, the pale swoosh logo, HPE and sphereon, plus a light version of the Apache Incubator mark. Make the code sample a plain line with no slab, and drop the spellcheck-style squiggle from `model.conf`. Instead, set it at the same size in the accent colour.

## One thing to protect
The hero: the four bracketed section names at display size, with their real lines right-aligned and the ACL/RBAC switch above. It is the only place the page is unmistakably Casbin, and it works on the phone too.

## One word
**poster**. The idea is in the first screen and in the editor, and the rest of the page reverts to a stack.

## Scores
| | |
|---|---|
| Idea | 8 |
| Reach of the idea down the page | 4 |
| Use of empty space | 5 |
| Grouping | 5 |
| Tempo | 5 |
| Ending | 3 |
| Pictures | 6 |
| Finish | 5 |
| **Overall** | **6** |

## Old vs new
The new page is **better**. Its hero has a real idea where the old one had a slogan carousel, and it replaces three styles of clip-art with one look. It loses first-screen social proof, leaves the feature list half-empty, and ends no more strongly than the old page did.
