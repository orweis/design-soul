# Plan: Okta home page as a register

Builder: Hallmark 2.0.0, custom route (stage 4 of Design Soul was its "go wide" step; not sketched again). Files: `after/index.html`, `after/assets/site.css` (stamp first), `assets/tokens.css`, `assets/base.css` (scaffold, moved into assets as the brief asks).

## Storyboard

| # | Question the reader has now | Answer | Evidence shown | Form | Volume | Leaves open |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | Where am I, how do I get in? | Okta; Login, Free trial, Contact us | wordmark, nav as found, masterclass announcement | navy bar, one linked announcement | quiet | |
| 1 | What is this, now? | Okta brings agents out of the shadows | Okta's own AI-agents product render inside the blue block, with its register entry | serif head left; blue block right holding the picture and one ruled entry | loud | which identity is mine? |
| 2 | Which part is for me? | Agents, workforce or customers | the three doors as found, each with its link | full-width register: three ruled rows, kind in the serif at title size, fact, link | medium | who else is in this? |
| 3 | Is Okta alone in this? | No: a cross-industry coalition | Blueprint Alliance line and link | statement band on Okta blue | loud | who uses it? |
| 4 | Who uses it? | Fortune 100s, governments, global brands | six real logos; McLaren photograph and its 100% figure | logo register (one line, six marks) then the photograph large with its entry beside it | loud (picture) | does anyone independent agree? |
| 5 | Does anyone independent agree? | Gartner and Forrester | Leader in 2026 MQ for CIAM; 211% ROI | two entries side by side, 211% set large (the one exception) | medium | what is Okta thinking? |
| 6 | What do they say about AI now? | three posts | post titles and their real tags | ruled list, tag as the entry name | quiet | how do I start? |
| 7 | How do I start? | trial, webinars, an expert | the three ways as found | three columns opened by a 2px rule each, the way in as a verb | medium, ends on the idea (entries) | |
| 8 | Anything else? | contact line, links, legal, picture sources | footer as found | navy footer; the picture-source line is the last register entry | quiet | |

Ending: the close is the register again (three entries), not a sign-up band. The last thing in the footer is an entry that says where each picture on the page came from: the idea reaches the ordinary place.

## Copy (owner's words unless listed as changed)

- Announcement: "Masterclass: Govern all identities at scale" / link "Watch now".
- H1: "Bring agents out of the shadows" (6 words).
- Lede: "Okta helps you shut down rogue AI and protect every identity." (changed, 11 words; Hallmark's 12-word lede).
- Actions: "Dive deeper" (/solutions/secure-ai/), "Contact sales" (/contact-sales/).
- Hero entry: name "Okta for AI agents", fact "The AI agents list and an agent's connected apps, from the product.", link "Explore Okta for AI agents".
- §2 head: "What are you securing?" (Okta's pricing-page question). Rows: "Agentic identity / Secure the agentic enterprise. / Explore Okta for AI agents"; "Workforce identity / Your workforce, human and non-human. / Explore Okta Workforce Identity"; "Customer identity / Protect your customer experience. / Explore Okta Customer Identity". Line under head: "Flexible product solutions built for your agents, audience, or scale."
- §3: "No one can secure the agentic future alone" / "Okta has joined a cross-industry coalition to help organizations secure AI and govern the agentic stack." / "Discover the framework".
- §4 head: "Fortune 100s, governments and global brands" / link "Explore customer stories". Entry: "McLaren Racing / 100% growth in number of partner users being onboarded / See full story".
- §5 head: "Standardize on a proven industry leader". Gartner entry verbatim; Forrester entry: "211%" large, "ROI that Okta Identity Governance can result in, in a new Forrester study." Hmm: keep verbatim instead: "New Forrester study reveals: Okta Identity Governance can result in 211% ROI." with 211% repeated large above it. Decision: figure large + verbatim sentence.
- §6 head: "Inside the minds of identity leaders" (changed). Entries: Blueprint Alliance / A shared blueprint for securing AI; Agent SSO / Strengthen security & simplify access for AI agents & humans; Okta secures AI / Stop shadow AI, eliminate credential sprawl, & protect every identity (comma added).
- §7 head: "Ready to secure your next big move?" Entries verbatim: Start a free trial / Try our 30-day free trial to explore some product capabilities in your own time.; Expert webinars / Stay up to date on the latest identity and security innovations.; Talk to an expert / Submit a contact form to get connected with our team of experts.
- Footer: "To connect with a product expert today, email us or call +1-800-425-1267." Columns "Starting with Okta" and "Help & Support" verbatim; legal row verbatim; locale "United States"; picture-source entry (changed from the Midjourney disclosure).

Welcome, wait, recovery: welcome is the H1. Wait: none (no async on the page). Recovery: the 404 line on the intent card, for the owner's 404 page (not built: out of scope).

## Assets

| Asset | Source | Use |
| --- | --- | --- |
| `okta-logo.svg` | okta.com header | nav and footer, white on navy, as captured |
| `okta-ai-agents-product.jpg` | okta.com home asset `desktop-homepage-03-platforms-agentic` | hero picture; Okta's marketing render of its product (not our screenshot) |
| `mclaren-story.jpg` | okta.com `okta-stories-mclaren` | §4 photograph |
| six logos (`mclaren.png`, `pga-logo-color-resized.png`, `hitachi.png`, `logo-booking.png`, `mars-logo.png`, `fedex.png`) | okta.com home | §4 logo line |
| Generated images | none | |

Links: all hrefs as found in the home page HTML. Two uncertain: the "Agent SSO" post link (nearest href in source was `/products/single-sign-on-workforce-identity/`) and the "Okta secures AI" post (used `/solutions/secure-ai/`). Listed for the owner.

## Dropped from the current page (with reason)
- The three-slide hero carousel (Product innovation and Oktane 2026 slides): their content was not captured beyond tab names; autoplay carousels fail the reduced-motion and focus rules. The lead slide stays.
- The Midjourney hero scene and the sparkle art: the refusal.
- The blog topic tabs (AI & Innovation, Identity Security, Product Releases, Industry Insights, Company News): only the first panel was captured; a link to the blog replaces the tabs.
- The social icons (YouTube, X, LinkedIn): kept as text links.
- The utility bar's search and locale selector are kept as links (no script).

## States and ordinary places
Hover: one colour step on links and buttons. Focus: 2px ring in a lighter Okta blue on navy and on the blue block, Okta blue on paper. Missing image: alt text names the picture; the blue block keeps its entry. Reduced motion: nothing moves. Ordinary places for the idea: §7's three entries and the footer picture-source entry (chosen in advance). Favicon: Okta's own, unchanged (not shipped in the concept). Share card: not built.

## Motion
None authored.
