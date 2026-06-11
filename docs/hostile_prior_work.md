# Hostile Prior Work

This set is intentionally adversarial: these are the papers most likely to make a physics-violation-trigger paper look incremental. Each entry records the problem, mechanism, hidden assumptions, fixed variables, ignored failures, novelty pressure, and remaining opening extracted from metadata.

## 1. A survey of robot manipulation in contact (2022)
- Authors/venue: Markku Suomalainen; Yiannis Karayiannidis; Ville Kyrki / Robotics and Autonomous Systems
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: uncertainty or ensemble scoring; model-predictive planning loop; contact-mode or collision dynamics model
- Hidden assumptions: confidence rises and falls with physical validity; contact mode evidence is observed or inferable before action; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; action interface
- Failure modes ignored: confident but physically impossible action effects; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 2. VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models (2023)
- Authors/venue: Wenlong Huang; Chen Wang; Ruohan Zhang; Yunzhu Li; Jiajun Wu; Li Fei-Fei / arXiv (Cornell University)
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: embedded physical constraints; visual rollout prediction; model-predictive planning loop; contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; visual plausibility is enough to preserve action-relevant geometry; chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; camera geometry and observability; action interface
- Failure modes ignored: visually small but task-breaking contact errors; wrong interaction edges and hidden support relations; violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 3. Deep Dynamics Models for Learning Dexterous Manipulation (2019)
- Authors/venue: Anusha Nagabandi; Kurt Konoglie; Sergey Levine; Vikash Kumar / arXiv (Cornell University)
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: model-predictive planning loop; contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; visual plausibility is enough to preserve action-relevant geometry; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; camera geometry and observability; action interface
- Failure modes ignored: visually small but task-breaking contact errors; wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 4. Differentiable Physics and Stable Modes for Tool-Use and Manipulation Planning (2018)
- Authors/venue: Marc Toussaint; Kelsey R. Allen; Kevin Smith; Joshua B. Tenenbaum / 
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: embedded physical constraints; model-predictive planning loop
- Hidden assumptions: chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 5. Integrating Large Language Models into Robotic Autonomy: A Review of Motion, Voice, and Training Pipelines (2025)
- Authors/venue: Yutong Liu; Qingquan Sun; Dhruvi Rajeshkumar Kapadia / AI
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: uncertainty or ensemble scoring; visual rollout prediction; model-predictive planning loop; contact-mode or collision dynamics model
- Hidden assumptions: confidence rises and falls with physical validity; contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; visual plausibility is enough to preserve action-relevant geometry; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; camera geometry and observability; action interface
- Failure modes ignored: confident but physically impossible action effects; visually small but task-breaking contact errors; wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 6. Variable Compliance Control for Robotic Peg-in-Hole Assembly: A Deep-Reinforcement-Learning Approach (2020)
- Authors/venue: Cristian C. Beltran-Hernandez; Damien Petit; Ixchel G. Ramirez-Alpizar; Kensuke Harada / Applied Sciences
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: uncertainty or ensemble scoring; contact-mode or collision dynamics model
- Hidden assumptions: confidence rises and falls with physical validity; contact mode evidence is observed or inferable before action; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; action interface
- Failure modes ignored: confident but physically impossible action effects; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 7. ADD (2020)
- Authors/venue: Moritz Geilinger; David Hahn; Jonas Zehnder; Moritz Bacher; Bernhard Thomaszewski; Stelian Coros / ACM Transactions on Graphics
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: model-predictive planning loop; contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 8. Relaxed-Rigidity Constraints: In-Grasp Manipulation using Purely Kinematic Trajectory Optimization (2017)
- Authors/venue: Balakumar Sundaralingam; Tucker Hermans / 
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: embedded physical constraints; model-predictive planning loop; contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 9. Mobile Robotics in Agricultural Operations: A Narrative Review on Planning Aspects (2020)
- Authors/venue: Vasileios Moysiadis; Naoum Tsolakis; Dimitris Katikaridis; Claus Aage Grn Srensen; Simon Pearson; Dionysis Bochtis / Applied Sciences
- Problem claimed: learn an action-conditioned predictive state for planning or policy learning
- Actual mechanism introduced: latent predictive dynamics; embedded physical constraints; model-predictive planning loop
- Hidden assumptions: latent state keeps the physically actionable variables; chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: state abstraction and rollout horizon; action interface
- Failure modes ignored: violations outside the hand-coded constraint family; latent rollouts that preserve reward while breaking physics; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: action-local triggers that name the violated physical conduit; repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 10. Reactive planar non-prehensile manipulation with hybrid model predictive control (2020)
- Authors/venue: Francois R. Hogan; Alberto Rodriguez / The International Journal of Robotics Research
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: embedded physical constraints; model-predictive planning loop; contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; action interface
- Failure modes ignored: violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 11. Physically Grounded Vision-Language Models for Robotic Manipulation (2024)
- Authors/venue: Jensen Gao; Bidipta Sarkar; Fei Xia; Ted Xiao; Jia-Jun Wu; Brian Ichter; et al. / 
- Problem claimed: recognize or predict physically plausible events from observations
- Actual mechanism introduced: visual rollout prediction; model-predictive planning loop
- Hidden assumptions: objects and relations are correctly segmented and persistent; visual plausibility is enough to preserve action-relevant geometry; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; camera geometry and observability; action interface
- Failure modes ignored: visually small but task-breaking contact errors; wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: visual physical-violation detection as a standalone task
- What it leaves open: bridging passive plausibility judgments to robot repair decisions; evidence that the broken assumption changes planning quality

