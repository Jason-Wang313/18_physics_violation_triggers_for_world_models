# Experiment Rigor Checklist

- [x] Runnable experiment script: `python experiments/run_acvt_experiment.py`.
- [x] Full-scale v3 runner: `python experiments/full_scale_acvt.py`.
- [x] Fixed train/test seeds: 1801, 1802, 1803.
- [x] Train/test split reported: 12,000 train transitions, 4,200 test transitions.
- [x] Near-miss stress split reported: 2,400 near-miss cases.
- [x] Baselines included: motion-budget trigger and penetration-only trigger.
- [x] Main metrics reported: RMSE before/after repair, trigger rate, precision, recall, F1.
- [x] Failure-mode stress added: cone-oracle misspecification via action-reach and object-separation perturbations.
- [x] Machine-readable outputs: JSON summary and CSV episode/stress logs.
- [x] V3 full-scale suite includes 816 deterministic batch-row summaries across eight families.
- [x] V3 baselines/control families include motion budget, residual threshold, penetration-only, all-cone, random-cone, target-only, and residual ablations.
- [x] V3 includes planning proxy, noise/action uncertainty, model-family stress, graph/contact proxy, and negative controls.
- [x] Generated v3 figures/tables are regenerated under `results/full_scale/`.
- [x] Multiple deterministic seed/block summaries beyond the original fixed split.
- [ ] Real-robot or 2D/3D simulator validation.
- [x] Planning proxy beyond transition RMSE.
- [ ] Ensemble uncertainty baseline.

Decision: substantially hardened synthetic mechanism paper. Submission-safe if framed as action-causal diagnostics with explicit cone-oracle and synthetic-evidence limits; still not a deployment or real-robot safety claim.
