import json
from drift import check, health
res = check(json.load(open("data/demo_script.json")), json.load(open("data/ui_after_release.json")))
for r in res:
    what = r.get("target") or r["text"]
    extra = f" -> {r['suggest']}" if "suggest" in r else (f" (no UI for: {', '.join(r['missing'])})" if r.get("missing") else "")
    print(f"step {r['step']}: {r['status']:17} {what}{extra}")
h = health(res)
print(f"\n{h['needs_change']} of {h['steps']} steps need a change, {h['blocking']} block the demo. Safe to demo: {h['safe_to_demo']}")
