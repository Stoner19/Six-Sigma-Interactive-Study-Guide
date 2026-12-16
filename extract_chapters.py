import pymupdf, os, re

# Extracted source text goes to the private sibling folder (never committed here)
OUTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sigma-six-private", "_chapters")
doc = pymupdf.open("CSSC_SS_A_Complete_Step-by-Step_Guide.pdf")
OFFSET = 4  # book page 1 == pdf index 5
starts = {1:1,2:12,3:23,4:32,5:51,6:67,7:88,8:97,9:114,10:127,11:141,12:154,
          13:166,14:178,15:200,16:215,17:224,18:232,19:260,20:289,21:312,22:343,
          23:364,24:382,25:415,26:429,27:454,28:500,29:515,30:537,31:563,32:580,
          33:594,34:613,35:628,36:635,37:641,38:646,39:652,40:658,41:663,42:669,
          43:675,44:682,45:687,46:694,47:701,48:709,49:716,50:723,51:730,52:737,53:743}
end_book = 750
os.makedirs(OUTDIR, exist_ok=True)
order = sorted(starts)

def clean(t):
    for a, b in [("\ufb00", "ff"), ("\ufb01", "fi"), ("\ufb02", "fl"), ("\ufb03", "ffi"),
                 ("\u2019", "'"), ("\u2018", "'"), ("\u201c", '"'), ("\u201d", '"'),
                 ("\u2014", "-"), ("\u2013", "-"), ("\u00a0", " ")]:
        t = t.replace(a, b)
    t = re.sub(r"SIX SIGM ?A: A COMPLETE STEP-BY-STEP GUIDE", "", t)
    t = re.sub(r"\n\d+\s*\n", "\n", t)  # drop standalone page numbers
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()

for idx, ch in enumerate(order):
    b0 = starts[ch]
    b1 = starts[order[idx + 1]] - 1 if idx + 1 < len(order) else end_book
    p0, p1 = b0 + OFFSET, b1 + OFFSET
    text = "\n".join(doc[i].get_text() for i in range(p0, min(p1 + 1, doc.page_count)))
    with open(os.path.join(OUTDIR, f"ch{ch:02d}.txt"), "w") as f:
        f.write(clean(text))
    print(f"ch{ch:02d}: book pp.{b0}-{b1}, {len(text)} chars")
