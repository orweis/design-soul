# Score: Apache Casbin (casbin.apache.org home page)

Opens with: a promise, answered at once by the tool's own working sample (the model file and one request)
Body: story with a list inside (the languages, the storage backends and the wall of users are lists)
Scope: rebuild
Copy: may be rewritten (unofficial concept), but the owner's own sentences are kept where they say something only Casbin says

## 1. Look

`look.js` on the live page: 7 screens, 8 sections, 85% of text centred, one texture throughout (density range 0.09), largest quiet rectangle 0.08 (a centred stack), phone header reading 1022px (the whole centred hero wraps "authorizatio-n" across four lines at 390). The strip: purple hero, a row of language icons, three icon cards, the editor screenshot, then three alternating illustration/paragraph bands at equal height (stock-style drawings: database cylinders, scales, a circuit of icons), then a grey wall of 35 logos, dark footer with the Incubator wordmark.

### Material (ten facts, no adjectives)

1. An access model is a CONF file of four sections: `[request_definition]`, `[policy_definition]`, `[policy_effect]`, `[matchers]` (the PERM metamodel). (docs/how-it-works)
2. A policy is a line of comma-separated values: `p, alice, data1, read`. (docs/how-it-works)
3. Application code asks one question before a resource is touched: `e.Enforce(sub, obj, act)`, and gets `true` or `false`. (docs/get-started)
4. Changing from ACL to RBAC to ABAC is done by editing the model file, not the program: "You can change or upgrade your authorization mechanism by modifying the configuration file." (home page)
5. RBAC is one more line in the model: `[role_definition] g = _, _`, and role assignments are policy lines that start with `g`. (docs, RBAC; same shape shown in the editor screenshot on the home page)
6. The same model file and API run in Go, Java, Node.js, PHP, Python, .NET, C++, Rust, Delphi, Lua, Dart, Elixir and more; the docs keep a feature-by-language table and admit parity is not complete. (docs/overview)
7. Policies live wherever an adapter puts them: file (the default, inside the library), MySQL, Postgres, Oracle, MongoDB, Redis, Cassandra, AWS S3. (home page)
8. Filtered adapters load only the subset of policy a tenant needs. (home page)
9. The role manager can read role hierarchy from Casbin policy or from LDAP, Okta, Auth0, Azure AD. (home page)
10. Casbin does not authenticate: it does not check passwords or keep user lists. (docs/overview, "What Casbin Does Not Do")

Native object: the model file (`model.conf`) beside its policy file (`policy.csv`), with the Enforcer's answer.
Its states: a request is allowed (`true`) or denied (`false`); a model is ACL, RBAC or ABAC, and moves between them by a few edited lines.
The sentence only they say: "You can change or upgrade your authorization mechanism by modifying the configuration file."

### Keep

Old first screen, every control: logo + "Apache Casbin" (home), Docs (menu), Download, Plugins, Authorization Models (external), GUI Policy Editor (external), Blog, ASF (menu), Help, English (language), GitHub, Discord, Search (Ctrl K), theme toggle; news pill "v3.11.0 Released"; Get Started; Try Online Editor; OpenSSF Best Practices "Passing"; logo belt.

| What a visitor would miss | Amplify / carry / retire, replaced by … |
|---|---|
| The gopher-with-shield logo (casbin.svg) | carry, top left, real file |
| Indigo brand colour #443d80 | amplify: becomes the page's one signal (the edited line) and the button colour |
| Header links: Docs, Download, Plugins, Authorization Models, GUI Policy Editor, Blog, ASF, Help | carry, one row; ASF moves to the footer on desktop too only if row overflows (it does not: carried) |
| Language switch "English", GitHub, Discord | carry, header right |
| Search with Ctrl K hint | carry as a link-styled search field (opens docs search on the real site; here a link to /search) |
| Theme toggle | retire, replaced by `prefers-color-scheme` respect not built: note in summary (concept is light only). Named loss. |
| News pill "v3.11.0 Released" → GitHub release | carry, above the headline, smaller |
| "Open-source authorization for ___" with its rotating word (web apps, clouds, AI gateway) | amplify: the rotating word becomes the `obj` of the first request (see idea); words kept as found |
| Get Started, Try Online Editor | carry, first screen |
| OpenSSF Best Practices: Passing | carry, under the buttons |
| Row of language icons ("Use Apache Casbin with ___") | carry as the real icon files, redrawn as the list of languages the same model runs in |
| Three feature cards (models / storage / languages) | merge into the story beats; the icon drawings retire, replaced by the model file itself |
| Online editor screenshot (real) | amplify: the one real view of the product, large, at the peak |
| Three illustrated bands (Policy Persistence, Enforcement at Scale, Role Manager) with stock-style drawings | facts carried into the storage beat; drawings retire, replaced by the policy lines and adapter names they describe |
| Wall of 34 user logos | carry as real files, all of them, compressed into one calm block after the peak |
| Footer: Docs/Download/Getting Started/Management API/RBAC API/Middlewares; Discord/Stack Overflow/Google Groups; star counts per implementation; Follow @casbinHQ; Privacy; Terms; Incubator disclaimer; ASF trademark text; Incubator logo | carry all; star counts carry with date read; legal text verbatim |