## 12. Online Hybrid Motion Planning for Dyadic Collaborative Manipulation via Bilevel Optimization (2020)
- Authors/venue: Theodoros Stouraitis; Iordanis Chatzinikolaidis; Michael Gienger; Sethu Vijayakumar / IEEE Transactions on Robotics
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: object/relational factorization; model-predictive planning loop; contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 13. Efficient Force Control Learning System for Industrial Robots Based on Variable Impedance Control (2018)
- Authors/venue: Chao Li; Zhi Zhang; Guihua Xia; Xinru Xie; Qidan Zhu / Sensors
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: uncertainty or ensemble scoring; model-predictive planning loop; contact-mode or collision dynamics model
- Hidden assumptions: confidence rises and falls with physical validity; contact mode evidence is observed or inferable before action; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; action interface
- Failure modes ignored: confident but physically impossible action effects; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 14. RoboCraft: Learning to See, Simulate, and Shape Elasto-Plastic Objects with Graph Networks (2022)
- Authors/venue: Haochen Shi; Huazhe Xu; Zhiao Huang; Yunzhu Li; Jiajun Wu / 
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: object/relational factorization; model-predictive planning loop
- Hidden assumptions: objects and relations are correctly segmented and persistent; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: predictive modeling for embodied agents
- What it leaves open: evidence that the broken assumption changes planning quality

## 15. Provably Safe and Efficient Motion Planning with Uncertain Human Dynamics (2021)
- Authors/venue: Shen Li; Nadia Figueroa; Ankit Shah; Julie Shah / 
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: uncertainty or ensemble scoring; model-predictive planning loop
- Hidden assumptions: confidence rises and falls with physical validity; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: confident but physically impossible action effects; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; evidence that the broken assumption changes planning quality

## 16. Collaborative Multi-Robot Search and Rescue: Planning, Coordination, Perception, and Active Vision (2020)
- Authors/venue: Jorge Pena Queralta; Jussi Taipalmaa; Bilge Can Pullinen; Victor Kathan Sarker; Tuan Nguyen Gia; Hannu Tenhunen; et al. / IEEE Access
- Problem claimed: transfer learned robot behavior or dynamics across simulation and reality
- Actual mechanism introduced: embedded physical constraints; visual rollout prediction; model-predictive planning loop
- Hidden assumptions: objects and relations are correctly segmented and persistent; visual plausibility is enough to preserve action-relevant geometry; chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; camera geometry and observability; domain gap family; action interface
- Failure modes ignored: visually small but task-breaking contact errors; wrong interaction edges and hidden support relations; violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 17. Model-based Reinforcement Learning: A Survey (2023)
- Authors/venue: Thomas M. Moerland; Joost Broekens; Aske Plaat; Catholijn M. Jonker / Foundations and Trends in Machine Learning
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: uncertainty or ensemble scoring; model-predictive planning loop
- Hidden assumptions: confidence rises and falls with physical validity; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: confident but physically impossible action effects; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; evidence that the broken assumption changes planning quality

## 18. Past, Present, and Future of Aerial Robotic Manipulators (2021)
- Authors/venue: Anbal Ollero; Marco Tognon; Alejandro Suarez; Dongjun Lee; Antonio Franchi / IEEE Transactions on Robotics
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: visual rollout prediction; model-predictive planning loop
- Hidden assumptions: visual plausibility is enough to preserve action-relevant geometry; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: camera geometry and observability; action interface
- Failure modes ignored: visually small but task-breaking contact errors; where to repair after a violation is detected
- What it makes less novel: predictive modeling for embodied agents
- What it leaves open: evidence that the broken assumption changes planning quality

