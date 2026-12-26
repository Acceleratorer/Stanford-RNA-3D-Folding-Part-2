# CS116 — Stanford RNA 3D Folding Part 2

This directory contains the editable XeLaTeX source and the compiled scientific report. The layout follows a single-column empirical research article and includes vector figures generated from the saved evidence tables.

## Build

From this directory, compile with Tectonic or XeLaTeX.

```powershell
tectonic -X compile --outdir build main.tex
Copy-Item build/main.pdf CS116_Stanford_RNA_3D_Folding.pdf -Force
```

Generate the figures from the transcribed run evidence with `python scripts/generate_figures.py`. The report uses only saved notebook outputs and source-level observations. It does not fabricate leaderboard scores, independent validation or ablation results.

## Contents

- `main.tex`, `preamble.tex`, `metadata.tex` are the report entry point and author/layout fields.
- `sections/` contains the abstract and five scientific sections.
- `figures/` contains generated vector plots and structure illustrations.
- `evidence/` contains the claim ledger and transcribed run tables.
- `CS116_Stanford_RNA_3D_Folding.pdf` is the compiled report.
- `HANDOFF.md` records unresolved evidence required before an official submission.