### True

| Fact, number, name or quotation | Source | Date read |
|---|---|---|
| "Apache Casbin (Incubating)" | home page title, footer | 2026-12-10 |
| "A powerful and efficient open-source access control library that supports multiple authorization models" | home page | 2026-12-10 |
| Rotating words "web apps", "clouds", "AI gateway" | home page captures (fold, mobile, text) | 2026-12-10 |
| v3.11.0 Released → github.com/apache/casbin/releases/tag/v3.11.0 | home page | 2026-12-10 |
| OpenSSF Best Practices: Passing | home page | 2026-12-10 |
| PERM: Policy, Effect, Request, Matchers; CONF files | home page, docs/how-it-works | 2026-12-10 |
| ACL model text and policy lines `p, alice, data1, read` / `p, bob, data2, write` | docs/how-it-works | 2026-12-10 |
| `e.Enforce(sub, obj, act)`; `casbin.NewEnforcer("path/to/model.conf", "path/to/policy.csv")` | docs/get-started | 2026-12-10 |
| RBAC: `[role_definition] g = _, _`, matcher `g(r.sub, p.sub) && ...` | docs (RBAC), editor screenshot | 2026-12-10 |
| Storage: memory, files, databases; MySQL, Postgres, Oracle, MongoDB, Redis, Cassandra, AWS S3 | home page | 2026-12-10 |
| Filtered policy loading for large multi-tenant apps | home page | 2026-12-10 |
| Role manager: LDAP, Okta, Auth0, Azure AD | home page | 2026-12-10 |
| Languages: Golang, Java, PHP, Node.js, Python, .NET, Rust "and more"; docs table adds C++, Delphi, Lua, Dart, Elixir | home page, docs/overview | 2026-12-10 |
| "All implementations share the same API and behavior." / docs: "We aim for feature parity ... complete uniformity is not yet achieved." | home page / docs | 2026-12-10 |
| Casbin does not do authentication | docs/overview | 2026-12-10 |
| "Hundreds of projects use Apache Casbin, from Fortune 500 companies to new startups." | home page | 2026-12-10 |
| User logos (34 files under /img/users/) | home page | 2026-12-10 |
| Stars: Casbin 20.5k, jCasbin 2.7k, Node-Casbin 2.9k, PHP-Casbin 1.3k, PyCasbin 1.8k, Casbin.NET 1.3k, Casbin-CPP 258, Casbin-RS 1.2k | home page footer badges | 2026-12-10 |
| Incubator disclaimer, ASF copyright, trademark text | home page footer, verbatim | 2026-12-10 |

## 2. The idea

The one fact true here and of no rival: the whole authorization scheme is a four-section text file you edit, and the same file means the same thing in a dozen languages. (OPA asks you to write Rego programs; OpenFGA and Cedar give you a schema language; none sells "change the model by editing a config file".)

Widened: you change who can do what without touching the program.

