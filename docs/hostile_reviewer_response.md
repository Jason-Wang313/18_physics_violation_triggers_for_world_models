# Hostile Reviewer Response

## Likely Rejection Point

"This is just a hand-built verifier in a toy 1D world, and the verifier assumes the contact cone it is supposed to reason about."

## Response

The paper now agrees with the premise and narrows the claim. ACVT is not presented as a geometry-free safety system. It is an action-conditioned residual that can expose physically unreachable predicted effects when the system has a usable contact/reachability estimate.

The v3 experiment makes this dependence measurable inside a broader eight-family suite. ACVT achieves main-suite repair gain 0.683 and high-error F1 0.569, but 1.25x over-broad cones miss 0.054 invalid effects and all-object cones miss 0.776 invalid effects. This is a real failure boundary, not a hidden assumption.

The paper also reports the uncomfortable scalar baseline: motion budget reaches higher aggregate repair gain, 0.764, than ACVT. The response is to narrow the claim. ACVT is defended as an action-causal diagnostic and repair interface, not as the best RMSE denoiser in every synthetic table.

## What The Paper Still Cannot Claim

- General 3D manipulation safety.
- Robustness to arbitrary perception or contact-graph error.
- Replacement for uncertainty estimation or learned contact models.
- Deployment readiness.

## Honest Position

The paper is a v3 synthetic mechanism submission candidate: it offers a precise mechanism, runnable full-scale evidence, negative controls, and explicit boundaries. A stronger robotics claim still requires a higher-fidelity simulator or real-robot validation.
