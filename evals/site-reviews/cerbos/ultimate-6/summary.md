# Summary: Cerbos home page, round 6 (ultimate-design)

Status: **draft, critique packet ready** (packet in `ultimate-6/critique/`). Not yet reviewed or revised.

**Idea.** Cerbos says no until a policy says yes, so the page is one decision grid that a real policy answers as you read.

**Signature object.** The decision grid for expense report EXP-2291 (owner maria). Rows: maria (owner), dev (manager), priya (auditor) and agent-7 (an AI agent acting for maria). Columns: view, approve, export and delete. The mascot shield sits in the corner cell.
- Opening (first screen): 16 cells, all deny. "Policies loaded: none".
- Middle: the grid appears several times. As file paths and "?" (scattered if-statements). As an inherited agent row. Answered by the YAML file, with each allow tagged by its rule. As one decision's path through PEP, PDP, Synapse and Hub. As decision-log rows. As plans in a row of cells.
- Decisive (peak, on yellow ground, the one rule-break): one added EFFECT_DENY rule revokes agent-7's whole row. A working CSS-only switch removes the rule again; it works with scripting off.
- Answered (ending): the same grid at the same size, answered. A fifth row, "you", holds Book a demo and "Or try Cerbos free".

Every grid state was run against cerbos 0.58.0 locally, in three states: no policy, the base policy, and the base policy plus the revoke rule.

**One action.** Book a demo (/workshop). The old first screen had 11 exits. Try Cerbos stays in the nav and as a text link. The nav's "Book a call" went to the same page, so it was merged into Book a demo.

**Objections and proof.**
- Effort / why change: the scattered grid (labelled Example), one SDK call, and Karen Kim's "five-minute job" quote.
- Timing: Cerbos's own AI-agent problem lines, plus an inherited-row example.
- Effort / fit: the real policy file, the quickstart docker command and a quickstart link.
- Latency / trust: under 1 ms, open source, stateless, and runs in your environment. Steve High (Complex) quote, plus the integrations named in one line.
- Compliance: an example decision log, nine real badge files, and Rob Crowe's quote with his portrait.
- Price: the published plans, and 4G Capital's $264k a year.

**Kept.**
- The logo with its Christmas hat (live file) and the mascot shield, now larger, at the opening, peak and ending.
- Yellow, Poppins and Fira Code. The headline, verbatim.
- The ebook banner with its emoji, and GitHub 4.7k.
- The nav and Try Cerbos.
- Customer logos and badges (real files).
- Rob Crowe's portrait, six quotes, the awards (as text), and the use-case and team links.
- The footer index, "What is Cerbos?" and the legal links.

**Cut, merged or moved.**
- The triple-duplicated quote carousel became three quotes below the ending.
- The generic-engine comparison table was compressed to a list below the ending.
- The architecture cards became the path section.
- The team cards and the Security/Engineering/IAM tabs became "For your team" links.
- The integrations logo wall became one sentence.
- The award images became one line of text.

**Pictures.** None were generated. The real files used are the logo, mascot shield, customer logos, badges and portrait. Grids are drawn in HTML from real decisions.

**Derived figures.** None.

**Skills used.**
- Design Soul: material, idea, score, space, look.js.
- cro-methodology: Quick Diagnostic.
- obviously-awesome: Step 1.
- storybrand-messaging: 2.
- made-to-stick: 3 and 4.
- top-design: Design Process 1 and 2.
- Hallmark: floor and lint, run twice.

**Overrides.**
- Hallmark 30a (banner emoji), 54 (the brand's eyebrow) and 58 (word budget on the owner's quotes and reference tail) are left failing, because brand assets win. Hallmark rejects waivers on these gates, so they stay open findings.
- Hallmark 7b (pure white): the brand's white ground is kept.

**Critic.** Pending.

**Not checked.**
- The JS SDK snippet (checkResource / isAllowed) was not executed. It follows the docs' field names.
- Fira Code may not have loaded in the captures.
- No screen-reader pass.
- 1920 wide was not looked at by eye.
- The star count is the home page's 4.7k, not checked against the GitHub API.
