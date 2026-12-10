# Soul statement and position: Apache Casbin (round 2, inferred, unofficial concept)

Tiers: 2 subject, 3 cohort, 5 prior. The statement is round 1's (`../design-soul/soul.md`), reread against the captures and kept where it held. Changed lines are marked **(r2)**.

| Line | Statement | Tier · conf. |
| --- | --- | --- |
| Who, when | A backend developer adding permissions to an app in Go, Java, Node.js, Python, PHP, .NET, Rust or another of the listed languages, about to hand-write role checks, reaching the home page from search or GitHub before the docs. | 2 · inferred-high |
| The job | Decide who may do what, and be able to change that rule later without rewriting the code that asks. | 2 · inferred-high |
| The belief | The access-control model belongs in a configuration file: "Changing how authorization works in your project is a matter of editing a configuration file" (How It Works). As a belief rivals do not act on: hypothesis. | 2 observed · as belief inferred-low |
| The tension **(r2)** | One small file, read the same way by every language: Go, Java, Node.js, PHP, Python, .NET, C++, Rust and Lua all open it with one line pointing at `path/to/model.conf` and `path/to/policy.csv` (Get Started). | 2 · observed |
| The one detail | A complete ACL model is four bracketed sections and four lines; RBAC is the same file with one more section, `[role_definition]` / `g = _, _`, and `g(r.sub, p.sub)` in the matcher. | 2 · observed (How It Works, Model Syntax) |
| Only-ness | "The only authorization library whose model is a four-section CONF file that every language implementation reads unchanged." OPA (Rego), OpenFGA (DSL, one relationship model), Cerbos (YAML policies), Permit (service), Keycloak, Okta: false for each. Holds. | 2+3 · inferred-high |
| The refusal **(r2)** | No pale page, no split, no clip art, no allow/deny card as the hero. Missed by: visitors who want the answer "does it work?" first (they get the editor capture one scroll down). | self |
| Feeling, in order **(r2)** | 5 s: a violet night with a structure in it, and the name. 30 s: "the structure is the model file; switch to RBAC and it grows a floor; my language reads it in one line." Carry away: the four bracketed names and the colour. | 5 · hypothesis |
| Voice | Plain (never cute), exact (never pedantic), keen (never salesy). Welcome: the site's own "Open-source authorization for applications". Error line: from the docs' Delphi example, "Alice is sad", used on the 404 with the real explanation beside it. | 2 · inferred-high |
| Equity | Violet `#443d80` and the plexus night (amplify), the rotating word and wavy underline (amplify), the gopher mark (carry), lockup, nav with search, theme toggle and 17-locale menu, two actions, news pill, OpenSSF badge, logos, language marks, star counts, ASF text. Proxy, not measured. | 2 · observed |
| Absent proof | Adopter quotes, download counts, benchmark figures, why adopters chose it. | — |
| Life | Years; revised a few times a year. | 5 · inferred-low |

## Three inferences the direction depends on
1. **The violet night is recognised.** Overturned if returning users identify the site by something else (the docs sidebar, the logo only). Then the violet stays as brand colour but the plexus image can go.
2. **A developer reads the four section names as a structure, not as noise.** Overturned if the blind reader calls the hero decoration or cannot say what the product is. Then the file shrinks to its lines and the headline carries the read.
3. **"Every language opens the same file" matters more to the evaluator than the logo wall.** Overturned if the owner says adoption comes from who uses it; then the logos move up to the second screen.

## Position (r2)
1. **Codes kept.** Full nav including search (Ctrl K), theme toggle and the language menu; two actions (Get Started, Try Online Editor); news pill; OpenSSF badge; adopter logos; footer and ASF text verbatim.
2. **The code broken.** The category's model-file-in-a-panel and headline-left-panel-right (round 1, and five siblings). Replaced by the model file as the architecture of the first screen, in the subject's own violet night.
3. **The claim.** The site's own: "Open-source authorization for applications / clouds / web apps / AI gateway / MCP" and "You can change or upgrade your authorization mechanism by modifying the configuration file."
4. **The demonstration.** Switch ACL to RBAC: the building gains `[role_definition]`. Lower: nine languages, one line each, all pointing at the same `model.conf`. Lower again: the editor capture with true and false.
5. **The device.** The bracketed section head as a storey: a band the width of the frame, the bracket set large, its line beneath. Small, it heads each section of the page. The 404 uses only real text (see plan); no invented section names. Monochrome-safe, type only.

## Zeitgeist verdicts (slow currents only)
| Current | Verdict | Shows in |
| --- | --- | --- |
| Real product in the hero | ride, staged as structure not a card | the storeys |
| Generated atmospheric gradients | refuse the generic orb; ride the subject's own plexus | hero image extends `/img/background.png` |
| Split hero on a light ground | refuse | full-bleed violet, type and file in one frame |
| Mono as brand voice | ride only where it is code | the CONF lines and enforcer calls; heads in the sans |
| AI-agent headline | carry as the site does: one of the five rotating words ("AI gateway", "MCP"), no more | the rotating word |