## 19. Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware (2023)
- Authors/venue: Tony Z. Zhao; Vikas Kumar; Sergey Levine; Chelsea Finn / 
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; action interface
- Failure modes ignored: where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 20. Transfer from Simulation to Real World through Learning Deep Inverse Dynamics Model (2016)
- Authors/venue: Paul F. Christiano; Zain Shah; Igor Mordatch; Jonas Schneider; Trevor Blackwell; Joshua Tobin; et al. / arXiv (Cornell University)
- Problem claimed: learn an action-conditioned predictive state for planning or policy learning
- Actual mechanism introduced: latent predictive dynamics; model-predictive planning loop; contact-mode or collision dynamics model
- Hidden assumptions: latent state keeps the physically actionable variables; contact mode evidence is observed or inferable before action; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; state abstraction and rollout horizon; action interface
- Failure modes ignored: latent rollouts that preserve reward while breaking physics; where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: action-local triggers that name the violated physical conduit; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 21. Robust Sampling-Based Control of Mobile Manipulators for Interaction With Articulated Objects (2023)
- Authors/venue: G. Rizzi; Jen Jen Chung; Abel Gawel; Lionel Ott; Marco Tognon; Roland Siegwart / IEEE Transactions on Robotics
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: embedded physical constraints; contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 22. Task Offloading and Resource Allocation for Mobile Edge Computing by Deep Reinforcement Learning Based on SARSA (2020)
- Authors/venue: Taha Alfakih; Mohammad Mehedi Hassan; Abdu Gumaei; Claudio Savaglio; Giancarlo Fortino / IEEE Access
- Problem claimed: recognize or predict physically plausible events from observations
- Actual mechanism introduced: embedded physical constraints
- Hidden assumptions: chosen constraints cover the failure modes the robot will meet; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 23. A Comprehensive Review of Coverage Path Planning in Robotics Using Classical and Heuristic Algorithms (2021)
- Authors/venue: Chee Sheng Tan; Rosmiwati MohdMokhtar; Mohd Rizal Arshad / IEEE Access
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: embedded physical constraints; model-predictive planning loop
- Hidden assumptions: chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 24. On the Mathematical Modeling of Slender Biomedical Continuum Robots (2021)
- Authors/venue: Hunter B. Gilbert / Frontiers in Robotics and AI
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: uncertainty or ensemble scoring; embedded physical constraints; model-predictive planning loop
- Hidden assumptions: confidence rises and falls with physical validity; chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: confident but physically impossible action effects; violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 25. DoReMi: Grounding Language Model by Detecting and Recovering from Plan-Execution Misalignment (2024)
- Authors/venue: Y. F. Guo; YenJen Wang; Lihan Zha; Jianyu Chen / 
- Problem claimed: recognize or predict physically plausible events from observations
- Actual mechanism introduced: embedded physical constraints; visual rollout prediction; model-predictive planning loop
- Hidden assumptions: visual plausibility is enough to preserve action-relevant geometry; chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: camera geometry and observability; action interface
- Failure modes ignored: visually small but task-breaking contact errors; violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 26. Data-Efficient Reinforcement Learning with Probabilistic Model Predictive Control (2017)
- Authors/venue: Sanket Kamthe; Marc Peter Deisenroth / arXiv (Cornell University)
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: uncertainty or ensemble scoring; embedded physical constraints; model-predictive planning loop
- Hidden assumptions: confidence rises and falls with physical validity; chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: confident but physically impossible action effects; violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 27. Safe Exploration in Continuous Action Spaces (2018)
- Authors/venue: Gal Dalal; Krishnamurthy Dvijotham; Matej Vecerik; Todd Hester; Cosmin Paduraru; Yuval Tassa / arXiv (Cornell University)
- Problem claimed: recognize or predict physically plausible events from observations
- Actual mechanism introduced: embedded physical constraints
- Hidden assumptions: chosen constraints cover the failure modes the robot will meet; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 28. A Holistic Approach to Human-Supervised Humanoid Robot Operations in Extreme Environments (2021)
- Authors/venue: Murphy Wonsick; Philip Long; Aykut Ozgun Onol; Maozhen Wang; Taskn Padr / Frontiers in Robotics and AI
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: visual rollout prediction; model-predictive planning loop; contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; visual plausibility is enough to preserve action-relevant geometry; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; camera geometry and observability; action interface
- Failure modes ignored: visually small but task-breaking contact errors; where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 29. Inverse KKT: Learning cost functions of manipulation tasks from demonstrations (2017)
- Authors/venue: Peter Englert; Ngo Anh Vien; Marc Toussaint / The International Journal of Robotics Research
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: embedded physical constraints; contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 30. Climate Adaptation as a Control Problem: Review and Perspectives on Dynamic Water Resources Planning Under Uncertainty (2020)
- Authors/venue: Jonathan D. Herman; Julianne D. Quinn; Scott Steinschneider; Matteo Giuliani; Sarah Fletcher / Water Resources Research
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: uncertainty or ensemble scoring; model-predictive planning loop
- Hidden assumptions: confidence rises and falls with physical validity; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: confident but physically impossible action effects; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; evidence that the broken assumption changes planning quality

## 31. From Skills to Symbols: Learning Symbolic Representations for Abstract High-Level Planning (2018)
- Authors/venue: George Konidaris; Leslie Pack Kaelbling; Tomas LozanoPerez / Journal of Artificial Intelligence Research
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: model-predictive planning loop
- Hidden assumptions: planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: where to repair after a violation is detected
- What it makes less novel: predictive modeling for embodied agents
- What it leaves open: evidence that the broken assumption changes planning quality

## 32. Controlling Contact-Rich Manipulation Under Partial Observability (2020)
- Authors/venue: Florian Wirnshofer; Philipp S. Schmitt; Georg von Wichert; Wolfram Burgard / 
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: uncertainty or ensemble scoring; contact-mode or collision dynamics model
- Hidden assumptions: confidence rises and falls with physical validity; contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; action interface
- Failure modes ignored: confident but physically impossible action effects; wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 33. Experimental Assessment of Human-Robot Teaming for Multi-step Remote Manipulation with Expert Operators (2023)
- Authors/venue: Claudia Perez-D'Arpino; Rebecca P. Khurshid; Julie Shah / ACM Transactions on Human-Robot Interaction
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: embedded physical constraints; model-predictive planning loop
- Hidden assumptions: objects and relations are correctly segmented and persistent; visual plausibility is enough to preserve action-relevant geometry; chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; camera geometry and observability; action interface
- Failure modes ignored: visually small but task-breaking contact errors; wrong interaction edges and hidden support relations; violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 34. A Novel Contact State Estimation Method for Robot Manipulation Skill Learning via Environment Dynamics and Constraints Modeling (2022)
- Authors/venue: Xing Liu; Panfeng Huang; Zhengxiong Liu / IEEE Transactions on Automation Science and Engineering
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: embedded physical constraints; visual rollout prediction; contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; visual plausibility is enough to preserve action-relevant geometry; chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; camera geometry and observability; action interface
- Failure modes ignored: visually small but task-breaking contact errors; violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 35. Sequence-to-Sequence Model for Trajectory Planning of Nonprehensile Manipulation Including Contact Model (2018)
- Authors/venue: Kyo Kutsuzawa; Sho Sakaino; Toshiaki Tsuji / IEEE Robotics and Automation Letters
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: model-predictive planning loop; contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 36. A Dynamic Movement Primitives-Based Tool Use Skill Learning and Transfer Framework for Robot Manipulation (2024)
- Authors/venue: Zhenyu Lu; Ning Wang; Chenguang Yang / IEEE Transactions on Automation Science and Engineering
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: embedded physical constraints; contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; chosen constraints cover the failure modes the robot will meet; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 37. Multi-UAV Path Planning for Wireless Data Harvesting With Deep Reinforcement Learning (2021)
- Authors/venue: Harald Bayerlein; Mirco Theile; Marco Caccamo; David Gesbert / IEEE Open Journal of the Communications Society
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: embedded physical constraints; model-predictive planning loop
- Hidden assumptions: chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 38. Task-Based Robot Grasp Planning Using Probabilistic Inference (2015)
- Authors/venue: Dan Song; Carl Henrik Ek; Kai Huebner; Danica Kragic / IEEE Transactions on Robotics
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: object/relational factorization; uncertainty or ensemble scoring; embedded physical constraints; model-predictive planning loop
- Hidden assumptions: confidence rises and falls with physical validity; objects and relations are correctly segmented and persistent; chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; action interface
- Failure modes ignored: confident but physically impossible action effects; wrong interaction edges and hidden support relations; violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 39. A Comprehensive Review of Path Planning Algorithms for Autonomous Underwater Vehicles (2020)
- Authors/venue: Madhusmita Panda; Bikramaditya Das; Bidyadhar Subudhi; Bibhuti Bhusan Pati / International Journal of Automation and Computing
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: embedded physical constraints; model-predictive planning loop
- Hidden assumptions: chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 40. Curiosity Driven Reinforcement Learning for Motion Planning on Humanoids (2014)
- Authors/venue: Mikhail Frank; Jurgen Leitner; Marijn Stollenga; Alexander Forster; Jurgen Schmidhuber / DOAJ (DOAJ: Directory of Open Access Journals)
- Problem claimed: learn an action-conditioned predictive state for planning or policy learning
- Actual mechanism introduced: latent predictive dynamics; embedded physical constraints; model-predictive planning loop
- Hidden assumptions: latent state keeps the physically actionable variables; objects and relations are correctly segmented and persistent; chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; state abstraction and rollout horizon; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; violations outside the hand-coded constraint family; latent rollouts that preserve reward while breaking physics; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: action-local triggers that name the violated physical conduit; repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 41. Decision-Theoretic Planning: Structural Assumptions and Computational Leverage (1999)
- Authors/venue: Craig Boutilier; Taraneh Dean; Steve Hanks / Journal of Artificial Intelligence Research
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: object/relational factorization; uncertainty or ensemble scoring; model-predictive planning loop
- Hidden assumptions: confidence rises and falls with physical validity; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: confident but physically impossible action effects; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; evidence that the broken assumption changes planning quality

