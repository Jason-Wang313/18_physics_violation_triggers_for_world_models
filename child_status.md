# Child Status

Stage: submission hardening v3 complete

Latest facts:
- Literature artifacts are complete with 1100 landscape rows.
- Full-scale v3 execution plan is in `docs/full_scale_execution_plan.md`.
- Full-scale ACVT runner completed with stage `complete`, zero plot failures, and 816 deterministic batch-row summaries.
- Eight v3 experiment families are complete: main monitor comparison, cone misspecification, model-family stress, graph/contact proxy, noise/action uncertainty, planning proxy, residual ablations, and negative controls.
- Headline v3 results: ACVT main gain 0.683, motion-budget gain 0.764, ACVT F1 0.569, 1.25x cone missed-invalid rate 0.054, all-cone missed-invalid rate 0.776.
- Final v3 PDF is `C:\Users\wangz\Downloads\18.pdf`, 25 pages, 403595 bytes.
- Final v3 PDF SHA256 is `63F7F92A8FDE66E310233FACEB32E24983EC86179251148B5901AA3A1D7074A2`.
- `paper/main.pdf` was removed after the canonical Downloads copy was verified.

Commands run:
- `python scripts/build_literature.py`
- `python experiments/run_acvt_experiment.py`
- `python experiments/full_scale_acvt.py`
- `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
- `bibtex main`
- `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
- `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
- `pdftotext C:\Users\wangz\Downloads\18.pdf - | rg "Submission-hardening version: v3|816|0\.683|0\.764|0\.054|0\.776|Final Audit"`
- `Get-FileHash C:\Users\wangz\Downloads\18.pdf -Algorithm SHA256`

Failures:
- none

Recovery steps:
- none
