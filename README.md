# Six Sigma Interactive Study Guide

A free, interactive Six Sigma course: 53 lessons across 11 units, 212 quiz
questions, flashcards, matching drills, and working statistics tools.

Built as a single self-contained HTML file. No install, no server, no
dependencies — it works offline and progress is saved in the browser.

![Dashboard](docs/screenshot-dashboard.png)

## Open the course

**[Launch it here](https://stoner19.github.io/Six-Sigma-Interactive-Study-Guide/)**
— or open `index.html` locally in any modern browser.

> **Disclaimer:** This is an unofficial, free study companion built for
> self-study. It is not affiliated with, endorsed by, or approved by the
> Council for Six Sigma Certification (CSSC) or any certification issuer,
> school, or organization, and it grants no certification or credential of
> any kind. See the in-app **About & Disclaimer** page for the full statement.

## Publishing on GitHub Pages

1. Push this repository to GitHub (any name; the module is served as `index.html`).
2. Repo **Settings → Pages** → deploy from branch (`main` / root).
3. Update the course link at the top of this README with your Pages URL.

To change content, edit `app/template.html` (layout/logic) or the JSON in
`_content/unit1..11.json` (lessons, quizzes, terms), then rebuild:

```
python3 build.py        # writes index.html + "Six Sigma Study Guide.html"
python3 verify_final.py # copyright-safety gate: must report PASS
```

## Learning tracks

The dashboard offers four suggested paths modeled on the classic belt levels:

| Track | Core content |
|---|---|
| White Belt | Unit 1 — foundations (7 chapters) |
| Yellow Belt | Units 1–3 plus process-mapping tools (20 chapters) |
| Green Belt | Yellow plus the statistics units and Minitab basics (30 chapters) |
| Black Belt | The complete handbook, including ANOVA and DOE (53 chapters) |

Industry-application chapters (Units 9–11) are electives for the Yellow and
Green tracks. Belt tracks are a study aid for this module only — they are not
certifications and are not a curriculum of any certifying body.

## Content and attribution

- Lesson text is an **original paraphrase** of material in *Six Sigma: A
  Complete Step-by-Step Guide* (© The Council for Six Sigma Certification,
  CSSC, V2.0 August 2026 edition). No text is copied verbatim from the book.
- The module is strictly educational: it grants no certification, credential,
  or credit of any kind. A full disclaimer (no affiliation with, endorsement
  by, or approval from any certification issuer, school, training provider, or
  other organization; no warranties; limitation of liability) ships inside the
  module on its **About & Disclaimer** page, with a summary on the dashboard
  and a one-line notice in the sidebar.
- Belt tracks are suggested study paths, not credentials and not a curriculum
  of any certifying body.
- For the full source text, visit
  [sixsigmacouncil.org](https://www.sixsigmacouncil.org/).

### Verifying the paraphrase

`check_overlap.py` compares every lesson/quiz string against the source book
text and reports any contiguous word-sequence overlap, filtering standard
technical terminology and numeric sequences. `verify_final.py` runs the full
publication gate (JSON validity, quiz integrity, overlap scan) and must
report `PASS` before a build is published.

The extracted source text (`_chapters/`) is **not distributed** with this
repository — the book is copyrighted and must never be republished. To run
the checker yourself, obtain the source handbook, place the PDF in the repo
root, and run:

```
python3 extract_chapters.py   # splits the PDF into _chapters/ (local only)
python3 verify_final.py
```

## Repository layout

```
index.html                 # the distributable course (GitHub Pages entry point)
"Six Sigma Study Guide.html"  # identical build copy with a human-readable name
app/template.html          # app template (placeholder for content data)
_content/unit*.json        # distilled lesson/quiz content per unit
docs/                      # screenshots
build.py                   # merges content into the final HTML
check_overlap.py           # verbatim-overlap checker vs. the source book
verify_final.py            # full publication gate (run before releasing)
dump_flags.py              # regenerates rewrite worklists for check_overlap
extract_chapters.py        # splits the source PDF into chapter texts (local only)
LICENSE                    # MIT for the code and content of this repository
```

`_chapters/` and the source PDF are git-ignored and must never be committed
or distributed.

## License

The code, build tooling, and original paraphrased content of this repository
are released under the [MIT License](LICENSE).

This project is an independent, unofficial study companion. The term
"Six Sigma" is a generic industry term; the source textbook remains the
property of its publisher, the Council for Six Sigma Certification, which is
credited throughout the module and is unaffiliated with this project.
Completing this module grants no certification, credential, or credit of any
kind — see the in-app **About & Disclaimer** page.
