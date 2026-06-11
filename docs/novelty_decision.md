# Novelty Decision

## Selected Thesis
Learned robot world models should be monitored at the action boundary: before a planned transition is trusted, an Action-Cone Violation Trigger (ACVT) checks whether the model's claimed effects lie inside the contact/reachability conduit that the action could physically create. When the transition violates this conduit, the trigger both abstains and emits a local repair target.

## Why This Direction Won
- It changes the central mechanism from generic prediction confidence to action-conditioned physical causality.
- It is testable in a small embodied-physics setting with contact discontinuities.
- It gives a repair hook: the violated object/edge/invariant is the datum to project, query, or relabel.
- It does not depend on bigger models, better data, reinforcement learning, an LLM planner, or a benchmark-only contribution.

## Rejected Directions
- Bigger robot world model: too incremental and directly covered by foundation/world-model literature.
- More physical-reasoning benchmark tasks: benchmark-only unless paired with a new mechanism.
- Generic uncertainty trigger: close to ensembles/OOD detection and fails when models are confidently wrong.
- Add a post-hoc verifier: weak unless the verifier is action-conditioned and produces repair-localizing residuals.
- Active data collection: useful follow-up but not central novelty.

## Final Paper Title
Action-Cone Violation Triggers for Robot World Models
