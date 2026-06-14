# Claims

## Supported by Literature Sweep
- Prior work is dense around learned robot dynamics, world models, physical-reasoning benchmarks, and physics-informed constraints.
- Generic prediction quality, uncertainty, and benchmark plausibility are already crowded novelty spaces.

## Supported by Runnable Evidence Target
- A smooth learned dynamics model can predict action effects outside the physically admissible contact cone near discontinuous contact boundaries.
- ACVT can flag these violations before execution using only the pre-state, action, and predicted transition.
- A simple projection repair that zeros impossible outside-cone motion can reduce transition error on violation-heavy test cases.
- The earlier v2 misspecification stress shows a concrete boundary condition: over-broad action cones hide violations. The v3 suite carries that boundary forward with broader generated evidence.
- The v3 full-scale suite supports the narrowed submission claim with eight experiment families and 816 deterministic batch-row summaries.
- In the v3 main monitor comparison, ACVT achieves relative repair gain 0.683 and high-error F1 0.569.
- Motion budget is a stronger aggregate RMSE repair in the v3 main table, with gain 0.764, so the safe claim is action-causal diagnostics rather than universal scalar-RMSE dominance.
- Cone quality is load-bearing: 1.25x over-broad cones miss 0.054 invalid effects, while all-object cones miss 0.776 invalid effects.
- Model-family, graph/contact proxy, noise, planning, residual-ablation, and negative-control families support the mechanism boundary rather than a broad deployment claim.

## Formal Claim Status
- The paper can prove a narrow soundness lemma for the toy rigid 1D contact model: if the trigger does not fire for the locality invariant, no object outside the computed action cone moves by more than the chosen tolerance in the repaired prediction.
- The paper cannot prove general real-robot safety, full contact soundness, or that the learned world model is calibrated.

## Unsupported or Out-of-Scope Claims
- ACVT solves arbitrary 3D manipulation.
- ACVT replaces uncertainty estimation.
- The synthetic experiment is sufficient for deployment.
- The literature sweep is a manual 1000-PDF read.
- ACVT is geometry-free or robust to arbitrary contact-cone estimation error.
- ACVT always beats scalar baselines on aggregate RMSE.
- Target-only projection is a valid manipulation monitor merely because it can improve a toy RMSE metric.
