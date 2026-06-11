# Paper 18 Execution Plan

## Objective
Develop an anonymous ICLR-style robotics/embodied-intelligence paper from first principles around the seed "Physics Violation Triggers for World Models", replacing the seed if the literature shows a stronger direction. Produce literature artifacts, runnable evidence, a compiled PDF at `C:/Users/wangz/Downloads/18.pdf`, a public GitHub repo named `18_physics_violation_triggers_for_world_models`, and a final audit.

## Plan
1. Inspect existing folder state and preserve any useful retry artifacts.
2. Create and maintain a compact `child_status.md` with stage, commands, failures, and recovery.
3. Build a literature pipeline:
   - collect at least 1000 candidate papers across robotics world models, physical reasoning, model-based control, dynamics learning, constraint checking, anomaly detection, and repair;
   - score and skim at least 300;
   - deep-read 200-250;
   - select 100 hostile prior-work papers;
   - write `docs/related_work_matrix.csv`, `docs/literature_map.md`, `docs/hostile_prior_work.md`, `docs/novelty_boundary_map.md`, and `docs/novelty_decision.md`.
4. Identify hidden assumptions and choose the strongest paper direction only after the sweep.
5. Implement runnable evidence that tests the chosen mechanism against hostile baselines, with cached outputs and plots.
6. Write honest claims, reviewer attacks, and an anonymous ICLR-style paper.
7. Obtain the latest official ICLR LaTeX template available at runtime, adapt it locally, sanitize bibliography/text, and compile with direct `pdflatex`/`bibtex` passes.
8. Save final PDF exactly to `C:/Users/wangz/Downloads/18.pdf`.
9. Create or reuse the public GitHub repo `18_physics_violation_triggers_for_world_models`, push the complete repo, and document failures if credentials or network block publication.
10. Write `docs/final_audit.md` answering all orchestrator-required audit questions.

## Safety Rules for This Run
- Use bounded scripts for complex retrieval, CSV processing, experiments, and plotting.
- Use explicit long timeouts for literature retrieval, experiments, and LaTeX builds.
- Avoid brittle patching of `child_status.md`; rewrite it from current facts.
- Do not delete retry artifacts unless they are demonstrably unusable.
- Treat optional lookup, bibliography, GitHub, and LaTeX failures as recoverable and record them.
