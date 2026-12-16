"""Final publication check: JSON validity, strict 6+ word overlap runs per unit,
and the 5-word runs worth eyeballing. Run after content edits, before build.py."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_overlap as co

CONTENT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_content")

def strings(c):
    yield "summary", c["summary"]
    for i, s in enumerate(c["sections"]):
        yield f"sec{i}.h", s["heading"]
        for j, p in enumerate(s["paras"]):
            yield f"sec{i}.p{j}", p
    for i, t in enumerate(c.get("keyTerms", [])):
        yield f"term{i}", t["definition"]
    for i, q in enumerate(c.get("quiz", [])):
        yield f"quiz{i}.q", q["q"]
        yield f"quiz{i}.explain", q["explain"]
        for j, ch in enumerate(q["choices"]):
            yield f"quiz{i}.c{j}", ch
    for i, t in enumerate(c.get("takeaways", [])):
        yield f"take{i}", t

co.get_index()
grand6 = grand5 = 0
ok = True
for n in range(1, 12):
    path = os.path.join(CONTENT, f"unit{n}.json")
    try:
        d = json.load(open(path))
    except Exception as e:
        print(f"unit{n}: JSON INVALID: {e}")
        ok = False
        continue
    six, five = [], []
    for c in d["chapters"]:
        # quiz sanity
        for q in c.get("quiz", []):
            assert len(q["choices"]) == 4 and 0 <= q["answer"] <= 3, f"{c['id']} bad quiz"
        for label, text in strings(c):
            runs = co.runs_for(text)
            if any(r >= 6 for r in runs):
                six.append((c["id"], label, max(runs)))
            if 5 in runs:
                five.append((c["id"], label))
    grand6 += len(six)
    grand5 += len(five)
    status = "OK" if not six else "FIX"
    if six:
        ok = False
    print(f"unit{n}: 6+ word runs: {len(six)} [{status}]  5-word runs: {len(five)}")
    for cid, label, r in six:
        print(f"    {cid}:{label} ({r} words)")
print(f"\nTOTAL 6+ runs: {grand6}   5-word runs: {grand5}")
print("RESULT:", "PASS (no 6+ word verbatim runs)" if ok and grand6 == 0 else "NEEDS FIXES")
sys.exit(0 if ok and grand6 == 0 else 1)
