# Submission Readiness Decision

Decision: workshop-only / strong-revise.

## Why Not Submit-Ready

- Evidence is synthetic and one-dimensional.
- No real-robot, 2D, or 3D manipulation validation is included.
- ACVT depends on a usable action-cone oracle.
- The v2 stress shows that over-broad cones can suppress the relevant violations.

## Why Not Kill

- The mechanism is precise and distinct from generic prediction error, uncertainty, or passive physical-plausibility checking.
- The experiment is runnable and demonstrates a real failure mode for smooth learned dynamics at contact boundaries.
- The v2 stress gives an honest, quantified failure boundary instead of hiding the strongest reviewer objection.

## Required Next Work For Main-Track Strength

- Add a 2D/3D manipulation simulator task with learned visual or object-state dynamics.
- Compare against ensemble uncertainty and a learned constraint/contact baseline.
- Evaluate whether triggered repair improves planning success, not only transition RMSE.
- Stress perception/contact-graph errors rather than only scalar oracle parameters.
