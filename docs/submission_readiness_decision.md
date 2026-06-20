# Submission Readiness Decision

Decision: v3 synthetic mechanism submission-ready under a narrow claim.

## Why This Is Now Submission-Ready Under The Narrow Claim

- The manuscript is now a 25-page full-scale artifact, not a six-page note.
- The v3 runner completed eight experiment families with 816 deterministic batch-row summaries.
- The paper includes main comparison, cone misspecification, model-family stress, graph/contact proxy, noise/action uncertainty, planning proxy, residual ablations, and negative controls.
- The strongest negative findings are explicit: motion budget has higher aggregate RMSE gain, target-only projection can game toy RMSE, and over-broad cones hide violations.
- The final claim is limited to action-causal world-model diagnostics and conservative repair in a controlled synthetic suite.
- The final PDF now explicitly matches the VLA-v4 boxed-link convention: green citation/URL boxes, red internal-reference boxes, no cyan boxes, and one-point borders.

## Remaining Limits

- Evidence is still synthetic and simplified.
- No real-robot or high-fidelity 3D manipulation validation is included.
- ACVT depends on a usable action-cone oracle.
- The paper should not claim deployment-ready robot safety or dominance over all scalar monitors.

## Required Next Work For A Stronger Robotics Claim

- Add a 2D/3D manipulation simulator task with learned visual or object-state dynamics.
- Compare against ensemble uncertainty and a learned constraint/contact baseline.
- Stress perception/contact-graph errors rather than only scalar oracle parameters.
- Evaluate long-horizon planning success and hardware execution, not only one-step repair and a short planning proxy.
