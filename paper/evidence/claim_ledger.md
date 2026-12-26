# Claim ledger — 2026-12-12

Repository: https://github.com/Acceleratorer/Stanford-RNA-3D-Folding-Part-2 (main). Notebook blob IDs below are Git object hashes returned by the GitHub connector, not commit IDs. No notebooks were executed or modified. The CSVs in this folder are transcribed from saved notebook text outputs; they are not the original competition dataset.

| Claim | Source / locator | Status |
|---|---|---|
| C1′ coordinates; five submitted structures; TM-score and matching residue numbering | Official competition overview: https://www.kaggle.com/competitions/stanford-rna-3d-folding-2 (search-indexed evaluation text; full evaluator not retrieved) | verified at description level; exact metric implementation pending |
| 28 targets; 5744 sequences and structures; 8 fully covered; 20 queued; 644.2 s phase 1 | Notebook 0.448, blob `2a5f0c3734750e6ab16f8109ff5f2b298b2ba3bf`, saved stdout, “PHASE 1” | observed saved log |
| 9762 rows, 33 columns; 34/34 tasks, progress bar 1:40:20 | Same notebook, saved stdout, “PHASE 2”, “PHASE 3”, `head(20)` | observed saved log |
| Target lengths, TBM slot counts and requested Protenix counts | Same notebook, saved stdout, each target row in phase 1; `run_targets.csv` | transcribed; sum and counts checked by script |
| Length statistics, 143 TBM slots and 137 requested slots | `run_targets.csv`, `scripts/generate_figures.py` | computed, not a new inference experiment |
| 8ZNQ residues 1–20, candidate 1 | Same notebook, saved `head(20)`, x_1/y_1/z_1 | transcribed partial prediction, not ground truth |
| Python 3.12.12; Kaggle GPU enabled; no internet; 6815.852264 s | Same notebook `metadata.language_info`, `metadata.kaggle`, `metadata.papermill` | observed metadata |
| Default 10 candidates, 512 chunk, 128 overlap, seed 42, checkpoint name | Same notebook source constants, main | verified in source |
| Template bank train + validation; length ratio .3; top 30; identity denominator query length | Same notebook `main`, `find_similar_sequences_detailed`, `tbm_phase`, `process_labels` | verified in source |
| Adaptive constraints 5.95 Å, 10.2 Å, strength formula, Kabsch SVD | Same notebook `adaptive_rna_constraints`, `kabsch_align` | verified in source |
| Handup five slots, default thresholds .78/.65/.50 | `[0.420]stanford-rna-3d-folding-2-handup-finish.ipynb`, blob `46c96731346a9a668431e42e487a8b7491839444`, constants | verified in source |
| Rescue v5 five slots, thresholds .83/.70/.45, support-mask-aware consensus/patchwork | `[0.421]stanford-rna-3d-folding-2-conservative-rescue-v5.ipynb`, blob `eeb056755b77e198145f93a47e891b2046db9377`, source and notebook notes | verified at source/feature level; no measured isolated contribution |
| Reference defaults overlap 64, five slots | `[ref]stanford-rna-3d-folding-part-2-protenix-tbm.ipynb`, blob `1cfc59cbf2d2abd55ce77921f781f97a77f40e12` | verified in source |
| Strict port and importfix carry matching Papermill metadata and matching printed output excerpts | blobs `a1f2bc55118d4f803d1f9a40ae8858375ca9ccaf`, `412c16c3714149ef831905511dcd39b68bdf5e8b` | observed; no independent execution inferred |
| 0.448, 0.421, 0.420 as official scores | filenames; older README had inconsistent badge and Result | repo-reported labels only; not verified as official score |
| Rank 83, final team count, top 5% | user discussion; no official team-specific receipt supplied | user-reported / ambiguous; not asserted as final rank |
| Independent validation, ablation, final five-slot CSV, native structural overlay | not supplied | unavailable |

External theory: competition overview, Protenix preprint DOI 10.1101/2025.01.08.631967, US-align DOI 10.1038/s41592-022-01585-1, Kabsch DOI 10.1107/S0567739476001873, Biopython tutorial; see bibliography. Exact metric implementation and reference notebook attribution chain should be confirmed in final audit.