## 42. Object and relation centric representations for push effect prediction (2024)
- Authors/venue: Ahmet E. Tekden; Aykut Erdem; Erkut Erdem; Tamim Asfour; Emre Ugur / Robotics and Autonomous Systems
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: object/relational factorization; visual rollout prediction; contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 43. A review on reinforcement learning for contact-rich robotic manipulation tasks (2022)
- Authors/venue: Inigo Elguea-Aguinaco; A. Serrano-Munoz; Dimitrios Chrysostomou; Ibai Inziarte-Hidalgo; Simon Bgh; Nestor Arana-Arexolaleiba / Robotics and Computer-Integrated Manufacturing
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 44. Roadmap for optical tweezers (2023)
- Authors/venue: Giovanni Volpe; Onofrio M. Marago; Halina RubinszteinDunlop; Giuseppe Pesce; Alexander B. Stilgoe; Giorgio Volpe; et al. / Journal of Physics Photonics
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 45. Online Planning for Collaborative Search and Rescue by Heterogeneous Robot Teams (2016)
- Authors/venue: Zoltan Beck; Luke Teacy; Alex Rogers; Nicholas R. Jennings / ePrints Soton (University of Southampton)
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: uncertainty or ensemble scoring; embedded physical constraints; model-predictive planning loop
- Hidden assumptions: confidence rises and falls with physical validity; chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: confident but physically impossible action effects; violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 46. Reinforcement learning applied to production planning and control (2022)
- Authors/venue: Ana Esteso; David Peidro; Josefa Mula; Manuel DiazMadronero / International Journal of Production Research
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: uncertainty or ensemble scoring; model-predictive planning loop
- Hidden assumptions: confidence rises and falls with physical validity; objects and relations are correctly segmented and persistent; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; action interface
- Failure modes ignored: confident but physically impossible action effects; wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; evidence that the broken assumption changes planning quality

## 47. Adaptive Motion Planning for a Collaborative Robot Based on Prediction Uncertainty to Enhance Human Safety and Work Efficiency (2019)
- Authors/venue: Akira Kanazawa; Jun Kinugawa; Kazuhiro Kosuge / IEEE Transactions on Robotics
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: uncertainty or ensemble scoring; model-predictive planning loop
- Hidden assumptions: confidence rises and falls with physical validity; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: confident but physically impossible action effects; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; evidence that the broken assumption changes planning quality

## 48. Learning Complex Dexterous Manipulation with Deep Reinforcement Learning and Demonstrations (2018)
- Authors/venue: Aravind Rajeswaran; Vikash Kumar; Abhishek Gupta; Giulia Vezzani; John Schulman; Emanuel Todorov; et al. / 
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; visual plausibility is enough to preserve action-relevant geometry; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; camera geometry and observability; action interface
- Failure modes ignored: visually small but task-breaking contact errors; wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 49. Sampling-Based Robot Motion Planning: A Review (2014)
- Authors/venue: Mohamed Elbanhawi; Milan Simic / IEEE Access
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: uncertainty or ensemble scoring; model-predictive planning loop
- Hidden assumptions: confidence rises and falls with physical validity; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: confident but physically impossible action effects; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; evidence that the broken assumption changes planning quality

## 50. Manipulation by Feel: Touch-Based Control with Deep Predictive Models (2019)
- Authors/venue: Stephen Tian; Frederik Ebert; Dinesh Jayaraman; Mayur Mudigonda; Chelsea Finn; Roberto Calandra; et al. / 
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: visual rollout prediction; contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; visual plausibility is enough to preserve action-relevant geometry; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; camera geometry and observability; action interface
- Failure modes ignored: visually small but task-breaking contact errors; wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 51. Modeling of Deformable Objects for Robotic Manipulation: A Tutorial and Review (2020)
- Authors/venue: Veronica E. Arriola-Rios; Puren Guler; Fanny Ficuciello; Danica Kragic; Bruno Siciliano; Jeremy Wyatt / Frontiers in Robotics and AI
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: model-predictive planning loop
- Hidden assumptions: objects and relations are correctly segmented and persistent; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: predictive modeling for embodied agents
- What it leaves open: evidence that the broken assumption changes planning quality

