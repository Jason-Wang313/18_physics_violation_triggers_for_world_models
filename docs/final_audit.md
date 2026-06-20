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
- Full-scale v3 runner: `python experiments\full_scale_acvt.py`.
- V3 progress audit: `results/full_scale/progress.json` reports stage `complete`, zero plot failures, and family rows A-H = 120, 56, 144, 120, 240, 40, 48, 48.
- V3 metadata audit: `results/full_scale/metadata.json` reports 816 deterministic batch-row summaries.
- Main comparison: ACVT repair gain 0.683 and high-error F1 0.569.
- Honest negative result: motion-budget repair gain is higher at 0.764, but F1 is lower at 0.440 and it does not give action-cone reason codes.
- Cone misspecification: 1.25x over-broad cones miss 0.054 invalid effects.
- Negative controls: all-object cones miss 0.776 invalid effects.
- Additional families cover model-family stress, graph/contact proxy, noise/action uncertainty, planning proxy, and residual ablations.

## 9. Biggest Weaknesses
- The experiment is synthetic and one-dimensional.
- No real-robot validation is included.
- The trigger assumes usable contact/reachability geometry.
- Over-broad or otherwise wrong action cones can hide the exact violations ACVT is meant to catch.
- Projection repair is conservative and can hide deeper model errors if used without data acquisition.
- The literature sweep is broad and adversarial, but mostly metadata/abstract based.

## 10. Paper-Readiness Judgment
V3 synthetic mechanism submission-ready under a narrow action-causality-monitoring claim. It is not a deployment or real-robot safety claim, but the paper now has a 25-page final manuscript, eight experiment families, negative controls, reproducibility details, and explicit failure boundaries.

## 11. Exact Downloads PDF Path
`C:/Users/wangz/Downloads/18.pdf`

## 12. GitHub URL
`https://github.com/Jason-Wang313/18_physics_violation_triggers_for_world_models`

## 13. Desktop Copy Status
Absent after hardening cleanup. The canonical PDF target is only `C:/Users/wangz/Downloads/18.pdf`.

## Build and Validation Status
- Official ICLR 2026 template source was fetched from `https://github.com/ICLR/Master-Template/raw/master/iclr2026.zip`.
- Full-scale v3 experiment rerun completed from the current script.
- Direct LaTeX build completed with `pdflatex`, `bibtex`, `pdflatex`, and `pdflatex`.
- Final local v3 PDF compiled successfully at 25 pages and 403,595 bytes.
- V3 validation verified the LaTeX log has no fatal errors, unresolved citations, unresolved references, missing files, or overfull boxes.
- PDF text extraction verified the visible `Submission-hardening version: v3` note, 816 batch rows, 0.683, 0.764, 0.054, 0.776, the artifact-to-claim audit, and final audit text.
- Downloads export verified at `C:/Users/wangz/Downloads/18.pdf`.
- Final v3 PDF is 25 pages and 403,595 bytes.
- Final v3 PDF SHA256 is `4CA675F2CBC3CFF86D9E235395063FFB65FB85F0DDBF85C60F94165A3830B7ED`.
- VLA-style link markers: 40 link annotations; pages `[(1, 8), (2, 29), (5, 2), (21, 1)]`; colors green = 37, red = 3, cyan = 0; all borders `(0, 0, 1)`.
- Visual link-page render check: pages 1, 2, 5, and 21 show green citation/URL boxes and red internal-reference boxes matching the visible VLA-v4 role model; no cyan boxes appear.
- Local `paper/main.pdf` was removed after the canonical Downloads copy was verified.
- Public GitHub publication was completed by parent recovery at `https://github.com/Jason-Wang313/18_physics_violation_triggers_for_world_models`.
- Recovery commit `9382d05f5f8fe421efeacec6796dd5ea0aad9d82` was pushed to `origin/main`.
- Submission-hardening v3 docs, code, results, and manuscript updates are part of the v3 hardening pass.
