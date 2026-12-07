import json, sys, collections, statistics as S
raw = sys.argv[1]; out = sys.argv[2]
teams = json.load(open(f"{raw}/teams.json"))
players = []; seen = collections.Counter(); missing = []
for t in teams:
    r = json.load(open(f"{raw}/roster_{t['abbr']}.json"))
    for grp in ("forwards", "defensemen", "goalies"):
        for p in r[grp]:
            seen[p["id"]] += 1
            h, w = p.get("heightInInches"), p.get("weightInPounds")
            if not h or not w: missing.append((p["lastName"]["default"], t["abbr"], h, w))
            players.append([p["id"], p["firstName"]["default"] + " " + p["lastName"]["default"], t["abbr"],
                            p["positionCode"], p.get("sweaterNumber"), h, w, p.get("birthCountry"), p.get("birthDate"), p.get("shootsCatches")])
print("players", len(players), "dupes", [k for k, v in seen.items() if v > 1], "missing", missing)
print(collections.Counter(p[3] for p in players))
pos = {"G": "G", "D": "D", "L": "W", "R": "W", "C": "C"}
for g in "GDWC":
    hs = [p[5] * 2.54 for p in players if pos[p[3]] == g]; ws = [p[6] * .45359237 for p in players if pos[p[3]] == g]
    print(g, len(hs), "H med %.1f mean %.1f min %.0f max %.0f" % (S.median(hs), S.mean(hs), min(hs), max(hs)),
          "| W med %.1f mean %.1f min %.0f max %.0f" % (S.median(ws), S.mean(ws), min(ws), max(ws)))
json.dump({"asOf": "2026-12-05", "teams": teams, "fields": ["id","name","team","pos","num","hIn","wLb","country","born","hand"], "players": players},
          open(out, "w"), separators=(",", ":"), ensure_ascii=False)
