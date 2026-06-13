# Final Audit

## 1. Chosen Thesis
Learned robot world models should be monitored at the action boundary: before a planned transition is trusted, an Action-Cone Violation Trigger (ACVT) checks whether the predicted effects lie inside the contact/reachability conduit that the action could physically create.

## 2. Field Assumption Broken
The paper breaks the assumption that smooth prediction quality, benchmark plausibility, or generic uncertainty is enough to decide whether a robot world-model transition is actionable. In contact-rich robotics, a prediction can be numerically plausible while assigning effects to objects outside the action's causal cone.

## 3. New Central Mechanism
ACVT computes an action-conditioned contact cone from the pre-state and action, then flags predicted object motion outside that cone. The trigger is also repair-localizing: it identifies the impossible outside-cone effect and supplies a conservative projection target.

## 4. Genuine Novelty
The novelty is narrow. World models, physical-reasoning benchmarks, contact dynamics, constrained prediction, anomaly detection, and uncertainty triggers are all prior art. The contribution is a pre-execution, action-effect support test: can this action physically cause each predicted change?

## 5. Closest Hostile Prior Work
- Ha and Schmidhuber (2018), "World Models", and Hafner et al. (2019), "Learning Latent Dynamics for Planning from Pixels", threaten broad claims about learned predictive models for control.
- Bear et al. (2021), "Physion", threatens broad physical-reasoning benchmark claims.
- Object/relation-centric push-effect prediction and learned contact-dynamics work threaten broad claims about contact-aware prediction.
- Physics-informed and constrained learning threaten any claim that constraints in learned dynamics are new.

## 6. Literature Coverage
- `docs/related_work_matrix.csv`: 1,100 landscape entries.
- 300-paper serious-skim tier.
- 230-paper deep-read tier.
- 100-paper hostile prior-work set.
- The sweep is automated from OpenAlex metadata/abstracts and is not claimed as a manual systematic review of 1,000 PDFs.

## 7. Proof/Formal-Claim Status
Supported formal claim: in the toy 1D rigid contact model, if the trigger does not fire for the locality invariant, no object outside the computed action cone moves by more than the tolerance in the repaired prediction.

Unsupported formal claims: no general 3D manipulation safety proof, no full contact soundness theorem, no perception guarantee for contact geometry, and no proof that learned world models are calibrated.

## 8. Strongest Evidence
- Runnable experiment: `python experiments\run_acvt_experiment.py`.
- Train episodes: 12,000.
- Test episodes: 4,200.
- ACVT trigger rate: 0.818.
- All-case RMSE drops from 0.01218 to 0.00413 after repair.
- Triggered-case RMSE drops from 0.01262 to 0.00203 after repair.
- High-error F1 is 0.524 for ACVT versus 0.467 for a motion-budget baseline and 0.109 for a penetration-only baseline.
- V2 cone-oracle stress documents the geometry assumption: a 1.25x over-broad action reach lowers high-error F1 to 0.357 and raises near-miss repair RMSE to 0.01031.

## 9. Biggest Weaknesses
- The experiment is synthetic and one-dimensional.
- No real-robot validation is included.
- The trigger assumes usable contact/reachability geometry.
- Over-broad or otherwise wrong action cones can hide the exact violations ACVT is meant to catch.
- Projection repair is conservative and can hide deeper model errors if used without data acquisition.
- The literature sweep is broad and adversarial, but mostly metadata/abstract based.

## 10. Paper-Readiness Judgment
Workshop-only / strong-revise. The mechanism and novelty boundary are clear, the v2 stress gives an honest failure boundary, and the PDF/code artifacts are complete, but main-track strength would require a real-robot or higher-fidelity 3D manipulation study.

## 11. Exact Downloads PDF Path
`C:/Users/wangz/Downloads/18.pdf`

## 12. GitHub URL
`https://github.com/Jason-Wang313/18_physics_violation_triggers_for_world_models`

## 13. Desktop Copy Status
Absent after v2 hardening cleanup. The canonical PDF is only `C:/Users/wangz/Downloads/18.pdf`.

## Build and Validation Status
- Official ICLR 2026 template source was fetched from `https://github.com/ICLR/Master-Template/raw/master/iclr2026.zip`.
- Direct LaTeX build completed with `pdflatex`, `bibtex`, `pdflatex`, and `pdflatex`.
- Final v2 PDF compiled successfully, was copied to `C:/Users/wangz/Downloads/18.pdf`, and is 186,172 bytes.
- V2 validation verified the LaTeX log has no fatal errors, unresolved citations, or unresolved references.
- PDF text extraction verified the visible `Submission-hardening version: v2` note and the cone-misspecification stress table.
- Tracked `paper/main.pdf` was removed after the canonical Downloads copy was verified.
- Public GitHub publication was completed by parent recovery at `https://github.com/Jason-Wang313/18_physics_violation_triggers_for_world_models`.
- Recovery commit `9382d05f5f8fe421efeacec6796dd5ea0aad9d82` was pushed to `origin/main`.
- Submission-hardening v2 is committed and pushed on `origin/main`.
