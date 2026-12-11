# Positioning

## Positioning Canvas (obviously-awesome)
1. Competitive alternatives (what devs do without SQLite): hand-rolled files (JSON, CSV, custom binary via fopen()); key-value stores; running a client/server database (PostgreSQL/MySQL) for local data. Owner's own words: "SQLite does not compete with client/server databases. SQLite competes with fopen()."
2. Unique attributes (only-we, all published on sqlite.org): whole database in one cross-platform file; library < 1 MB (590-750 KB typical at -Os); serverless, zero-config; 100% branch / MC/DC test coverage with 590x as much test code as library code; public domain; support planned to 2050 with backward-compatible format; US Library of Congress recommended storage format.
3. Value themes: (a) No ops: nothing to install, run or configure. (b) Your data survives: ACID through crashes and power loss, proven by tests. (c) It lasts: file you write today opens in 2050.
4. Best-fit customers: developers building apps, devices, tools and sites where data lives next to the code — mobile, desktop, embedded/IoT, low-to-medium-traffic websites, data analysis. Negative fit: many concurrent writers across a network, very large datasets (owner's own checklist).
5. Category: embedded SQL database engine — framed against fopen(), not against Oracle.
6. Positioning statement: **For developers who need to keep data inside their application or device, SQLite is a complete SQL database in one ordinary file — no server, nothing to configure, tested more heavily than almost any software and supported through 2050.**

## Brand Script (StoryBrand)
- Hero: a developer who wants their app's data stored safely without running anything.
- Problem: external — need structured, queryable storage; internal — worry that a home-made file format corrupts on crash or power loss; philosophical — storing data shouldn't require running a server. Villain: the hand-rolled file format.
- Guide: empathy — "Think of SQLite not as a replacement for Oracle but as a replacement for fopen()"; authority — in every Android and iPhone, every major browser; 590x test code; 100% branch coverage.
- Plan (process): 1. Download (or use the copy your platform already has). 2. Open a file: `sqlite3 app.db`. 3. Write SQL. Agreement plan: public domain; support planned through 2050; file format stays backward compatible.
- Direct CTA: Download 3.55.0. Transitional CTA: "Is SQLite right for my project?"
- Failure: a corrupted save file after a crash; a database server to babysit for data that never needed one.
- Success: one file you can copy, email, back up and still open decades from now.

## One-Liner
"A complete SQL database in one ordinary file." Long form: "SQLite helps developers who need to store data in their app keep it in a single, crash-safe file — no server, no setup — so they can ship and forget about storage."

## Key Messages
| Surface | Message | SUCCESs (S/U/C/C/E/S, 1-10) | Concrete rewrite | Status |
|---|---|---|---|---|
| Hero H1 | Small. Fast. Reliable. Choose any three. | 9/7/4/4/6/2 = 32 | Kept (owner's equity); concreteness supplied by subhead | built |
| Hero sub | "A complete SQL database in one ordinary file." | 9/6/9/6/4/2 = 36 | was "C-language library that implements a small, fast, self-contained..." (9/2/3/5/1/1 = 21) | built |
| Proof | "590x more test code than library code" | 8/9/9/9/5/3 = 43 | was "100% branch test coverage" (abstract) | built — Commander's Intent stat |
| Reach | "In every Android, iPhone, Mac, Windows 10/11 and major browser" | 8/6/9/9/5/3 = 40 | was "most used database engine in the world" | built — Sinatra test |
| Longevity | "The file you save today opens in 2050." | 9/7/8/7/7/4 = 42 | was "Long-term support" | built |
- Commander's Intent: **Your database is just a file — and the code that writes it is one of the most tested pieces of software in the world.**
