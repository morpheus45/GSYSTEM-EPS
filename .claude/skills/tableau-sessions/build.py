import json, re, sys, pathlib, datetime
d = pathlib.Path(__file__).parent
cfg = json.loads((d / "blocs.json").read_text())
ss = json.loads(pathlib.Path(sys.argv[1]).read_text())
def bloc(s):
    if s["id"] in cfg["manuel"]: return cfg["manuel"][s["id"]]
    t = s["title"].lower()
    for b, mots in cfg["mots_cles"].items():
        if any(re.search(r"\b" + re.escape(m) + r"\b", t) for m in mots): return b
    return cfg["blocs"][-1]
for s in ss: s["bloc"] = bloc(s)
P = ["BLOCKED", "WORKING", "FAILED"]
ss.sort(key=lambda s: s.get("updated_at") or "", reverse=True)
ss.sort(key=lambda s: next((i for i, k in enumerate(P) if k in s["status_bucket"]), 9))
data = json.dumps({"blocs": cfg["blocs"], "genere": datetime.datetime.now(datetime.timezone.utc).isoformat(), "sessions": ss}, ensure_ascii=False).replace("</", "<\\/")
html = (d / "template.html").read_text().replace("__DATA__", data)
pathlib.Path(sys.argv[2]).write_text(html)
print(len(ss), "sessions ->", sys.argv[2])
