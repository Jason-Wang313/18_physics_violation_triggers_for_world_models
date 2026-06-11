# Literature Map

## Sweep Method
- Source: OpenAlex Works API queried with 16 robotics/physical-reasoning search strings.
- Landscape entries written: 1100.
- Serious skim: top 300 by robotics relevance.
- Deep read proxy: top 230 with detailed assumption/failure extraction from title, abstract, venue, and citation metadata.
- Hostile prior-work set: top 100 by overlap with world models, contact dynamics, physical reasoning, constraints, uncertainty, and planning.
- Important caveat: extraction is metadata-derived, not a substitute for manual PDF reading. The novelty decision uses hostile titles as adversarial boundaries and marks claims honestly.

## Retrieval Failures
- none

## Field Box
Robot/embodied world models that support planning, control, or manipulation under physical constraints, especially where learned predictive dynamics cross contact, support, reachability, object identity, or action-effect boundaries.

## Cluster Counts
- sim_to_real_adaptation: 943
- robot_video_prediction: 941
- learned_contact_dynamics: 447
- robot_foundation_models: 110
- physics_informed_learning: 93
- physical_reasoning_benchmarks: 26
- latent_world_models: 18
- object_graph_physics: 14

## Hidden Assumptions That May Be False
1. The variables that matter for action success are visible in the model state.
2. A small one-step prediction error is a reliable proxy for action safety.
3. World-model uncertainty rises before physically impossible predictions appear.
4. Contact modes are either known, smooth, or learnable from ordinary transition data.
5. Objects outside the intended interaction region can be treated as irrelevant context.
6. A predicted transition can be judged without considering the action that caused it.
7. Violations are global scalar anomalies rather than local breaks in an action conduit.
8. Repair can wait until after rollout error is observed.
9. Training data contains enough rare contact-boundary cases to learn discontinuities.
10. Simulation violations and real-robot violations have the same residual signature.
11. Rigid support, friction, and unilateral contact can be absorbed into a latent state.
12. A planner can compensate for model errors by replanning after each short horizon.
13. The learned state representation preserves metric relations needed for physics checks.
14. Prediction objectives penalize action-breaking errors strongly enough.
15. Robot embodiment only changes the policy interface, not the violation semantics.
16. More rollouts expose bad models without compounding the same hidden violation.
17. Constraint satisfaction can be added after prediction without changing the model's role.
18. Physical reasoning benchmarks transfer to manipulation and control decisions.
19. Object identities are stable enough for counterfactual action comparisons.
20. The no-action counterfactual is unambiguous in scenes with hidden support or adhesion.
21. Physical plausibility and task usefulness are aligned for learned action models.
22. Failure modes are independent, so a single scalar confidence can triage repair.

## Paper Directions That Break These Assumptions
- **Action-cone violation triggers.** Breaks the assumption that transition validity can be judged without the action. The model's predicted effect support is checked against the contact/reachability conduit created by the specific robot action.
- **Repair labels from invariant residuals.** Breaks the assumption that a scalar anomaly is enough. The trigger identifies the object, edge, and invariant that should be queried, projected, or repaired.
- **Counterfactual no-contact probes.** Breaks the assumption that observed rollouts alone expose the violation. Paired counterfactuals test whether the predicted change disappears when the action conduit is removed.
- **Planning-time physical abstention.** Breaks the assumption that repair can wait until execution. A planner abstains from model-generated transitions whose claimed effects cannot be caused by the action.

