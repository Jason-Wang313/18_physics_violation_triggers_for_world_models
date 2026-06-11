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
