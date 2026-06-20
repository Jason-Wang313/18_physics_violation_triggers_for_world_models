# Action-Cone Violation Triggers for Robot World Models

This repository contains paper 18 in the robotics/embodied-intelligence batch:
**Action-Cone Violation Triggers for Robot World Models**.

The paper studies a narrow mechanism for robot world-model monitoring. Given a
state, candidate action, and learned transition prediction, ACVT checks whether
the predicted effects lie inside the action's physically admissible contact
cone. If a learned model predicts motion outside that cone, ACVT triggers a
local repair projection and identifies the violated invariant.

## Reproduce

From the repository root:

```powershell
python scripts/build_literature.py
python experiments/full_scale_acvt.py
python scripts/fetch_iclr_template.py
cd paper
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The compiled paper is `paper/main.pdf`. The batch-required copy is
`C:/Users/wangz/Downloads/18.pdf`.

## Final PDF Verification

- Path: `C:/Users/wangz/Downloads/18.pdf`
- Pages: 25
- Bytes: 403,595
- SHA256: `4CA675F2CBC3CFF86D9E235395063FFB65FB85F0DDBF85C60F94165A3830B7ED`
- VLA-style boxed links: 40 annotations on pages `[(1, 8), (2, 29), (5, 2), (21, 1)]`; colors green = 37, red = 3, cyan = 0; all borders `(0, 0, 1)`.
- Visual render check: pages 1, 2, 5, and 21 show green citation/URL boxes and red internal-reference boxes; no cyan boxes appear.

## Main Artifacts

- `docs/related_work_matrix.csv`: 1100-paper landscape matrix.
- `docs/literature_map.md`: field map, assumptions, and directions.
- `docs/hostile_prior_work.md`: 100-paper hostile prior-work set.
- `docs/novelty_boundary_map.md`: novelty boundaries.
- `docs/novelty_decision.md`: selected thesis.
- `docs/claims.md`: supported and unsupported claims.
- `docs/reviewer_attacks.md`: adversarial review notes.
- `experiments/full_scale_acvt.py`: full-scale v3 evidence runner.
- `experiments/run_acvt_experiment.py`: original compact evidence runner.
- `src/acvt.py`: action cone, trigger, and repair implementation.
- `results/acvt_summary.json`: experiment metrics.
- `results/cone_misspecification_stress.csv`: v2 cone-oracle sensitivity stress.
- `results/full_scale/`: v3 CSV summaries, generated figures, generated tables, metadata, and progress audit.
- `paper/main.tex`: anonymous ICLR-style paper.

## Result Snapshot

The v3 hardening run expands the six-page mechanism note into a 25-page
submission artifact with eight experiment families and 816 deterministic
batch-row summaries. ACVT reduces main-suite transition RMSE with relative gain
0.683 and high-error F1 0.569. A motion-budget baseline has higher aggregate
repair gain, 0.764, but lower F1, 0.440, and lacks action-causal reason codes.

The boundary is explicit. Over-broad 1.25x cones miss 0.054 invalid effects,
all-object cones miss 0.776 invalid effects, smooth-model ACVT gain is 0.663,
high-noise F1 is 0.906, and the planning proxy reports near-zero ACVT planning
regret while raw predictions select many invalid effects.

## Scope

This is not a deployment-ready robot-safety system. The evidence is synthetic
and controlled. The submission-safe claim is that action-local physical
residuals expose and repair a class of learned world-model errors in which the
model invents effects outside the action's admissible causal conduit.
