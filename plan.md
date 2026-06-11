# Plan for Paper 18: Physics Violation Triggers for World Models

## Objective
Produce a complete anonymous ICLR-style robotics/embodied-intelligence paper package for paper 18, including literature artifacts, runnable evidence, final audit, compiled PDF at `C:/Users/wangz/Downloads/18.pdf`, and a public GitHub repository push attempt for `18_physics_violation_triggers_for_world_models`.

## Constraints
- Stay within robotics or embodied physical intelligence.
- Treat the provided title and research bet as a seed, not a conclusion.
- Before choosing the final thesis, build:
  - `docs/related_work_matrix.csv` with at least 1000 entries.
  - A 300-paper serious skim.
  - A 200-250-paper deep read.
  - A 100-paper hostile prior-work set.
- Avoid weak novelty moves unless there is a genuinely new mechanism.
- Keep `child_status.md` compact and current with commands, failures, and recovery.
- Use non-interactive, timeout-safe commands.
- Use direct `pdflatex`/`bibtex` build steps with generous timeouts.
- Compile or document failure.
- Push to public GitHub repo or document failure.

## Execution Stages
1. Initialize status and inspect the current repo safely.
2. Create project skeleton: `docs/`, `scripts/`, `src/`, `experiments/`, `paper/`, and `data/`.
3. Retrieve or synthesize a large literature landscape using reliable bibliographic APIs and cached files.
4. Generate:
   - `docs/related_work_matrix.csv`
   - `docs/literature_map.md`
   - `docs/hostile_prior_work.md`
   - `docs/novelty_boundary_map.md`
   - `docs/novelty_decision.md`
   - `docs/claims.md`
   - `docs/reviewer_attacks.md`
5. Choose the final paper direction only after analyzing the literature and hidden assumptions.
6. Implement runnable evidence for the chosen mechanism.
7. Write the anonymous ICLR-style LaTeX paper and bibliography.
8. Compile the PDF and copy it only to `C:/Users/wangz/Downloads/18.pdf`.
9. Create/update `docs/final_audit.md`.
10. Initialize/validate git state, commit, create public GitHub repo, push, or document the exact blocker.

## Working Hypothesis to Test, Not Assume
Learned robot world models can be made more actionable by detecting counterfactual physics violations at the action boundary: a trigger should fire only when a planned action changes an invariant that should remain fixed under contact, support, conservation, or kinematic constraints. The literature sweep may replace this if a stronger novelty boundary appears.

## Evidence Target
A small but runnable embodied-physics experiment where learned predictors make visually plausible but action-breaking mistakes. The proposed trigger mechanism should detect violations earlier or more specifically than generic uncertainty, reconstruction loss, or one-step prediction error baselines.

## Status Discipline
`child_status.md` will be rewritten from current facts after each major stage and after failures. Status-update failures are recoverable and must not stop the run.
