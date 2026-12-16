"""Find verbatim word-sequence overlaps between module content and the source book text.

Merges overlapping n-gram hits into contiguous word runs, filters pure-number grams
and a whitelist of irreducible standard terminology, and reports remaining runs
longest-first. A run of >= RUN_FLAG words means real copied prose.
"""
import json, os, re, sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.abspath(__file__))
# Source book text lives in a private sibling repo, never inside this public one
SRC = os.path.join(ROOT, "..", "sigma-six-private", "_chapters")
CONTENT = os.path.join(ROOT, "_content")
NGRAM = 5      # seed grams
RUN_FLAG = 8   # runs this long or longer are serious
NUM_RATIO = 0.5

WHITELIST = {
    "defects per million opportunities",
    "chi squared goodness of fit test",
    "health insurance portability and accountability act",
    "centers for medicare and medicaid services",
    "suppliers inputs process outputs and customers",
    "analysis of variance",
    "design of experiments",
    "voice of the customer",
    "the null hypothesis",
    "null hypothesis",
    "standard deviation",
    "voice of the business",
    "chief executive officer",
    "international organization for standardization",
    "early adopter",
    "total quality management",
    "the same as removing",
    "one change at a time",
    "a hypothesis test that",
    "cost of quality",
    "critical to quality",
    "root cause analysis",
    "statistical process control",
    "project charter",
    "control chart",
    "control charts",
    "value stream mapping",
    "gage repeatability and reproducibility",
    "analysis toolpak",
    "goodness of fit",
    "type i error",
    "type ii error",
    "central limit theorem",
    "the number of standard deviations",
    "three standard deviations",
    "two standard deviations",
    "one standard deviation",
    "standard deviations from the mean",
    "non value added",
    "value added and non value added",
    "lowest of the two values",
    "fishbone diagram",
    "poka yoke",
    "kaizen event",
    "5 whys",
    "sipoc diagram",
    "the toyota production system",
    "toyota production system",
    "just in time",
    "long term process shift",
    "sigma level",
    "six sigma",
    "lean six sigma",
    "dmaic",
    "dmadv",
    # functional/factual strings: software menu paths and generic interrogative prompts
    "stat anova test for equal variances",
    "who what where when why how",
    "stat basic statistics",
    "stat regression regression",
    "stat anova one way",
    "the chi squared goodness of fit test",
    "2 sample t test",
    "1 sample t test",
}

def norm(t):
    t = t.lower()
    t = re.sub(r"[^a-z0-9\s]", " ", t)
    return re.sub(r"\s+", " ", t).strip()

def is_numeric_gram(g):
    toks = [w for w in g if re.search(r"\d", w)]
    return len(toks) >= max(1, int(NUM_RATIO * len(g)))

def ngrams(words, n):
    return [tuple(words[i:i + n]) for i in range(len(words) - n + 1)]

index = None

def get_index():
    global index
    if index is None:
        index = defaultdict(set)
        for fn in sorted(os.listdir(SRC)):
            if not fn.endswith(".txt"):
                continue
            ch = fn[:-4]
            words = norm(open(os.path.join(SRC, fn)).read()).split()
            for g in ngrams(words, NGRAM):
                index[g].add(ch)
    return index

def runs_for(text):
    """Return maximal contiguous word-run lengths of text found in source."""
    w = norm(text).split()
    idx = get_index()
    hit = [False] * len(w)
    for i, g in enumerate(ngrams(w, NGRAM)):
        if g in idx:
            gl = " ".join(g)
            if is_numeric_gram(g) or any(x in gl or gl in x for x in WHITELIST):
                continue
            for k in range(i, i + NGRAM):
                hit[k] = True
    # merge into runs
    runs, cur = [], 0
    for h in hit:
        if h:
            cur += 1
        else:
            if cur:
                runs.append(cur)
            cur = 0
    if cur:
        runs.append(cur)
    return [r for r in runs if r >= NGRAM]

findings = []
def rec(cid, label, text):
    for r in runs_for(text):
        findings.append((r, cid, label, r))

def scan_units(unit=None):
    """Scan unit JSON files (one unit number or all) and return sorted findings."""
    findings.clear()
    ns = [unit] if unit else range(1, 12)
    for n in ns:
        d = json.load(open(os.path.join(CONTENT, f"unit{n}.json")))
        for c in d["chapters"]:
            cid = c["id"]
            rec(cid, "summary", c["summary"])
            for i, sec in enumerate(c["sections"]):
                rec(cid, f"sec{i}.h", sec["heading"])
                for j, p in enumerate(sec["paras"]):
                    rec(cid, f"sec{i}.p{j}", p)
            for i, t in enumerate(c.get("keyTerms", [])):
                rec(cid, f"term{i}", t["definition"])
            for i, q in enumerate(c.get("quiz", [])):
                rec(cid, f"quiz{i}.q", q["q"])
                rec(cid, f"quiz{i}.explain", q["explain"])
                for j, ch2 in enumerate(q["choices"]):
                    rec(cid, f"quiz{i}.c{j}", ch2)
            for i, t in enumerate(c.get("takeaways", [])):
                rec(cid, f"take{i}", t)
    return sorted(findings, reverse=True)

if __name__ == "__main__":
    unit = int(sys.argv[1]) if len(sys.argv) > 1 else None
    findings = scan_units(unit)
    serious = [f for f in findings if f[0] >= RUN_FLAG]
    mild = [f for f in findings if f[0] < RUN_FLAG]
    print(f"runs >= {NGRAM} words after filters: {len(findings)} in {len(set((f[1], f[2]) for f in findings))} strings")
    print(f"SERIOUS runs >= {RUN_FLAG} words: {len(serious)} in {len(set((f[1], f[2]) for f in serious))} strings\n")
    print("=== SERIOUS (needs rewrite) ===")
    for r, cid, label, _ in serious:
        print(f"{r:3d} words  {cid}:{label}")
    print("\n=== MILD (short runs) ===")
    for r, cid, label, _ in mild:
        print(f"{r:3d} words  {cid}:{label}")
