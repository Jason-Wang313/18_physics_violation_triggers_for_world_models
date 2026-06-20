# Child Status

Stage: submission hardening v3 complete; VLA-style boxed-link hardening complete

Latest facts:
- Literature artifacts are complete with 1100 landscape rows.
- Full-scale v3 execution plan is in `docs/full_scale_execution_plan.md`.
- Full-scale ACVT runner completed with stage `complete`, zero plot failures, and 816 deterministic batch-row summaries.
- Eight v3 experiment families are complete: main monitor comparison, cone misspecification, model-family stress, graph/contact proxy, noise/action uncertainty, planning proxy, residual ablations, and negative controls.
- Headline v3 results: ACVT main gain 0.683, motion-budget gain 0.764, ACVT F1 0.569, 1.25x cone missed-invalid rate 0.054, all-cone missed-invalid rate 0.776.
- Final v3 PDF is `C:\Users\wangz\Downloads\18.pdf`, 25 pages, 403595 bytes.
- Final v3 PDF SHA256 is `4CA675F2CBC3CFF86D9E235395063FFB65FB85F0DDBF85C60F94165A3830B7ED`.
- Added explicit VLA-style `hyperref` boxed-link styling.
- Final link inventory: 40 annotations on pages `[(1, 8), (2, 29), (5, 2), (21, 1)]`; colors green = 37, red = 3, cyan = 0; all borders `(0, 0, 1)`.
- Rendered and visually checked affected link pages 1, 2, 5, and 21.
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
