# Handoff — draft for testing

## Completed
- Read supplied implementation brief and 12-page sample; sample PDF generated with Typst 0.14.2, recreated in XeLaTeX with New Computer Modern, A4 single-column, no standalone cover/TOC, numbered five sections.
- Inspected six GitHub notebooks, source functions/configs and relevant saved outputs, not full Git commit history or actual Kaggle submissions.
- Generated vector figures from saved log-derived data (28 target lengths and routing allocations; 20 actual printed predicted C1′ coordinates of 8ZNQ). TikZ diagram is conceptual source-level depiction of notebook 0.448, not a prediction.
- Tectonic XeLaTeX-compatible smoke build succeeded; 8-page PDF rendered via Poppler and inspected. Final LaTeX log had no undefined references/citations, missing glyphs, or overfull boxes detected by grep. Text extraction supports Vietnamese.

## Author confirmations / remaining blockers
- Confirmed author name, MSSV `25521650`, affiliation and GVHD `ThS. Nguyễn Đức V` in `metadata.tex`. Email, group/member list and class still need confirmation if required by the submission form.
- Supply final leaderboard screenshot or receipt with team identity, official rank, team count, score, split and date; clarify whether 83 is the rank or cutoff. Link each claimed score to submission ID. The 0.448 notebook stores 10 structures (33 columns); official description requests 5 (18 columns). Recover the actual submitted output and any conversion step. No verdict about accepted/rejected files is inferred.
- Provide original train/validation/test CSVs, prediction and native coordinates where permitted, exact evaluation implementation and split policy. The current EDA only covers the observed 28-target run; the 8ZNQ plot is a partial prediction, not a native comparison. No independent validation, full EDA or ablation has been fabricated.
- Confirm exact provenance/author contributions with upstream reference and Git history; verify exact evaluator including multiple native conformations, length scale and chain permutations before finalizing metric claims. Complete formal bibliography checks for final submission.
- Expand toward 12–15 pages only when evidence is available; this 8-page draft is deliberately not padded. No new GPU run, remote repo change, or submission was performed. No separate subagent execution interface was used.

## Files and rebuild
`main.tex`, `preamble.tex`, `metadata.tex`, `sections/`, `references.bib`, figures and evidence are editable. See README. PDF: `build/CS116_Stanford_RNA_3D_Folding.pdf`.

## Local smoke build

Tectonic smoke build succeeded in `build-test/main.pdf` with 8 pages, BibTeX references, and rendered visual checks. `preamble.tex` now falls back to Consolas when DejaVu Sans Mono is unavailable on Windows.

