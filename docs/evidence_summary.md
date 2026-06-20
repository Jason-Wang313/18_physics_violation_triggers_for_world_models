# Evidence Summary

## V3 Full-Scale Run

- Entry point: `python experiments\full_scale_acvt.py`
- Output directory: `results/full_scale/`
- Progress: `stage=complete`, `plot_failures=0`
- Total deterministic batch-row summaries: 816
- Family rows: A=120, B=56, C=144, D=120, E=240, F=40, G=48, H=48

## Headline Results

- ACVT main-suite repair gain: 0.683
- Motion-budget repair gain: 0.764
- ACVT high-error F1: 0.569
- 1.25x over-broad cone missed-invalid rate: 0.054
- Smooth-model ACVT gain: 0.663
- Graph/contact proxy missed-invalid rate: 0.000
- High-noise F1: 0.906
- Planning regret under ACVT proxy: 0.000284
- Locality-ablation repair gain: 0.817
- All-cone missed-invalid rate: 0.776

## Interpretation

The evidence supports a narrow mechanism claim: action-cone violation triggers
expose and repair learned world-model predictions that invent effects outside
the proposed action's admissible causal conduit.

The evidence does not support deployment-ready robot safety, geometry-free
verification, or universal dominance over scalar monitors. Motion budget is
stronger on aggregate RMSE in the main table, and target-only projection can
game a toy near-miss metric. These are reported as boundary findings, not
hidden failures.

## Final PDF

- Path: `C:/Users/wangz/Downloads/18.pdf`
- Pages: 25
- Bytes: 403,595
- SHA256: `4CA675F2CBC3CFF86D9E235395063FFB65FB85F0DDBF85C60F94165A3830B7ED`
- VLA-style boxed-link audit: 40 annotations on pages `[(1, 8), (2, 29), (5, 2), (21, 1)]`; colors green = 37, red = 3, cyan = 0; all borders `(0, 0, 1)`.
