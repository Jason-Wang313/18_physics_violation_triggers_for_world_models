# Child Status

Stage: submission hardening v2 complete

Latest facts:
- Literature artifacts are complete with 1100 landscape rows.
- ACVT experiment script completed with v2 cone-oracle misspecification stress.
- Exact oracle repair RMSE is 0.00413 overall and 0.00179 on near-miss cases.
- 1.25x over-broad action reach lowers high-error F1 from 0.524 to 0.357 and raises near-miss repair RMSE to 0.01031.
- Final v2 PDF is `C:\Users\wangz\Downloads\18.pdf` at 186172 bytes.
- `paper/main.pdf` is removed from git tracking after the canonical Downloads copy.
- `C:\Users\wangz\OneDrive\Desktop\18.pdf` is absent.

Commands run:
- `python scripts/build_literature.py`
- `python experiments/run_acvt_experiment.py`
- `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
- `bibtex main`
- `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
- `pdflatex -interaction=nonstopmode -halt-on-error main.tex`

Failures:
- none

Recovery steps:
- none
