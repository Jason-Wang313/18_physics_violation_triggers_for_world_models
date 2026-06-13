# Claims

## Supported by Literature Sweep
- Prior work is dense around learned robot dynamics, world models, physical-reasoning benchmarks, and physics-informed constraints.
- Generic prediction quality, uncertainty, and benchmark plausibility are already crowded novelty spaces.

## Supported by Runnable Evidence Target
- A smooth learned dynamics model can predict action effects outside the physically admissible contact cone near discontinuous contact boundaries.
- ACVT can flag these violations before execution using only the pre-state, action, and predicted transition.
- A simple projection repair that zeros impossible outside-cone motion can reduce transition error on violation-heavy test cases.
- The v2 misspecification stress shows a concrete boundary condition: over-broad action cones hide violations. With 1.25x action reach, high-error F1 drops from 0.524 to 0.357 and near-miss repair RMSE rises from 0.0018 to 0.0103.

## Formal Claim Status
- The paper can prove a narrow soundness lemma for the toy rigid 1D contact model: if the trigger does not fire for the locality invariant, no object outside the computed action cone moves by more than the chosen tolerance in the repaired prediction.
- The paper cannot prove general real-robot safety, full contact soundness, or that the learned world model is calibrated.

## Unsupported or Out-of-Scope Claims
- ACVT solves arbitrary 3D manipulation.
- ACVT replaces uncertainty estimation.
- The synthetic experiment is sufficient for deployment.
- The literature sweep is a manual 1000-PDF read.
- ACVT is geometry-free or robust to arbitrary contact-cone estimation error.
