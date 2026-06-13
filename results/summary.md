# ACVT Experiment Summary

A ridge-regression world model is trained on 1D contact-push transitions. Test cases include near-miss contact boundaries where the pushed object almost, but not quite, reaches a neighbor. Smooth prediction bleeds action effects into physically unreachable objects; ACVT checks whether predicted effects lie in the action cone and projects impossible outside-cone motion away.

- Train episodes: 12000
- Test episodes: 4200
- ACVT trigger rate: 0.818
- RMSE before repair, all: 0.01218
- RMSE after repair, all: 0.00413
- RMSE before repair, triggered: 0.01262
- RMSE after repair, triggered: 0.00203
- High-error F1, ACVT: 0.524
- High-error F1, motion-budget baseline: 0.467
- High-error F1, penetration-only baseline: 0.109

Failures:
- none

## V2 Cone-Oracle Misspecification Stress

The monitor and repair were rerun with deliberately wrong action-reach or object-separation parameters while the learned model and true test transitions stayed fixed. This quantifies the paper's core limitation: ACVT remains a useful structural residual only when the cone oracle is conservative enough for the real scene.

| Oracle used by ACVT | Trigger rate | All-case repair RMSE | Near-miss repair RMSE | High-error F1 |
| --- | ---: | ---: | ---: | ---: |
| exact oracle | 0.818 | 0.00413 | 0.00179 | 0.524 |
| 0.90x action reach | 0.834 | 0.00373 | 0.00179 | 0.528 |
| 0.75x action reach | 0.850 | 0.00337 | 0.00179 | 0.522 |
| 1.10x action reach | 0.690 | 0.00694 | 0.00486 | 0.452 |
| 1.25x action reach | 0.430 | 0.00997 | 0.01031 | 0.357 |
| min separation -0.010 | 0.810 | 0.00407 | 0.00178 | 0.539 |
| min separation +0.010 | 0.693 | 0.00801 | 0.00555 | 0.439 |
