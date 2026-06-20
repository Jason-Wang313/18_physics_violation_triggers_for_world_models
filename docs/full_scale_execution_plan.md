# Full-Scale Execution Plan For Paper18

Paper: `18_physics_violation_triggers_for_world_models`

Date: 2026-06-14

## Current Claim

Robot world-model repair should be triggered by action-conditioned physical causality violations. Given a state, action, and predicted transition, an action-cone violation trigger checks whether predicted effects lie inside the action's admissible contact/reachability conduit; if not, it triggers a local repair and names the violated invariant.

## Current State

- Current Downloads artifact: `C:/Users/wangz/Downloads/18.pdf`, 6 pages, 186,172 bytes.
- Current manuscript is a v2 mechanism note.
- Existing evidence:
  - Ridge world model trained on 12,000 synthetic 1D contact transitions.
  - 4,200 test transitions.
  - ACVT reduces transition RMSE by 66.1% overall and 83.9% on triggered cases.
  - V2 cone misspecification stress shows over-broad reach is harmful: 1.25x reach lowers high-error F1 from 0.524 to 0.357 and raises near-miss repair RMSE from 0.0018 to 0.0103.
- Current gap: evidence is one-dimensional and too narrow for the new final-paper standard.

## Main Gaps To Close

1. Only one toy 1D contact world.
2. Few baselines: no uncertainty ensemble, residual threshold, Lipschitz/motion-budget, penetration/order-only, learned constraint classifier, or oracle repair comparison.
3. No broad cone-quality sensitivity beyond reach/min-separation perturbations.
4. No noisy perception or action-parameter uncertainty.
5. No 2D or graph-style contact propagation proxy.
6. No planning-impact evaluation: transition RMSE improves, but action selection/planning failure is not measured.
7. No ablations separating locality residual, order residual, sign residual, and repair projection.
8. No failure taxonomy for over-broad cones, under-broad cones, hidden supports, deformable objects, and perception noise.
9. Manuscript is far below 25 pages and lacks the appendices needed for final audit/reproducibility.

## Full-Scale Experiment Plan

Write a RAM-light runner `experiments/full_scale_acvt.py` that generates compact seed rows and summaries under `results/full_scale/`.

### Family A: Main 1D Coverage

Sweep object count, min separation, action step scale, force range, target index, direction, ordinary cases, and near-miss cases. Compare learned model predictions before repair, ACVT repair, motion budget, penetration-only, uncertainty ensemble, and oracle projection.

### Family B: Cone Misspecification

Stress action reach, min separation, cone over-breadth, cone under-breadth, dropped neighbor edges, extra neighbor edges, and noisy cone boundaries. Report trigger precision/recall/F1, repair RMSE, false triggers, and missed high-error cases.

### Family C: Model Families

Compare smooth ridge, underfit linear, overfit polynomial/noisy model, small random-feature ensemble, biased world model, and oracle simulator. ACVT should be model-agnostic: it checks a predicted transition, not a specific model architecture.

### Family D: 2D/Graph Contact Proxy

Add a lightweight 2D contact graph proxy: discs have positions in a plane, an action has direction and reach, and the cone is built by projected reach plus contact graph propagation. This stays synthetic but broadens beyond 1D order constraints.

### Family E: Noise And Perception Uncertainty

Perturb object positions, action force/reach, target identity, and contact graph edges. Report where ACVT over-triggers conservatively and where it misses violations.

### Family F: Planning Impact

Use predicted transitions to choose among candidate pushes for a goal object. Compare planning with raw predictions, ACVT abstention, ACVT projection repair, uncertainty thresholding, and oracle transitions. Report selected-action regret, invalid-effect rate, and goal error.

### Family G: Residual And Repair Ablations

Ablate outside-cone locality residual, order residual, sign residual, and projection repair. Add no-repair, locality-only, order-only, sign-only, and full ACVT variants.

### Family H: Negative Controls

Test random cones, all-objects cone, target-only cone, no-cone scalar residual, and shuffled action labels. These controls should fail or expose exactly when action-conditioned causality is required.

## Figure And Table Plan

Generate:

- `table_main_coverage.tex`
- `table_cone_misspecification.tex`
- `table_model_families.tex`
- `table_2d_graph.tex`
- `table_noise.tex`
- `table_planning.tex`
- `table_ablation.tex`
- `table_negative_controls.tex`
- `table_claim_evidence.tex`
- `table_runtime_memory.tex`
- `figure_main_tradeoff.pdf/png`
- `figure_cone_sensitivity.pdf/png`
- `figure_model_families.pdf/png`
- `figure_2d_graph.pdf/png`
- `figure_noise.pdf/png`
- `figure_planning.pdf/png`
- `figure_ablation.pdf/png`
- `figure_negative_controls.pdf/png`

## Writing Expansion Plan

The manuscript should be rewritten into a 25+ page final mechanism paper:

- v3 abstract and introduction with 10k+ row evidence;
- related work/novelty boundary;
- formal action-cone definitions;
- locality/order/sign residuals;
- conservative repair projection;
- proof of projection locality for 1D and graph cases;
- full experimental design;
- results for eight families;
- planning-impact section;
- limitation and failure taxonomy;
- cone-oracle assumptions;
- hardware/robotics deployment protocol;
- reproducibility appendix;
- residual metric definitions;
- artifact-to-claim audit;
- reviewer self-attacks.

## RAM-Light Execution Strategy

- Generate deterministic compact rows with fixed seeds.
- Keep full trajectories out of memory; store scalar metrics.
- Write per-family seed CSVs and summaries immediately.
- Use JSON metadata/progress and generated LaTeX tables.
- Generate modest matplotlib figures.
- Run families sequentially.

## Acceptance Checklist Before Downloads Export

1. This plan exists before substantive edits.
2. Full-scale runner stage is `complete`.
3. All eight families have rows, summaries, tables, and figures.
4. Manuscript imports v3 tables/figures.
5. Manuscript compiles with `pdflatex`, `bibtex`, `pdflatex`, `pdflatex`.
6. Local final PDF is at least 25 pages.
7. Log scan has no fatal errors, undefined references/citations, missing files, or overfull boxes.
8. Export only the verified final PDF to `C:/Users/wangz/Downloads/18.pdf`.
9. Verify copied PDF page count, size, hash, and text markers.
10. Remove local `paper/main.pdf`.
11. Update support docs with exact v3 evidence and final artifact details.
12. Commit, push, and verify upstream match before moving to paper 19.

## 2026-06-20 VLA-Style Link Hardening Addendum

After the v3 scientific content was finalized, the canonical PDF was rebuilt
with explicit VLA-style `hyperref` boxed-link settings. This addendum does not
change experiments, claims, figures, tables, bibliography content, or page
count. It only hardens final PDF presentation:

- citation and URL links use green one-point boxes;
- internal section/table/figure links use red one-point boxes;
- no cyan URL boxes appear;
- affected link pages 1, 2, 5, and 21 were rendered and visually checked
  against the visible VLA-v4 role model.
