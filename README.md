# Stanford RNA 3D Folding Part 2

[![Kaggle](https://img.shields.io/badge/Kaggle-Stanford%20RNA%203D%20Folding%202-20BEFF?logo=kaggle&logoColor=white)](https://www.kaggle.com/competitions/stanford-rna-3d-folding-2) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A reproducible notebook collection and CS116 scientific report for a hybrid RNA 3D structure inference pipeline. The workflow combines template-based modeling, geometric refinement, chunked Protenix inference and candidate routing.

## What is included

- `notebooks/primary-0.448-tbm-protenix.ipynb` is the primary notebook audited by the report.
- `notebooks/strict-port-0.448*.ipynb` contains environment-compatibility ports.
- `notebooks/handup-0.420.ipynb` and `notebooks/conservative-rescue-0.421.ipynb` preserve alternative routing experiments.
- `notebooks/reference-protenix-tbm.ipynb` is the upstream reference artifact used for comparison.
- `paper/CS116_Stanford_RNA_3D_Folding_VI.pdf` and `paper/CS116_Stanford_RNA_3D_Folding_EN.pdf` are the Vietnamese and English report PDFs.
- `paper/` contains editable XeLaTeX source, evidence tables, generated vector figures and the figure-generation script.

## Evidence status

The report documents a saved notebook run with 28 targets, 5,744 template structures, 143 internal TBM slots and 137 requested Protenix slots. These are observed run artifacts. Filenames such as `0.448`, `0.421` and `0.420` are repository labels and are not presented as verified leaderboard scores. No official submission receipt is included in this repository, so final rank, private score and top-percentile claims remain unasserted.

The primary notebook log records 10 internal candidates, while the competition output contract is described as five candidates. The report keeps this discrepancy visible and does not infer that the logged CSV was accepted by the evaluator.

## Build the report

From `paper/`:

```powershell
tectonic -X compile --outdir build main.tex
Copy-Item build/main.pdf CS116_Stanford_RNA_3D_Folding.pdf -Force
```

Regenerate figures from the transcribed evidence:

```powershell
python scripts/generate_figures.py
```

The report was checked with the suite PDF QA workflow. The current build is 9 A4 pages with no detected TODO markers, replacement characters or out-of-bounds text spans.

## Kaggle execution

The notebooks target a Kaggle GPU runtime with the competition data and Protenix dependencies available. They are preserved as research artifacts. Re-running a notebook can require the original Kaggle environment, local wheel files and checkpoint paths.

## License

MIT. See [LICENSE](LICENSE).