| Candidate (truth → what the page does) | Kind | Phone sentence | Fits a rival? | Questions answered, of ten |
|---|---|---|---|---|
| A. Access is four sections of one file → the page is laid out in those four sections: request, policy, effect, matchers | layout | "The page is divided like Casbin's model file: who asks, the rules, how answers combine, how they match." | No, but forced: storage and languages have no natural section | 6 (table, number, break, footer, phone, last; button, picture, quotation, empty state strained) |
| B. Upgrading authorization is editing a few lines → the page edits one model down its length, ACL to RBAC to multi-language, and the answer changes with each edit | behaviour | "The page shows one small permissions file being edited as you scroll, and each edit changes who gets in." | No: only Casbin upgrades the model by editing config | 9 (table: languages load the same file; button: "edit"; number: stars dated; empty state: an empty policy denies everything; picture: the editor where you do it; break: each break is the next edit; footer: the file's end; phone: one column of file; last screen: the same request, answered) — quotation weak (there are none; proof is the logos) |
| C. Every request gets yes or no → each section opens with a request and its answer | behaviour | "Every section asks 'can this person do this?' and answers it." | Yes: OPA, Cedar, OpenFGA all answer yes/no | 6 |

This skill's habits the chosen idea uses, and the subject's reason for each:
- **Native object is text (the file):** yes, the model file appears as the figure in several beats. Subject's reason: the product is literally a text file you edit, and the old page never showed it outside a screenshot. Harder test: the visitor sees the *edit* (lines added and their effect on the answer), which no single code block on the old page shows. Prose, headings and navigation stay in a text face; mono only for the file and the call.
- Left line with dots: no. Dark cut: no (light page; the footer is the only dark ground, as on the old page). Giant word: no. Struck list: no. No pictures: no (real editor screenshot, real language icons, real user logos, real logo).
- Hallmark Spent check: "mono labels" and "one coloured word in a head" are on it. Mono is held to the file only, no mono labels. The old page's coloured rotating word is a Keep item; it is turned into the request's `obj` inside the file rather than a coloured word in the head. "Purple into blue" gradient retired (the old hero's purple wash). "Pale ground with one timid accent": the accent is not timid; it carries a meaning (the edited line) and fills the peak.

Two-frame sketches made for: B and A (C failed the swap test on paper).
Chosen, and what it did with the middle frame: **B**. Sketches in `sketches/` (A-four-sections-*, B-one-model-edited-*). A's middle frame collapsed into a mono label (`[policy_definition]`) over a list of database names, and role manager and filtered loading had no section of the file to live in: the four-section layout is a decoration of the headings. B's middle frame kept working on the dullest content on the old page (the storage list): the adapter list became one edited line in the enforcer call, with the policy lines unchanged and the same answer printed under it. The storage list stopped being a list of names and became the reason to read on.

**The idea: you upgrade authorization by editing a few lines of a model file → the page edits one model down its length, and every edit is marked and answered.**

## 3. The rules

- Shape: the model file's line. Text hangs on the file's left edge and line pitch; the file is the only panel on the page.
- Behaviour: things are edited in place. Added lines appear in the file with a mark in the gutter, and the answer under the file is re-run.
- Limit: Inter (the brand's face) for all prose; JetBrains Mono only for things a machine reads (the file, the call, the answer). No mono labels, no icons drawn for the page, no illustrations, no gradients, no cards, no sliding logo belt, no dark ground except the peak and the footer.
- Signal (colour and its one meaning): Casbin's indigo #443d80 means "edited: this line is new". Buttons stay the brand's indigo (convention; said here so it is not stretched). Answers `true` / `false` are ink, never green or red.
- Voice, with one sentence in it: plain, imperative, names the line and the person. "Add two lines. Alice reads data2 through her role, and your program does not change."
- The one place the rules break: the peak. Indigo, which is otherwise only a gutter mark, becomes the ground (the old hero's ground, moved here), and the real Online Editor runs full width on it: the one picture not a line of text, the one place the edit is the visitor's.

Where the idea reaches:

| Slot | What the idea does there |
|---|---|
| First screen | The ACL model and two policy lines, and `Enforce("alice", "data1", "read")` answered `true`. The headline's rotating word (web apps / clouds / AI gateway) is replaced in place with the gutter-mark underline: the headline is itself being edited. |
| Navigation and its smallest control | One row. The current-page marker and the hover on each link is the same 3px indigo bar as the gutter mark, under the link. Search keeps its Ctrl K key cap. |
| Where-you-are marker (long pages) | Considered a gutter of edit marks down the viewport edge and rejected it (the skill's left-line-with-dots habit). The sticky header stays; the file's own state (unmarked, then marked, then fully marked) tells the reader how far the story has gone. Weakest slot. |
| Section headings | Imperatives naming the edit: "Add roles.", "Move the rules to a database." Inter, calm size. |
| Break between sections | The file hands over: the last state of the file in one section is the first state of the next (motif hand-over); no rules between sections. |
| List or table row | A policy line is the row (`p, alice, data1, read`). The adapter list is set as the values one argument can take; the language list is the one line that differs per language. |
| Buttons and links | Indigo button with the gutter mark's square edge; focus is a 3px indigo outline offset 3px; link hover draws the 3px underline mark. |
| Numbers and data | Star counts per implementation, in mono, dated "as of 10 Dec 2026", beside the language line they belong to. |
| Pictures | One real picture (Online Editor) at true proportions, captioned with what it is answering. Logos and language icons are real files. |
| Quotations and proof | None exist on the True list; proof is the users' marks (34 real files, one tone, calm grid) and OpenSSF Passing, Incubator mark. |
| Footer | Carried whole; the dark footer of the old page kept. The disclaimer line set as the file's last comment in the page's prose face (not mono). |
| Phone layout | One column; the file scrolls sideways inside its panel only if a line is longer than the screen (matcher line wraps with Casbin's own `\` continuation instead). Header one row: logo, Search, menu. |
| Last screen | The file in its final state with every edited line marked, the same request answered, and the install line with Get Started. |

What the visitor is shown:
- The one picture only this subject could have: the real Online Editor screenshot from casbin.apache.org (`online_editor_homepage_preview.png`, 3834x1894): model, policy, role inheritance graph and enforcement results in one view.
- Real views of the thing: the model file and policy lines in type (correct Casbin syntax from the docs) in every story beat; the editor at the peak.
- Proof kept: 35 users' marks (real files), OpenSSF Best Practices Passing, the Apache Incubator mark, GitHub star counts per implementation (dated), the 17 language icons (real files).

## 4. The score

### The story

1. Once your application has to decide, before every read and write, whether this person may do this to that.
2. Every day that decision is four short sections in a model file and a list of policy lines, and one call, `Enforce`, that answers true or false.
3. Until your rules grow roles and attributes, and you add two lines to the file instead of rewriting the program.
4. Because of that the rules can move into the database you already run, and the same file loads unchanged in Go, Java, Node.js, Python, PHP, .NET, Rust and more.
5. Until finally you edit the model yourself in the Online Editor and watch every answer change.
6. Ever since, hundreds of projects run on the same four sections, and your first request is two commands away.

Source sections cut or merged, and why:
- Hero promise and buttons: carried into beat 1, with the file as its figure.
- "Use Apache Casbin with ___" icon row and "Cross-languages" card: merged into beat 5 (the same file across languages).
- "Hybrid access control models" card: merged into beat 2 (the four sections) and beat 3 (roles and attributes).
- "Flexible policy storage" card, "Policy Persistence", "Policy Enforcement at Scale", "Role Manager" bands: merged into beat 4, one edit with its three facts; their stock drawings cut (no fact in them).
- "Try the Online Editor": amplified to the peak.
- "Who's using": carried as proof after the peak.
- Logo belt in the hero: cut from the first screen, replaced by the full wall at beat 8 (the belt is a duplicate of the wall and is the category uniform).

Reference blocks: the language list is carried in the idea's shape (one line per language, the only line that differs); the adapter list is compressed into the one argument it fills; the user wall is carried, compressed into one calm grid after the peak; the feature-by-language table stays in the docs (linked).

### Beats

| # | Sentence | Job | The idea here (motif state) | Figure | Emptiness | Ground | Density | View | Height | Hand-over |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | promise | introduced: the headline word is edited in place; the file is ACL, no line marked yet | the model file with its answer `true` | large field above and right of the headline (study decides) | light | open | medium | 1 | the file's four sections step down into beat 2 |
| 2 | 2 | orient | at rest: the same file, each section given its plain-English sentence; the limit (no authentication) said once | the file, close, with four sentences beside it | right third below | light (pale) | open | close | 1 | the file's last line `p, alice, data1, read` begins beat 3 |
| 3 | 3 | show | first edit: three lines marked in indigo; the program shown unchanged beside it | the diff: file with marks + `Enforce` answer for alice via role | left below heading | light | medium | close | 1.1 | the enforcer call at the bottom reappears at the top of beat 4 |
| 4 | 4a | show | second edit: one argument marked; adapter names as the values it can take; role sources; filtered loading | the one edited line, large | around the line | light | dense | close | 1.2 | the call line continues across into beat 5 |
| 5 | 4b | compare (TURN) | the file held still; only the loading line differs, read across languages; marks absent on the file | a row of language lines with real icons | above, a band of air | pale | medium | wide | 1 | silent sentence |
| 6 | 5 (lead) | pause (SILENT) | one sentence: "Every edit above, you can make yourself." | the sentence | all around | light | silent | wide | 0.6 | the sentence sits right above the indigo edge |
| 7 | 5 | peak | broken: indigo is the ground; the real editor full width | Online Editor screenshot | above and below the picture inside the indigo | indigo (picture) | dense | wide | 1.3 | hard cut in and out (the one added ground change) |
| 8 | 6a | prove | marks at rest: logos in one tone | the wall of 34 marks | margins | light | dense, calm | wide | 1 | the sentence "Hundreds of projects..." then the final file |
| 9 | 6b | return | resolved: every line edited down the page is marked; the same request answered | the final file + answer | same place as beat 1 | light | open | medium | 1 | footer |

Turn is beat: 5. Kind of turn: direction — the page that read down the file reads across it; the column of edits becomes a row of languages, and for the first time nothing in the file changes.
Peak is beat: 7. Kind of peak: the one thing the visitor can work (shown as the real editor, linked to the live one) and the one picture at full width.
Silent beat: 6.
First frame and last frame, as a pair, at the same weight: First: "Open-source authorization for web apps" + the ACL file, unmarked, answer `true`. Last: "Six lines later, your program still has one call in it." + the final file with every edited line marked, the same `Enforce` answered `true`, Get Started and the install line, at the same type size and the same share of screen.

### Space

First-screen studies made (three arrangements), and the one chosen: `studies/study1-3` (+ squints, `studies/studies-compare.png`). 1: headline top left, file lower right running to the fold, quiet field upper right (quiet rectangle 0.29, consolidation 0.37, 4 masses). 2: file left, headline right (0.22 / 0.27; the file's left margin and the space under the text are two separate quiet areas). 3: headline and sub on one line, file under the headline, buttons bottom right (0.30 / 0.35 but 6 masses: buttons orphaned far from the text). **Chosen: 1**, with the headline cut from 76 to 60px so that the file, not the slogan, is the heaviest mass, and the file raised so the answer `→ true` stays above the fold.
Grid: 12 columns in 1200px, margin 120px. Three verticals: x=120 (headline, prose, headings), x=560 (the file's left edge, used by every file on the page), x=1320 (right edge).
Distance tiers: 8 inside a unit (label to value, line to its answer) / 32 between units / 192 between sections (24x).
Type stance: calm headline. Inter 60 (h1) and 40 (section heads), 17 body, 14 small; JetBrains Mono 16 in files. Four sizes.
First screen: figure = the model file with its answer; emptiness = the field above the file to the right of the headline, about a quarter of the screen, reaching the right edge; order of seeing: file (1), headline (2), the answer `true` and Get Started (3).

### What the visitor is shown (one hand)

The one picture only this subject could have: the real Online Editor screenshot (`assets/online_editor_homepage_preview.png`), at the peak, true proportions.
Real views of the thing itself, and where each sits: the model file and policy in type at beats 1, 2, 3, 4, 9 (a drawing in type of the real syntax, which is what the product is); the editor at beat 7.
Proof marks kept: 34 users' logos (real files), 17 language icons (real files), OpenSSF Passing (as text, as on the old page), Apache Incubator logo (real file), star counts.
Medium and line: everything made for the page is type: the file in JetBrains Mono on a pale panel, marks as 3px indigo bars. No generated pictures: the material (the file and the real editor) serves the idea better than any made picture. Declining to generate is recorded.
Palette: white ground, ink #1b1930, muted #5b5873, pale panel #f6f5fa, indigo #443d80 (signal), footer dark #1b1930.
Crop and frame: the screenshot uncropped, flat, no tilt, no glow; logos in one tone (greyscale at 60% ink) at even visual weight.
Never in them: gradients, drawn icons, illustrations, faces.

## 5. Build

Rough pass (whole page, real headings, blocks at true size): `studies/rough-*`. The strip showed frames 1 to 4 as the same frame four times: heading on the left, pale panel on the right. Frames 2 to 4 were swappable. Moved: beat 2 became a close view with the file on the left and the four sections' notes on the right, set against the lines they explain; beat 4 became a change of scale, the setup diff set full width at 21px with the storage names in a dense block under it; beat 5 kept its pale ground and six columns. Beats 1, 3 and 9 keep the rule's composition (prose left, file right) so that it reads as the rule. Two dead gaps in the rough (after beat 4, inside beat 5) were closed by tightening the approach to the pale band.

Builder: Hallmark 2.0.0, custom route (`direction.md`, scaffold `theme.mjs scaffold --custom` run in scratch; its `base.css` copied into `after4/`; tokens written into `style.css` with the stamp, critique line and waivers in its first lines). Its Spent list was read before the rules were fixed (step 2). Lint run twice.

Run 1: 4 FAIL, 23 REFLEX, 12 WARN (3 waivers rejected as malformed). Fixed: skip link with no visible focus (26a), the headline painted under the negative-margin column (73, a real collision: the opening and ending were restructured so the heading sits in the left column), a literal OKLCH outside tokens (48), button height 54px (39b), seventeen off-scale spacings (24b), no :active state (26b), missing meta description.
Run 2: 1 FAIL, 1 REFLEX, 7 WARN, 5 WAIVED, 4 DISMISSED.

| Builder finding | Why the subject wins |
|---|---|
| FAIL 58: 186 words on one screen (the footer) | The ASF incubation disclaimer, copyright and trademark text are legal text, verbatim and visible. Reported, not fixed. |
| REFLEX 1: Inter as display | Inter is the face casbin.apache.org sets. Brand inherited (Keep). Waived. |
| REFLEX 38iii: accented word in a heading | The old hero's rotating word is a Keep item; here it is the one edited word, marked with the signal's underline, once. Waived. |
| REFLEX 77: thin silent section | It is the score's silent beat. Waived. |
| REFLEX 49b: "Cloud Native (Kubernetes, Istio, Envoy, KubeSphere)" wraps at 320 | The owner's own label for the icon. Waived. |
| REFLEX 72: code lines crowd their box | Lines of a code file on the file's own pitch; the panel is padded, the line spans are not boxes. Dismissal did not register with the lint; still reported. |
| WARN 59: 10 sections | The score has nine beats plus the footer. Kept. |
| WARN 42: four-column footer | The live site's footer carried (Keep). |
| WARN F4: two filled buttons | The second is on the indigo peak, inverted; it is the peak's one action. Kept. |
| WARN F15: two container widths, four column gaps | Header and peak run wider (1376) than the text measure (1200) on purpose; the gaps are the three distance tiers plus the language grid. Not changed. |
| WARN F1: straight quotes | They are in code. Dismissed. |
| Gate 19 "Get started" as a stock action | Did not fire; would have been overridden: it is the owner's own label. |

## 6. Look again

| Run | What the squint showed | What the strip showed | What changed |
|---|---|---|---|
| 1 | Headline the heaviest mass; file faint; quiet field upper right (0.22 / 0.28) | 9.4 screens, moves at 5 (pale), 7 (indigo), footer; frames 1, 3, 9 a deliberate trio. Headline wrapped into the file at the ending. Logos in grey read as grey squares. JetBrains Mono ligatures turned `==` into one long bar: the code no longer looked like Casbin's. | Ligatures off for all machine text; narrow variants of the three long code lines with Casbin's own `\` continuation for the phone (they had first leaked onto desktop: fixed); language lines broken by hand at `=` and `,`; logos back in their own colours as on the live page; answers set with an arrow. |
| 2 (after lint fixes) | Headline in its own column; it wrapped "authorizatio-n" at 360px | same | Left column widened to 440, headline 58px. |
| 3 | Headline and file a pair; headline still slightly heavier in the squint. Quiet field upper right, one shape (0.22 / 0.27). Phone header 61px one row, no overflow. | Turn (5, pale, read across) and peak (7, indigo, real editor) findable without reading. First and last frames a pair at the same size. Density range 0.16. Worst frame for left edges: 4 and 5 (8): the storage list in three columns beside two facts, and the six language columns. | File panel one step darker so the file gains weight. Left edges in frames 4 and 5 left as they are: the six columns are true peers, and the storage names are one list. |

Code checked: the ACL and RBAC model and policy on the page were loaded in PyCasbin (scratch venv) and the four answers shown were run: alice/data1/read true, alice/data2/read false (ACL), alice/data2/read true and bob/data2/write true (RBAC); the `\` continuation form parses. The MySQL adapter line is from the docs and was not run.

Self-check, read cold (not evidence, see step 7): Q2 reach: frames 1, 2, 3, 4, 9 carry the file and its marks; 5 carries it by holding the file still; 6 and 8 could be anyone's; 7 is the product itself. Q3 figure: frame 1 headline and file nearly level (the weak point); 3, 4, 7, 8 one dominant thing each. Q6 tempo: moves at 5 and 7; frames 1, 3, 9 are kin by design but 2 and 3 are close enough that a reader may feel a repeat. Q7 ending: last frame matches the first in composition and size, and the file now carries five marks.

## 7. Fresh eyes

| Round | Their word | Three changes | Thing to protect | What I did |
|---|---|---|---|---|
| 1 | composed (overall 7; old vs new: much better) | 1. Merge frames 1 and 2: top-align the hero file, put the section notes in its margin, shrink frame 2 to the `false` call and the limit sentence. 2. Ending shows only the five changed lines over the one unchanged Enforce call. 3. Fold the silent sentence into the indigo band on the same edges as the screenshot; drop or optically size unreadable logos. | the running diff: the same file gaining + lines, one Enforce line and one plain sentence under each block | All three taken (see Revision). Packet for a second critic: `critique-r2/`. |

## 8. Finish and summary

True: every fact on the page is on the True list. Star counts and the date read are on the page (beat 5 and footer). Code and answers were run (above). No drawing passes for a screenshot; the one screenshot is the live site's own. No logo redrawn. No generated pictures. One sentence of mine summarises the docs ("Every implementation aims at the same API and behaviour; a few features are not in every language yet"): it softens the home page's "All implementations share the same API and behavior" toward the docs' own caveat. "Casbin does not check passwords or keep your user list" paraphrases the docs' "What Casbin Does Not Do".
Kept: every first-screen link and control of the old page is reachable from the new first screen (Docs, Download, Plugins, Authorization Models, GUI Policy Editor, Blog, ASF, Help, English, GitHub, Discord, Search, news, Get Started, Try Online Editor, OpenSSF). Lost: the theme toggle (named in Keep); the language switcher is a plain "English" link, not the 19-language menu (the menu would only point at the live site's language paths; not built). The Docs and ASF dropdown menus are flattened to single links. The hero logo belt is replaced by the full wall below. Legal text whole.
Readable: body text ink on near-white and muted #5b5873 on pale pass 4.5:1 by construction (muted measures 6.7:1 on the paper and 5.7:1 on the file panel; white on indigo 9.4:1); focus ring 3px indigo, inverted on the peak and footer; reduced motion stops the word rotation and leaves "web apps"; phone header one row 61px with a Menu (details/summary, works without script); no sideways overflow at 390.
Whole: renders from its own folder; fonts from Google Fonts (Inter, JetBrains Mono) and the capture shows them loaded; no notes to self on the page.

The idea in one sentence: you upgrade authorization by editing a few lines of a model file, so the page edits one model down its length, and every edit is marked in Casbin's indigo and answered by the same `Enforce` call.
Kept, cut or merged, and why: see Keep and "Source sections cut or merged". The three stock-drawing bands and three icon cards were merged into the edit beats (their facts kept, their drawings had none); the hero logo belt was cut as a duplicate of the wall.
What fresh eyes said, and what changed: round 1, composed, overall 7, much better than the old page; three changes taken (opening merged with the model's explanation, ending reduced to the changed lines, silent sentence folded into the editor band and logos optically sized, r/SpaceX dropped as unreadable). See Revision 1. A second critic has not yet seen the revision.
Made pictures and their prompts: none. The real Online Editor capture and the real file carry the page.
Not checked, placeholders, and what I am unsure of: the MySQL adapter line was not run; links to live-site paths were taken from the captured page and not each opened; contrast measured by construction and lint, not with a separate checker; keyboard path not walked by hand; screen-reader reading of the rotating word not tested (a visually hidden full phrase is provided). Unsure: the first screen's figure is a pair (headline and file) rather than one thing; frames 2 and 3 may read as a repeat; the logos keep their own uneven weights and colours, so the wall is busy.

## Revision 1 (after fresh eyes round 1)

Draft captures, HTML and CSS kept in `design-soul-4/draft/`. Review at `critique/round-1.md`.

Score changes first: beats 1 and 2 merged into one opening (the four section notes now sit in the file's right margin, beside their own headers; the old beat 2 is reduced to the `false` call, its sentence, and the limit sentence, directly under the hero file). The silent beat (6) is merged into the peak: its sentence is now the indigo band's heading, on the same 1200px edges as the screenshot and caption. The ending no longer reprints the model: it shows only the lines this page added or changed (three in model.conf, two in policy.csv) over the unchanged `e.Enforce("alice", "data2", "read") → true` and "The one call your program makes, unchanged since the first line." The model is now printed in full twice (opening, roles), not four times. Page: 9.7 → 7.6 screens, 9 → 8 sections. All splits now share one grid (440px prose, 80px gap, file from x=640), so files hang from one line across the page.

What changed, in the order the critic gave:
1. First screen: file top-aligned with the news line; the dead top-right rectangle is gone. Notes in the file's margin (desktop) or under each header (phone). The `false` answer follows under the hero.
2. Ending: changed lines only, over the one call.
3. Peak: sentence inside the band; band container cut from 1376 to 1200 so heading, screenshot and caption share the page's edges. Logos: transparent and white margins trimmed from each real file into `after4/assets/users/trim/` (the Sphereon, AWS and NVIDIA SVGs were rasterised unchanged in Chromium and trimmed the same way); each set to a common optical area (height = 50 / sqrt(aspect), width capped at 150). No mark redrawn or recoloured. **Dropped: r/SpaceX**, a light-grey wordmark (mean colour 226,226,226) that cannot be read on the page's near-white ground; the live page shows it on its purple belt. 33 logos remain.

Declined, in writing:
- "Go is not the peer of five ports" (rank the language row): declined. The six are implementations of the same file, which is the beat's point; their star counts already show the difference, and calling one "the original" would need a fact I have not checked.
- "The pale band behind frame 5 does what distance could": declined. It is the turn's change of register (the page reads across); the ground changes are 4, within the reference range.
- "The answer lines sit outside the box at the code's indent": kept. The answer is set on the code's own left edge by rule (it is the next line the program prints); moving it to the box edge adds a left edge.
- Remark that the footer's "Unofficial design concept" line is a maker's note: the line is required by the brief and stays.
- The critic's note that the old page's brand colour field and the logo belt on the first screen would be missed: the indigo field is kept at the peak; the belt stays replaced by the wall (recorded in Keep). Not changed.

Truth: no model, policy or answer was changed in meaning. The four answers were run again in PyCasbin after the revision (alice/data1/read true, alice/data2/read false on the ACL model; alice/data2/read true and bob/data2/write true on the RBAC model). The ending's lines are copied from the RBAC model that was run.

Look again, revision: 7.6 screens; quiet rectangle 0.22 → 0.15 and consolidation 0.28 → 0.21 (the top-right field was the critic's dead rectangle; the quiet is now under the hero's actions, below the badge, and reads as the left column's end, not a planned field: the first screen is now fuller and less composed by the numbers). Density range 0.16 → 0.21. No dead gaps (was one). Ground changes 4. Worst left edges: frame 3 (8, the storage block and the language columns). Phone header 61px, no overflow.

Lint, revision run (third run overall): 1 FAIL (58 words on the legal footer screen, verbatim, kept), 2 REFLEX (59: the 48px gap between the hero and its `false` answer, dismissed as one opening; 72 code lines, kept), 6 WARN, 5 WAIVED, 4 DISMISSED. After that run, dead CSS for the removed silent section was deleted and the waiver comments reworded; the lint was not run again for that.

Fresh eyes: round 1 run (composed, 7). Round 2 packet ready at `design-soul-4/critique-r2/` (revised captures, before/, fresh-eyes.md, what-it-is.txt; no round-1 review in it).
