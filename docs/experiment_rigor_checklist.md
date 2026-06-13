# Experiment Rigor Checklist

- [x] Runnable experiment script: `python experiments/run_acvt_experiment.py`.
- [x] Fixed train/test seeds: 1801, 1802, 1803.
- [x] Train/test split reported: 12,000 train transitions, 4,200 test transitions.
- [x] Near-miss stress split reported: 2,400 near-miss cases.
- [x] Baselines included: motion-budget trigger and penetration-only trigger.
- [x] Main metrics reported: RMSE before/after repair, trigger rate, precision, recall, F1.
- [x] Failure-mode stress added: cone-oracle misspecification via action-reach and object-separation perturbations.
- [x] Machine-readable outputs: JSON summary and CSV episode/stress logs.
- [ ] Multiple independent dataset seeds beyond the fixed split.
- [ ] Real-robot or 2D/3D simulator validation.
- [ ] Planning-success metric beyond transition RMSE.
- [ ] Ensemble uncertainty baseline.

Decision: rigorous enough for workshop-only / strong-revise positioning, not enough for a deployment or main-track robotics claim.
