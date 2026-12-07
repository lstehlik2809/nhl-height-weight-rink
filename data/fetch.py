import json, sys, urllib.request, os, time
out = sys.argv[1]
def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data-viz script)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)
st = get("https://api-web.nhle.com/v1/standings/now")
teams = []
for t in st["standings"]:
    teams.append(dict(abbr=t["teamAbbrev"]["default"], name=t["teamName"]["default"],
                      conf=t["conferenceName"], div=t["divisionName"]))
print(len(teams), "teams", st.get("standings")[0].get("date"))
json.dump(teams, open(os.path.join(out, "teams.json"), "w"), indent=1)
for t in teams:
    r = get(f"https://api-web.nhle.com/v1/roster/{t['abbr']}/current")
    json.dump(r, open(os.path.join(out, f"roster_{t['abbr']}.json"), "w"))
    print(t["abbr"], {k: len(v) for k, v in r.items()})
    time.sleep(0.2)
