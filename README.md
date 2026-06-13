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
python experiments/run_acvt_experiment.py
python scripts/fetch_iclr_template.py
cd paper
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The compiled paper is `paper/main.pdf`. The batch-required copy is
`C:/Users/wangz/Downloads/18.pdf`.

## Main Artifacts

- `docs/related_work_matrix.csv`: 1100-paper landscape matrix.
- `docs/literature_map.md`: field map, assumptions, and directions.
- `docs/hostile_prior_work.md`: 100-paper hostile prior-work set.
- `docs/novelty_boundary_map.md`: novelty boundaries.
- `docs/novelty_decision.md`: selected thesis.
- `docs/claims.md`: supported and unsupported claims.
- `docs/reviewer_attacks.md`: adversarial review notes.
- `experiments/run_acvt_experiment.py`: runnable evidence.
- `src/acvt.py`: action cone, trigger, and repair implementation.
- `results/acvt_summary.json`: experiment metrics.
- `results/cone_misspecification_stress.csv`: v2 cone-oracle sensitivity stress.
- `paper/main.tex`: anonymous ICLR-style paper.

## Result Snapshot

The synthetic contact-boundary experiment trains a smooth ridge world model on
12,000 transitions and evaluates 4,200 test transitions. ACVT triggers
conservatively, catches most high-error near-contact cases, and reduces
transition RMSE by 66.1% overall and 83.9% on triggered cases.

The v2 hardening run also perturbs the action-cone oracle. Over-broad action
reach is the main failure mode: at 1.25x reach, high-error F1 drops from 0.524
to 0.357 and near-miss repair RMSE rises from 0.0018 to 0.0103.

## Scope

This is not a deployment-ready robot-safety system. The evidence is a narrow,
runnable stress test showing that action-local physical residuals can expose
world-model errors that generic scalar diagnostics miss.
