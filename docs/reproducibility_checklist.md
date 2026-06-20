# Reproducibility Checklist

- [x] Source implementation is in `src/acvt.py`.
- [x] Experiment entry point is `experiments/run_acvt_experiment.py`.
- [x] Full-scale v3 entry point is `experiments/full_scale_acvt.py`.
- [x] Results are regenerated into `results/acvt_summary.json`, `results/episode_results.csv`, `results/summary.md`, `results/cone_misspecification_stress.csv`, and `paper/generated_results.tex`.
- [x] The v2 stress table is regenerated into `results/cone_misspecification_table.tex`.
- [x] V3 results are regenerated into `results/full_scale/`, including family CSVs, generated figures, generated tables, `metadata.json`, and `progress.json`.
- [x] `results/full_scale/progress.json` reports stage `complete` and zero plot failures.
- [x] `results/full_scale/metadata.json` reports 816 deterministic batch-row summaries.
- [x] Paper source is in `paper/main.tex`.
- [x] Build instructions are in `README.md`.
- [x] Canonical batch PDF path is `C:/Users/wangz/Downloads/18.pdf`.
- [x] Final PDF page count: 25.
- [x] Final PDF bytes: 403,595.
- [x] Final PDF SHA256: `4CA675F2CBC3CFF86D9E235395063FFB65FB85F0DDBF85C60F94165A3830B7ED`.
- [x] VLA-style boxed links: 40 annotations; pages `[(1, 8), (2, 29), (5, 2), (21, 1)]`; colors green = 37, red = 3, cyan = 0; all borders `(0, 0, 1)`.
- [x] `paper/main.pdf` is removed from git tracking after the canonical PDF copy is verified.
- [ ] External dependency pinning is minimal; the experiment assumes a local Python environment with NumPy and Matplotlib.

Recommended verification commands:

```powershell
python experiments\full_scale_acvt.py
cd paper
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdfinfo main.pdf
pdftotext main.pdf - | rg "Submission-hardening version: v3|816|0\.683|0\.764|0\.054|0\.776|Artifact-To-Claim|Final Audit"
```
