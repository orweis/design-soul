#!/usr/bin/env python3
"""Deal starting constraints for the direction round, and keep a ledger.

  deal.py deal --seed "<subject name>" [--ledger PATH] [--n 3]
  deal.py log  --ledger PATH --entry '<json>'
  deal.py show --ledger PATH

`deal` gives sketcher A the subject's own material and each other sketcher a different source family, hero move, ground and
density, steering away from combinations the ledger shows were used recently.
The deal is a place to start from. A sketcher may leave it when the subject's
material refuses it, and says so.

`log` records what the finished piece actually used, so later runs differ.
Entry fields: subject, world, source, hero, ground, accent, display, body,
device, broke.
"""
import argparse, hashlib, json, os, random, sys

SOURCES = [
    "the subject's own documents, tools and vocabulary",
    "the nearest physical practice to what the product does",
    "printed matter: ledgers, timetables, manuals, catalogues, newspapers",
    "wayfinding and architecture: signs, plans, thresholds",
    "scientific and technical record: field notes, diagrams, instruments",
    "stage and screen: scripts, call sheets, title cards",
    "craft and workshop: benches, jigs, materials, marks of making",
    "maps and charts: legends, routes, borders, soundings",
    "games and sport: boards, scorecards, rules",
    "trade and street: receipts, tickets, shopfronts, packaging",
    "correspondence: letters, forms, stamps, registers",
    "nature study: specimens, seasons, growth, weather",
]
HEROES = ["demonstrate", "invite", "show", "state", "index", "stage the world"]
GROUNDS = ["light neutral", "dark", "a full colour field", "tinted paper", "white with one saturated block"]
DENSITY = ["packed and exact", "open with one large mass", "columnar, like a document"]
TYPE = ["one sans family with wide range", "serif-led with a plain sans for work",
        "a condensed or display grotesque over a quiet text face", "a slab or typewriter-adjacent text face used honestly",
        "one humanist family, no display face"]

def load(path):
    if path and os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return []

def deal(a):
    ledger = load(a.ledger)[-12:]
    used = {k: [e.get(k, "") for e in ledger] for k in ("source", "hero", "ground")}
    rnd = random.Random(int(hashlib.sha256((a.seed + str(len(ledger))).encode()).hexdigest(), 16))
    def pick(options, key, taken):
        # least recently used first, then shuffle within ties, never repeat inside this deal
        pool = [o for o in options if o not in taken] or options
        rnd.shuffle(pool)
        pool.sort(key=lambda o: sum(1 for u in used.get(key, []) if o in u or u in o))
        return pool[0]
    fixed = [k for k in (a.keep or "").split(",") if k in ("ground", "type", "density")]
    out, ts, th, tg, td, tt = [], [], [], [], [], []
    for i in range(a.n):
        s = SOURCES[0] if i == 0 else pick(SOURCES[1:], "source", ts); ts.append(s)
        # sketcher A always stages the subject's own world (character.md)
        h = "stage the world" if i == 0 else pick([x for x in HEROES if x != "stage the world"], "hero", th); th.append(h)
        g = pick(GROUNDS, "ground", tg); tg.append(g)
        d = pick(DENSITY, "density", td); td.append(d)
        t = pick(TYPE, "type", tt); tt.append(t)
        c = {"sketcher": "ABCDE"[i], "source": s, "hero": h, "ground": g, "density": d, "type": t}
        for k in fixed:  # axes the equity audit or character ledger has fixed are not dealt
            c[k] = "kept: use the subject's own"
        out.append(c)
    print(json.dumps({"seed": a.seed, "ledger_entries_seen": len(ledger), "deal": out}, indent=2))

def log(a):
    ledger = load(a.ledger)
    ledger.append(json.loads(a.entry))
    os.makedirs(os.path.dirname(os.path.abspath(a.ledger)), exist_ok=True)
    with open(a.ledger, "w") as f:
        json.dump(ledger, f, indent=2)
    print(f"logged; {len(ledger)} entries")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("cmd", choices=["deal", "log", "show"])
    p.add_argument("--seed", default="")
    p.add_argument("--ledger", default=os.path.expanduser("~/.design-soul/ledger.json"))
    p.add_argument("--n", type=int, default=3)
    p.add_argument("--keep", default="", help="comma list of axes fixed by kept equity: ground,type,density")
    p.add_argument("--entry")
    a = p.parse_args()
    if a.cmd == "deal": deal(a)
    elif a.cmd == "log": log(a)
    else: print(json.dumps(load(a.ledger), indent=2))

if __name__ == "__main__":
    main()
