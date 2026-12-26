# CS116 — Stanford RNA 3D Folding Part 2 (paper draft)

Editable XeLaTeX project with an actual compiled PDF. This is a test draft, not a submission-ready report. The sample PDF was used only for layout and narrative structure. No original competition results were invented.

## Build
Install TeX Live or MiKTeX with XeLaTeX, latexmk, BibTeX (or BibTeX8), fontspec, unicode-math, New Computer Modern fonts, TikZ, and standard LaTeX packages. No font files are bundled. Install Noto Serif if the main text font is unavailable; NewCMMath remains required. From `paper/`:

```bash
latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build -jobname=CS116_Stanford_RNA_3D_Folding main.tex
```

The same command works in PowerShell. On Linux, `make` also works. The `latexmkrc` uses BibTeX8 as a fallback if the normal BibTeX executable cannot be found. Open `main.tex` in VS Code or Overleaf (select XeLaTeX). For Overleaf, the default PDF job name may be `main.pdf`.

## Regenerate figures

```bash
python -m pip install -r requirements.txt
python scripts/generate_figures.py
```

The figure script uses the evidence CSVs, not downloaded Kaggle data. The source-level architecture diagram is TikZ in `sections/03_methodology.tex`.

## Contents
- `main.tex`: report entry point; `metadata.tex`: author fields; `preamble.tex`: layout/fonts.
- `sections/`: abstract and five main sections.
- `references.bib`: numeric citations.
- `figures/`: vector PDF plots; `scripts/`: plot generator.
- `evidence/`: source audit, transcribed CSVs and claim ledger.
- `build/`: compiled report PDF.
- `HANDOFF.md`: remaining evidence and submission checks.

## For Codex
Read the supplied original brief, sample and `HANDOFF.md`. Preserve all existing evidence and do not promote historical labels to verified leaderboard scores. First resolve actual final rank/score and five-candidate submission contract, then add genuine EDA and evaluation if data is available. Update the LaTeX, compile, inspect all pages and update the claim ledger.