## 52. Robot Collisions: A Survey on Detection, Isolation, and Identification (2017)
- Authors/venue: Sami Haddadin; Alessandro De Luca; Alin AlbuSchaffer / IEEE Transactions on Robotics
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; action interface
- Failure modes ignored: where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 53. Reasoning with Language Model is Planning with World Model (2023)
- Authors/venue: Shibo Hao; Yi Gu; Haodi Ma; Joshua Hong; Zhen Wang; Daisy Wang; et al. / 
- Problem claimed: learn an action-conditioned predictive state for planning or policy learning
- Actual mechanism introduced: latent predictive dynamics; model-predictive planning loop
- Hidden assumptions: latent state keeps the physically actionable variables; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: state abstraction and rollout horizon; action interface
- Failure modes ignored: latent rollouts that preserve reward while breaking physics; where to repair after a violation is detected
- What it makes less novel: using predictive world models for planning
- What it leaves open: action-local triggers that name the violated physical conduit; evidence that the broken assumption changes planning quality

## 54. A Vision-Based Learning Method for Pushing Manipulation (1993)
- Authors/venue: Marcos Salganicoff; Giorgio Metta; Andrea Oddera; Giulio Sandini / Scholarly Commons (University of Pennsylvania)
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: visual rollout prediction; model-predictive planning loop; contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; visual plausibility is enough to preserve action-relevant geometry; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; camera geometry and observability; action interface
- Failure modes ignored: visually small but task-breaking contact errors; wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 55. A Metaverse: Taxonomy, Components, Applications, and Open Challenges (2022)
- Authors/venue: Sangmin Park; YoungGab Kim / IEEE Access
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: embedded physical constraints
- Hidden assumptions: chosen constraints cover the failure modes the robot will meet; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 56. A Survey of Autonomous Driving: <i>Common Practices and Emerging Technologies</i> (2020)
- Authors/venue: Ekim Yurtsever; Jacob Lambert; Alexander Carballo; Kazuya Takeda / IEEE Access
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: model-predictive planning loop
- Hidden assumptions: planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: where to repair after a violation is detected
- What it makes less novel: predictive modeling for embodied agents
- What it leaves open: evidence that the broken assumption changes planning quality

## 57. Gaussian Processes for Data-Efficient Learning in Robotics and Control (2013)
- Authors/venue: Marc Peter Deisenroth; Dieter Fox; Carl Edward Rasmussen / IEEE Transactions on Pattern Analysis and Machine Intelligence
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: uncertainty or ensemble scoring; model-predictive planning loop
- Hidden assumptions: confidence rises and falls with physical validity; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: confident but physically impossible action effects; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; evidence that the broken assumption changes planning quality

## 58. Uncertainty averse pushing with model predictive path integral control (2017)
- Authors/venue: Ermano Arruda; Michael Mathew; Marek Kopicki; Michael Mistry; Morteza Azad; Jeremy Wyatt / 
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: uncertainty or ensemble scoring; model-predictive planning loop
- Hidden assumptions: confidence rises and falls with physical validity; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: confident but physically impossible action effects; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; evidence that the broken assumption changes planning quality

## 59. Large language models for chemistry robotics (2023)
- Authors/venue: Naruki Yoshikawa; Marta Skreta; Kourosh Darvish; Sebastian Arellano-Rubach; Zhi Ji; Lasse Bjrn Kristensen; et al. / Autonomous Robots
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: embedded physical constraints; model-predictive planning loop
- Hidden assumptions: chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 60. Humanoid Robots in Aircraft Manufacturing: The Airbus Use Cases (2019)
- Authors/venue: Abderrahmane Kheddar; Maximo A. Roa; Pierre-Brice Wieber; Francois Chaumette; Fabien Spindler; Giuseppe Oriolo; et al. / IEEE Robotics & Automation Magazine
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: model-predictive planning loop; contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; action interface
- Failure modes ignored: where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 61. Safety and recommendations for TMS use in healthy subjects and patient populations, with updates on training, ethical and regulatory issues: Expert Guidelines (2020)
- Authors/venue: Simone Rossi; Andrea Antal; Sven Bestmann; Marom Bikson; Carmen C. Brewer; Jurgen Brockmoller; et al. / Clinical Neurophysiology
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: model-predictive planning loop
- Hidden assumptions: planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: where to repair after a violation is detected
- What it makes less novel: predictive modeling for embodied agents
- What it leaves open: evidence that the broken assumption changes planning quality

## 62. ChatGPT Empowered Long-Step Robot Control in Various Environments: A Case Application (2023)
- Authors/venue: Naoki Wake; Atsushi Kanehira; Kazuhiro Sasabuchi; Jun Takamatsu; Katsushi Ikeuchi / IEEE Access
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: model-predictive planning loop
- Hidden assumptions: objects and relations are correctly segmented and persistent; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: predictive modeling for embodied agents
- What it leaves open: evidence that the broken assumption changes planning quality

## 63. Planning with Noisy Probabilistic Relational Rules (2010)
- Authors/venue: T. Lang; M. Toussaint / Journal of Artificial Intelligence Research
- Problem claimed: learn an action-conditioned predictive state for planning or policy learning
- Actual mechanism introduced: object/relational factorization; latent predictive dynamics; uncertainty or ensemble scoring; model-predictive planning loop
- Hidden assumptions: latent state keeps the physically actionable variables; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: state abstraction and rollout horizon; action interface
- Failure modes ignored: latent rollouts that preserve reward while breaking physics; where to repair after a violation is detected
- What it makes less novel: using predictive world models for planning
- What it leaves open: action-local triggers that name the violated physical conduit; evidence that the broken assumption changes planning quality

