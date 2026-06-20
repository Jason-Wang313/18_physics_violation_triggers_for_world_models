# Submission Version Log

## v3-link-hardening - 2026-06-20

- Added explicit VLA-style `hyperref` boxed-link styling to `paper/main.tex`.
- Rebuilt and re-exported the canonical PDF to `C:/Users/wangz/Downloads/18.pdf`.
- Verified final PDF: 25 pages, 403,595 bytes, SHA256 `4CA675F2CBC3CFF86D9E235395063FFB65FB85F0DDBF85C60F94165A3830B7ED`.
- Verified 40 link annotations: green = 37, red = 3, cyan = 0, with one-point borders on pages `[(1, 8), (2, 29), (5, 2), (21, 1)]`.

## v3 - 2026-06-14

- Added `docs/full_scale_execution_plan.md` before substantive v3 edits.
- Added and reran `experiments/full_scale_acvt.py`.
- Generated `results/full_scale/` with 816 deterministic batch-row summaries, eight experiment families, figures, tables, metadata, and progress audit.
- Expanded `paper/main.tex` into a 25-page full-scale submission artifact with family protocols, calibration notes, planner-interface details, failure-mode mitigations, implementation audit, reviewer risk register, reproducibility commands, and final audit.
- Framed the key negative results explicitly: motion budget has higher aggregate RMSE gain than ACVT, over-broad cones hide violations, all-object cones miss the core action-causal error, and target-only projection can game toy RMSE.
- Final PDF exported to `C:/Users/wangz/Downloads/18.pdf` and verified at 25 pages, 403,595 bytes, SHA256 `63F7F92A8FDE66E310233FACEB32E24983EC86179251148B5901AA3A1D7074A2` before the 2026-06-20 link-style hardening.

## v2 - 2026-06-13

- Added a cone-oracle misspecification stress test to the experiment pipeline.
- Generated `results/cone_misspecification_stress.csv` and `results/cone_misspecification_table.tex`.
- Updated the manuscript with visible submission-hardening metadata, the v2 stress table, and a quantified geometry-oracle limitation.
- Updated claims, reviewer responses, audit notes, and reproducibility documentation.

## v1 - 2026-06-11

- Original recovered paper with ACVT experiment, literature artifacts, ICLR-style manuscript, and public GitHub repository.
