# Hostile Reviewer Response

## Likely Rejection Point

"This is just a hand-built verifier in a toy 1D world, and the verifier assumes the contact cone it is supposed to reason about."

## Response

The paper now agrees with the premise and narrows the claim. ACVT is not presented as a geometry-free safety system. It is an action-conditioned residual that can expose physically unreachable predicted effects when the system has a usable contact/reachability estimate.

The v2 experiment makes this dependence measurable. With the exact oracle, ACVT high-error F1 is 0.524 and near-miss repair RMSE is 0.00179. With a 1.25x over-broad action reach, F1 falls to 0.357 and near-miss repair RMSE rises to 0.01031. This is a real failure boundary, not a hidden assumption.

## What The Paper Still Cannot Claim

- General 3D manipulation safety.
- Robustness to arbitrary perception or contact-graph error.
- Replacement for uncertainty estimation or learned contact models.
- Deployment readiness.

## Honest Position

The paper is a workshop-only / strong-revise submission candidate: it offers a precise mechanism and runnable evidence, but main-track strength requires a higher-fidelity simulator or real-robot validation.