## 64. Learning Robotic Manipulation through Visual Planning and Acting (2019)
- Authors/venue: Angelina Wang; Thanard Kurutach; Kara Liu; Pieter Abbeel; Aviv Tamar / 
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: visual rollout prediction; model-predictive planning loop
- Hidden assumptions: objects and relations are correctly segmented and persistent; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: predictive modeling for embodied agents
- What it leaves open: evidence that the broken assumption changes planning quality

## 65. Generative Agents: Interactive Simulacra of Human Behavior (2023)
- Authors/venue: Joon Sung Park; Joseph O'Brien; Carrie J. Cai; Meredith Ringel Morris; Percy Liang; Michael S. Bernstein / 
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: model-predictive planning loop
- Hidden assumptions: planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: where to repair after a violation is detected
- What it makes less novel: predictive modeling for embodied agents
- What it leaves open: evidence that the broken assumption changes planning quality

## 66. Let's Push Things Forward: A Survey on Robot Pushing (2020)
- Authors/venue: Jochen Stuber; Claudio Zito; Rustam Stolkin / Frontiers in Robotics and AI
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: model-predictive planning loop
- Hidden assumptions: objects and relations are correctly segmented and persistent; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: predictive modeling for embodied agents
- What it leaves open: evidence that the broken assumption changes planning quality

## 67. Non-smooth Newton Methods for Deformable Multi-body Dynamics (2019)
- Authors/venue: Miles Macklin; Kenny Erleben; Matthias Muller; Nuttapong Chentanez; Stefan Jeschke; Viktor Makoviychuk / ACM Transactions on Graphics
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; action interface
- Failure modes ignored: where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 68. Memetic Evolution for Generic Full-Body Inverse Kinematics in Robotics and Animation (2018)
- Authors/venue: Sebastian Starke; Norman Hendrich; Jianwei Zhang / IEEE Transactions on Evolutionary Computation
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: object/relational factorization; embedded physical constraints
- Hidden assumptions: objects and relations are correctly segmented and persistent; visual plausibility is enough to preserve action-relevant geometry; chosen constraints cover the failure modes the robot will meet; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; camera geometry and observability; action interface
- Failure modes ignored: visually small but task-breaking contact errors; wrong interaction edges and hidden support relations; violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 69. Haptic rendering: introductory concepts (2004)
- Authors/venue: K. Salisbury; Francois Conti; F. Barbagli / IEEE Computer Graphics and Applications
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 70. Contrastive Learning of Structured World Models (2020)
- Authors/venue: Thomas Kipf; Elise van der Pol; Max Welling / Data Archiving and Networked Services (DANS)
- Problem claimed: learn an action-conditioned predictive state for planning or policy learning
- Actual mechanism introduced: object/relational factorization; latent predictive dynamics; visual rollout prediction
- Hidden assumptions: latent state keeps the physically actionable variables; objects and relations are correctly segmented and persistent; visual plausibility is enough to preserve action-relevant geometry; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; camera geometry and observability; state abstraction and rollout horizon; action interface
- Failure modes ignored: visually small but task-breaking contact errors; wrong interaction edges and hidden support relations; latent rollouts that preserve reward while breaking physics; where to repair after a violation is detected
- What it makes less novel: using predictive world models for planning
- What it leaves open: action-local triggers that name the violated physical conduit; evidence that the broken assumption changes planning quality

## 71. Grasp quality measures: review and performance (2014)
- Authors/venue: Maximo A. Roa; Raul Suarez / Autonomous Robots
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 72. Contrastive Learning of Structured World Models (2019)
- Authors/venue: Thomas Kipf; Elise van der Pol; Max Welling / arXiv (Cornell University)
- Problem claimed: learn an action-conditioned predictive state for planning or policy learning
- Actual mechanism introduced: object/relational factorization; latent predictive dynamics; visual rollout prediction
- Hidden assumptions: latent state keeps the physically actionable variables; objects and relations are correctly segmented and persistent; visual plausibility is enough to preserve action-relevant geometry; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; camera geometry and observability; state abstraction and rollout horizon; action interface
- Failure modes ignored: visually small but task-breaking contact errors; wrong interaction edges and hidden support relations; latent rollouts that preserve reward while breaking physics; where to repair after a violation is detected
- What it makes less novel: using predictive world models for planning
- What it leaves open: action-local triggers that name the violated physical conduit; evidence that the broken assumption changes planning quality

## 73. Surprisingly Robust In-Hand Manipulation: An Empirical Study (2021)
- Authors/venue: Aditya Bhatt; Adrian Sieler; Steffen Puhlmann; Oliver Brock / 
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 74. ProgPrompt: program generation for situated robot task planning using large language models (2023)
- Authors/venue: Ishika Singh; Valts Blukis; Arsalan Mousavian; Ankit Goyal; Danfei Xu; Jonathan Tremblay; et al. / Autonomous Robots
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: embedded physical constraints; model-predictive planning loop
- Hidden assumptions: objects and relations are correctly segmented and persistent; chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 75. Survey on multi-robot manipulation of deformable objects (2019)
- Authors/venue: Rafael Herguedas; Gonzalo LopezNicolas; Rosario Aragues; Carlos Sagues / 
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: model-predictive planning loop
- Hidden assumptions: objects and relations are correctly segmented and persistent; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: predictive modeling for embodied agents
- What it leaves open: evidence that the broken assumption changes planning quality