## Strongest Nearby Papers in the Sweep
- [1] Reactive planar non-prehensile manipulation with hybrid model predictive control (2020), Francois R. Hogan; Alberto Rodriguez. Mechanism: embedded physical constraints; model-predictive planning loop; contact-mode or collision dynamics model. Leaves open: repair targets derived from action-conditioned invariants; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- [2] ADD (2020), Moritz Geilinger; David Hahn; Jonas Zehnder; Moritz Bacher; Bernhard Thomaszewski; Stelian Coros. Mechanism: model-predictive planning loop; contact-mode or collision dynamics model. Leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- [3] Manipulation by Feel: Touch-Based Control with Deep Predictive Models (2019), Stephen Tian; Frederik Ebert; Dinesh Jayaraman; Mayur Mudigonda; Chelsea Finn; Roberto Calandra; et al.. Mechanism: visual rollout prediction; contact-mode or collision dynamics model. Leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- [4] VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models (2023), Wenlong Huang; Chen Wang; Ruohan Zhang; Yunzhu Li; Jiajun Wu; Li Fei-Fei. Mechanism: embedded physical constraints; visual rollout prediction; model-predictive planning loop; contact-mode or collision dynamics model. Leaves open: repair targets derived from action-conditioned invariants; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- [5] Manipulation by Feel: Touch-Based Control with Deep Predictive Models (2019), Stephen Tian; Frederik Ebert; Dinesh Jayaraman; Mayur Mudigonda; Chelsea Finn; Roberto Calandra; et al.. Mechanism: visual rollout prediction; contact-mode or collision dynamics model. Leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- [6] Robust Sampling-Based Control of Mobile Manipulators for Interaction With Articulated Objects (2023), G. Rizzi; Jen Jen Chung; Abel Gawel; Lionel Ott; Marco Tognon; Roland Siegwart. Mechanism: embedded physical constraints; contact-mode or collision dynamics model. Leaves open: repair targets derived from action-conditioned invariants; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- [7] Integrating Large Language Models into Robotic Autonomy: A Review of Motion, Voice, and Training Pipelines (2025), Yutong Liu; Qingquan Sun; Dhruvi Rajeshkumar Kapadia. Mechanism: uncertainty or ensemble scoring; visual rollout prediction; model-predictive planning loop; contact-mode or collision dynamics model. Leaves open: confident violation detection without relying on epistemic spread; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- [8] Sim-to-Real Surgical Robot Learning and Autonomous Planning for Internal Tissue Points Manipulation Using Reinforcement Learning (2023), Yafei Ou; Mahdi Tavakoli. Mechanism: uncertainty or ensemble scoring; model-predictive planning loop. Leaves open: evidence that the broken assumption changes planning quality.
- [9] Object and relation centric representations for push effect prediction (2024), Ahmet E. Tekden; Aykut Erdem; Erkut Erdem; Tamim Asfour; Emre Ugur. Mechanism: object/relational factorization; visual rollout prediction; contact-mode or collision dynamics model. Leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- [10] Self-Supervised Sim-to-Real Adaptation for Visual Robotic Manipulation (2019), Rae Jeong; Yusuf Aytar; David Khosid; Yuxiang Zhou; Jackie Kay; Thomas Lampe; et al.. Mechanism: latent predictive dynamics; visual rollout prediction; model-predictive planning loop. Leaves open: evidence that the broken assumption changes planning quality.
- [11] Collaborative Multi-Robot Search and Rescue: Planning, Coordination, Perception, and Active Vision (2020), Jorge Pena Queralta; Jussi Taipalmaa; Bilge Can Pullinen; Victor Kathan Sarker; Tuan Nguyen Gia; Hannu Tenhunen; et al.. Mechanism: embedded physical constraints; visual rollout prediction; model-predictive planning loop. Leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality.
- [12] 3D-VLA: A 3D Vision-Language-Action Generative World Model (2024), Haoyu Zhen; Xiaowen Qiu; Peihao Chen; Jincheng Yang; Xin Yan; Yilun Du; et al.. Mechanism: object/relational factorization; latent predictive dynamics; visual rollout prediction; model-predictive planning loop. Leaves open: action-local triggers that name the violated physical conduit; evidence that the broken assumption changes planning quality.
- [13] Modeling of Deformable Objects for Robotic Manipulation: A Tutorial and Review (2020), Veronica E. Arriola-Rios; Puren Guler; Fanny Ficuciello; Danica Kragic; Bruno Siciliano; Jeremy Wyatt. Mechanism: model-predictive planning loop. Leaves open: evidence that the broken assumption changes planning quality.
- [14] Let's Push Things Forward: A Survey on Robot Pushing (2020), Jochen Stuber; Claudio Zito; Rustam Stolkin. Mechanism: model-predictive planning loop. Leaves open: evidence that the broken assumption changes planning quality.
- [15] Fast and Feature-Complete Differentiable Physics Engine for Articulated Rigid Bodies with Contact Constraints (2021), Keenon Werling; Dalton Omens; Sanghoon Lee; Ioannis Exarchos; Karen Liu. Mechanism: embedded physical constraints; contact-mode or collision dynamics model. Leaves open: repair targets derived from action-conditioned invariants; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- [16] RoboCraft: Learning to See, Simulate, and Shape Elasto-Plastic Objects with Graph Networks (2022), Haochen Shi; Huazhe Xu; Zhiao Huang; Yunzhu Li; Jiajun Wu. Mechanism: object/relational factorization; model-predictive planning loop. Leaves open: evidence that the broken assumption changes planning quality.
- [17] Self-Supervised Learning of State Estimation for Manipulating Deformable Linear Objects (2019), Mengyuan Yan; Yilin Zhu; Ning Jin; Jeannette Bohg. Mechanism: latent predictive dynamics; visual rollout prediction; model-predictive planning loop. Leaves open: evidence that the broken assumption changes planning quality.
- [18] Learning Robotic Manipulation through Visual Planning and Acting (2019), Angelina Wang; Thanard Kurutach; Kara Liu; Pieter Abbeel; Aviv Tamar. Mechanism: visual rollout prediction; model-predictive planning loop. Leaves open: evidence that the broken assumption changes planning quality.
- [19] Surprisingly Robust In-Hand Manipulation: An Empirical Study (2021), Aditya Bhatt; Adrian Sieler; Steffen Puhlmann; Oliver Brock. Mechanism: contact-mode or collision dynamics model. Leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- [20] Deep Dynamics Models for Learning Dexterous Manipulation (2019), Anusha Nagabandi; Kurt Konoglie; Sergey Levine; Vikash Kumar. Mechanism: model-predictive planning loop; contact-mode or collision dynamics model. Leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- [21] Transfer from Simulation to Real World through Learning Deep Inverse Dynamics Model (2016), Paul F. Christiano; Zain Shah; Igor Mordatch; Jonas Schneider; Trevor Blackwell; Joshua Tobin; et al.. Mechanism: latent predictive dynamics; model-predictive planning loop; contact-mode or collision dynamics model. Leaves open: action-local triggers that name the violated physical conduit; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- [22] Autonomous robotic additive manufacturing through distributed modelfree deep reinforcement learning in computational design environments (2022), Benjamin Felbrich; Tim Schork; Achim Menges. Mechanism: embedded physical constraints; model-predictive planning loop. Leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality.
- [23] A review on reinforcement learning for contact-rich robotic manipulation tasks (2022), Inigo Elguea-Aguinaco; A. Serrano-Munoz; Dimitrios Chrysostomou; Ibai Inziarte-Hidalgo; Simon Bgh; Nestor Arana-Arexolaleiba. Mechanism: contact-mode or collision dynamics model. Leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- [24] Uncertainty averse pushing with model predictive path integral control (2017), Ermano Arruda; Michael Mathew; Marek Kopicki; Michael Mistry; Morteza Azad; Jeremy Wyatt. Mechanism: uncertainty or ensemble scoring; model-predictive planning loop. Leaves open: confident violation detection without relying on epistemic spread; evidence that the broken assumption changes planning quality.
- [25] Mobile Robotics in Agricultural Operations: A Narrative Review on Planning Aspects (2020), Vasileios Moysiadis; Naoum Tsolakis; Dimitris Katikaridis; Claus Aage Grn Srensen; Simon Pearson; Dionysis Bochtis. Mechanism: latent predictive dynamics; embedded physical constraints; model-predictive planning loop. Leaves open: action-local triggers that name the violated physical conduit; repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality.
