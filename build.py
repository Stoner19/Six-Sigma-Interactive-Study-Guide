import json, os, sys, re

ROOT = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(ROOT, "_content")
TEMPLATE = os.path.join(ROOT, "app", "template.html")
OUT = os.path.join(ROOT, "Six Sigma Study Guide.html")

required_schema_keys = ["id", "title", "bookPage", "summary", "sections", "keyTerms", "quiz", "takeaways"]

units = []
errors = []
for n in range(1, 12):
    path = os.path.join(CONTENT, f"unit{n}.json")
    if not os.path.exists(path):
        errors.append(f"missing {path}")
        continue
    with open(path) as f:
        data = json.load(f)
    if data.get("unit") != n:
        errors.append(f"unit{n}.json: unit field is {data.get('unit')}")
    chs = data.get("chapters", [])
    for c in chs:
        for k in required_schema_keys:
            if k not in c:
                errors.append(f"unit{n} {c.get('id','?')}: missing key '{k}'")
        for q in c.get("quiz", []):
            if len(q.get("choices", [])) != 4:
                errors.append(f"unit{n} {c.get('id','?')}: quiz question does not have 4 choices")
            if not (0 <= q.get("answer", -1) <= 3):
                errors.append(f"unit{n} {c.get('id','?')}: answer index out of range")
    units.append(data)

if errors:
    print("VALIDATION ERRORS:")
    for e in errors:
        print(" -", e)
    sys.exit(1)

with open(TEMPLATE) as f:
    tpl = f.read()

payload = json.dumps({"units": units}, ensure_ascii=False)
if "__DATA__" not in tpl:
    print("template missing __DATA__ placeholder")
    sys.exit(1)
html = tpl.replace("__DATA__", payload, 1)

with open(OUT, "w") as f:
    f.write(html)

# index.html copy for GitHub Pages
with open(os.path.join(ROOT, "index.html"), "w") as f:
    f.write(html)

ch_count = sum(len(u["chapters"]) for u in units)
q_count = sum(len(c.get("quiz", [])) for u in units for c in u["chapters"])
print(f"OK: wrote {OUT} ({os.path.getsize(OUT)/1024:.0f} KB, {ch_count} chapters, {q_count} quiz questions)")