## 76. Artificial intelligence, machine learning and deep learning in advanced robotics, a review (2023)
- Authors/venue: Mohsen Soori; Behrooz Arezoo; Roza Dastres / Cognitive Robotics
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: predictive learning objective over transitions
- Hidden assumptions: objects and relations are correctly segmented and persistent; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: predictive modeling for embodied agents
- What it leaves open: evidence that the broken assumption changes planning quality

## 77. Learning Visual Dynamics Models of Rigid Objects using Relational Inductive Biases (2019)
- Authors/venue: Fabio Ferreira; Lin Shao; Tamim Asfour; Jeannette Bohg / arXiv (Cornell University)
- Problem claimed: recognize or predict physically plausible events from observations
- Actual mechanism introduced: object/relational factorization
- Hidden assumptions: objects and relations are correctly segmented and persistent; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: visual physical-violation detection as a standalone task
- What it leaves open: bridging passive plausibility judgments to robot repair decisions; evidence that the broken assumption changes planning quality

## 78. Modeling and Planning with Macro-Actions in Decentralized POMDPs (2019)
- Authors/venue: Christopher Amato; George Konidaris; Leslie Pack Kaelbling; Jonathan P. How / Journal of Artificial Intelligence Research
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: uncertainty or ensemble scoring; model-predictive planning loop
- Hidden assumptions: confidence rises and falls with physical validity; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: confident but physically impossible action effects; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; evidence that the broken assumption changes planning quality

## 79. You Only Demonstrate Once: Category-Level Manipulation from Single Visual Demonstration (2022)
- Authors/venue: Bowen Wen; Wenzhao Lian; Kostas E. Bekris; Stefan Schaal / 
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: uncertainty or ensemble scoring
- Hidden assumptions: confidence rises and falls with physical validity; objects and relations are correctly segmented and persistent; visual plausibility is enough to preserve action-relevant geometry; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; camera geometry and observability; action interface
- Failure modes ignored: confident but physically impossible action effects; visually small but task-breaking contact errors; wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; evidence that the broken assumption changes planning quality

## 80. Fast and Feature-Complete Differentiable Physics Engine for Articulated Rigid Bodies with Contact Constraints (2021)
- Authors/venue: Keenon Werling; Dalton Omens; Sanghoon Lee; Ioannis Exarchos; Karen Liu / 
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: embedded physical constraints; contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; chosen constraints cover the failure modes the robot will meet; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; action interface
- Failure modes ignored: violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 81. RoLoMa: robust loco-manipulation for quadruped robots with arms (2023)
- Authors/venue: Henrique Ferrolho; Vladimir Ivan; Wolfgang Merkt; Ioannis Havoutis; Sethu Vijayakumar / Autonomous Robots
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: uncertainty or ensemble scoring
- Hidden assumptions: confidence rises and falls with physical validity; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: confident but physically impossible action effects; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; evidence that the broken assumption changes planning quality

## 82. A review on interaction control for contact robots through intent detection (2022)
- Authors/venue: Yanan Li; Aran Sena; Ziwei Wang; Xueyan Xing; Jan Babic; Edwin van Asseldonk; et al. / Progress in Biomedical Engineering
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: uncertainty or ensemble scoring; contact-mode or collision dynamics model
- Hidden assumptions: confidence rises and falls with physical validity; contact mode evidence is observed or inferable before action; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; action interface
- Failure modes ignored: confident but physically impossible action effects; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 83. QSAR without borders (2020)
- Authors/venue: Eugene Muratov; Jurgen Bajorath; Robert P. Sheridan; Igor V. Tetko; Dmitry Filimonov; Vladimir Poroikov; et al. / Chemical Society Reviews
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: object/relational factorization; model-predictive planning loop
- Hidden assumptions: planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: where to repair after a violation is detected
- What it makes less novel: predictive modeling for embodied agents
- What it leaves open: evidence that the broken assumption changes planning quality

## 84. Interpretable machine learning: Fundamental principles and 10 grand challenges (2022)
- Authors/venue: Cynthia Rudin; Chaofan Chen; Zhi Chen; Haiyang Huang; Lesia Semenova; Chudi Zhong / Statistics Surveys
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: embedded physical constraints
- Hidden assumptions: chosen constraints cover the failure modes the robot will meet; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 85. Autonomous robotic additive manufacturing through distributed modelfree deep reinforcement learning in computational design environments (2022)
- Authors/venue: Benjamin Felbrich; Tim Schork; Achim Menges / Construction Robotics
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: embedded physical constraints; model-predictive planning loop
- Hidden assumptions: objects and relations are correctly segmented and persistent; chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 86. Deep Visual Foresight for Planning Robot Motion (2016)
- Authors/venue: Chelsea Finn; Sergey Levine / arXiv (Cornell University)
- Problem claimed: predict future visual states for robot planning
- Actual mechanism introduced: visual rollout prediction; model-predictive planning loop
- Hidden assumptions: objects and relations are correctly segmented and persistent; visual plausibility is enough to preserve action-relevant geometry; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; camera geometry and observability; action interface
- Failure modes ignored: visually small but task-breaking contact errors; wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: predictive modeling for embodied agents
- What it leaves open: evidence that the broken assumption changes planning quality

## 87. MEMS-Based Tactile Sensors: Materials, Processes and Applications in Robotics (2022)
- Authors/venue: Ilker S. Bayer / Micromachines
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 88. A Dynamical System Approach to Motion and Force Generation in Contact Tasks (2019)
- Authors/venue: Walid Amanhoud; Mahdi Khoramshahi; Aude Billard / 
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: model-predictive planning loop; contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 89. Residual Learning From Demonstration: Adapting DMPs for Contact-Rich Manipulation (2022)
- Authors/venue: Todor Davchev; Kevin Sebastian Luck; Michael Burke; Franziska Meier; Stefan Schaal; Subramanian Ramamoorthy / IEEE Robotics and Automation Letters
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; action interface
- Failure modes ignored: where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 90. Mechanisms for Robotic Grasping and Manipulation (2020)
- Authors/venue: Vincent Babin; Clement Gosselin / Annual Review of Control Robotics and Autonomous Systems
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: model-predictive planning loop
- Hidden assumptions: objects and relations are correctly segmented and persistent; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: predictive modeling for embodied agents
- What it leaves open: evidence that the broken assumption changes planning quality

## 91. A Survey of Robot Intelligence with Large Language Models (2024)
- Authors/venue: Hyeongyo Jeong; Haechan Lee; Changwon Kim; Sungtae Shin / Applied Sciences
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: visual rollout prediction; model-predictive planning loop
- Hidden assumptions: objects and relations are correctly segmented and persistent; visual plausibility is enough to preserve action-relevant geometry; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; camera geometry and observability; action interface
- Failure modes ignored: visually small but task-breaking contact errors; wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: predictive modeling for embodied agents
- What it leaves open: evidence that the broken assumption changes planning quality

## 92. Snake Robots for Surgical Applications: A Review (2022)
- Authors/venue: Jenna Seetohul; Mahmood Shafiee / Robotics
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: model-predictive planning loop
- Hidden assumptions: planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: where to repair after a violation is detected
- What it makes less novel: predictive modeling for embodied agents
- What it leaves open: evidence that the broken assumption changes planning quality

## 93. Bayesian Gaussian Mixture Model for Robotic Policy Imitation (2019)
- Authors/venue: Emmanuel Pignat; Sylvain Calinon / IEEE Robotics and Automation Letters
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: uncertainty or ensemble scoring
- Hidden assumptions: confidence rises and falls with physical validity; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: confident but physically impossible action effects; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; evidence that the broken assumption changes planning quality

## 94. Learning deep policies for physics-based robotic manipulation in cluttered real-world environments (2021)
- Authors/venue: Wissam Bejjani / White Rose eTheses Online (University of Leeds, The University of Sheffield, University of York)
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: uncertainty or ensemble scoring; visual rollout prediction; model-predictive planning loop
- Hidden assumptions: confidence rises and falls with physical validity; objects and relations are correctly segmented and persistent; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; action interface
- Failure modes ignored: confident but physically impossible action effects; wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; evidence that the broken assumption changes planning quality

## 95. Deformable and Fragile Object Manipulation: A Review and Prospects (2025)
- Authors/venue: Yicheng Zhu; David Yang; Yangming Li / Sensors
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: embedded physical constraints; model-predictive planning loop
- Hidden assumptions: objects and relations are correctly segmented and persistent; chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 96. Deformable Object Manipulation: Learning While Doing (2020)
- Authors/venue: Dale McConachie / Deep Blue (University of Michigan)
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: embedded physical constraints; model-predictive planning loop
- Hidden assumptions: objects and relations are correctly segmented and persistent; chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 97. Efficient and Interpretable Robot Manipulation with Graph Neural Networks (2021)
- Authors/venue: Yixin Lin; Austin S. Wang; Undersander, Eric; Rai, Akshara / arXiv (Cornell University)
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: object/relational factorization; embedded physical constraints
- Hidden assumptions: objects and relations are correctly segmented and persistent; visual plausibility is enough to preserve action-relevant geometry; chosen constraints cover the failure modes the robot will meet; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; camera geometry and observability; action interface
- Failure modes ignored: visually small but task-breaking contact errors; wrong interaction edges and hidden support relations; violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 98. Multifingered Grasping Based on Multimodal Reinforcement Learning (2021)
- Authors/venue: Hongzhuo Liang; Cong Lin; Norman Hendrich; Shuang Li; Fuchun Sun; Jianwei Zhang / IEEE Robotics and Automation Letters
- Problem claimed: model contact-rich robot manipulation or control under discontinuous dynamics
- Actual mechanism introduced: contact-mode or collision dynamics model
- Hidden assumptions: contact mode evidence is observed or inferable before action; objects and relations are correctly segmented and persistent; errors can be detected by aggregate prediction quality
- Variables treated as fixed: friction/contact thresholds; object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; where to repair after a violation is detected
- What it makes less novel: learning contact dynamics for manipulation
- What it leaves open: pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality

## 99. ProgPrompt: Generating Situated Robot Task Plans using Large Language Models (2022)
- Authors/venue: Ishika Singh; Valts Blukis; Arsalan Mousavian; Ankit Goyal; Danfei Xu; Jonathan Tremblay; et al. / arXiv (Cornell University)
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: embedded physical constraints; model-predictive planning loop
- Hidden assumptions: objects and relations are correctly segmented and persistent; chosen constraints cover the failure modes the robot will meet; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: object identity and relation graph; action interface
- Failure modes ignored: wrong interaction edges and hidden support relations; violations outside the hand-coded constraint family; where to repair after a violation is detected
- What it makes less novel: post-hoc constraint checks and physics regularization
- What it leaves open: repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality

## 100. Robots That Ask For Help: Uncertainty Alignment for Large Language Model Planners (2023)
- Authors/venue: Allen Z. Ren; Anushri Dixit; A. A. Bodrova; Sumeet Singh; Stephen Tu; Noah Brown; et al. / arXiv (Cornell University)
- Problem claimed: learn predictive models or representations for embodied decision making
- Actual mechanism introduced: uncertainty or ensemble scoring; model-predictive planning loop
- Hidden assumptions: confidence rises and falls with physical validity; planner can recover from short-horizon model mistakes; errors can be detected by aggregate prediction quality
- Variables treated as fixed: action interface
- Failure modes ignored: confident but physically impossible action effects; where to repair after a violation is detected
- What it makes less novel: generic risk or uncertainty-triggered retraining
- What it leaves open: confident violation detection without relying on epistemic spread; evidence that the broken assumption changes planning quality
