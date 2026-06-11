# Novelty Boundary Map

## Boundary
Existing work already covers learned dynamics, latent world models, model-predictive rollouts, object-centric physics, physical-reasoning benchmarks, uncertainty-based risk, and physics-informed constraints. A new paper cannot merely add another verifier, another uncertainty score, or another benchmark.

## Chosen Mechanism Boundary
The defensible boundary is an action-cone violation trigger: from the current robot state and the proposed action, compute the physically admissible conduit through which effects may propagate. A learned world-model transition is rejected or repaired when it predicts motion, support change, penetration, or contact transfer outside that conduit. The central object is not prediction error; it is a counterfactual certificate that the claimed effect could not have been caused by the action.

## Closest Hostile Work and Why It Does Not Close the Gap
- A survey of robot manipulation in contact (2022): pressures novelty on generic risk or uncertainty-triggered retraining; leaves open confident violation detection without relying on epistemic spread; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- VoxPoser: Composable 3D Value Maps for Robotic Manipulation with Language Models (2023): pressures novelty on post-hoc constraint checks and physics regularization; leaves open repair targets derived from action-conditioned invariants; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- Deep Dynamics Models for Learning Dexterous Manipulation (2019): pressures novelty on learning contact dynamics for manipulation; leaves open pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- Differentiable Physics and Stable Modes for Tool-Use and Manipulation Planning (2018): pressures novelty on post-hoc constraint checks and physics regularization; leaves open repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality.
- Integrating Large Language Models into Robotic Autonomy: A Review of Motion, Voice, and Training Pipelines (2025): pressures novelty on generic risk or uncertainty-triggered retraining; leaves open confident violation detection without relying on epistemic spread; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- Variable Compliance Control for Robotic Peg-in-Hole Assembly: A Deep-Reinforcement-Learning Approach (2020): pressures novelty on generic risk or uncertainty-triggered retraining; leaves open confident violation detection without relying on epistemic spread; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- ADD (2020): pressures novelty on learning contact dynamics for manipulation; leaves open pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- Relaxed-Rigidity Constraints: In-Grasp Manipulation using Purely Kinematic Trajectory Optimization (2017): pressures novelty on post-hoc constraint checks and physics regularization; leaves open repair targets derived from action-conditioned invariants; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- Mobile Robotics in Agricultural Operations: A Narrative Review on Planning Aspects (2020): pressures novelty on post-hoc constraint checks and physics regularization; leaves open action-local triggers that name the violated physical conduit; repair targets derived from action-conditioned invariants; evidence that the broken assumption changes planning quality.
- Reactive planar non-prehensile manipulation with hybrid model predictive control (2020): pressures novelty on post-hoc constraint checks and physics regularization; leaves open repair targets derived from action-conditioned invariants; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- Physically Grounded Vision-Language Models for Robotic Manipulation (2024): pressures novelty on visual physical-violation detection as a standalone task; leaves open bridging passive plausibility judgments to robot repair decisions; evidence that the broken assumption changes planning quality.
- Online Hybrid Motion Planning for Dyadic Collaborative Manipulation via Bilevel Optimization (2020): pressures novelty on learning contact dynamics for manipulation; leaves open pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- Efficient Force Control Learning System for Industrial Robots Based on Variable Impedance Control (2018): pressures novelty on generic risk or uncertainty-triggered retraining; leaves open confident violation detection without relying on epistemic spread; pre-execution checks at contact discontinuities; evidence that the broken assumption changes planning quality.
- RoboCraft: Learning to See, Simulate, and Shape Elasto-Plastic Objects with Graph Networks (2022): pressures novelty on predictive modeling for embodied agents; leaves open evidence that the broken assumption changes planning quality.
- Provably Safe and Efficient Motion Planning with Uncertain Human Dynamics (2021): pressures novelty on generic risk or uncertainty-triggered retraining; leaves open confident violation detection without relying on epistemic spread; evidence that the broken assumption changes planning quality.

## Non-Novel Claims to Avoid
- World models improve robot planning.
- Physics-informed losses improve prediction.
- Uncertainty can flag out-of-distribution states.
- Object-centric models help physical reasoning.
- Benchmarks can reveal physical-reasoning failures.

## Novel Claim Still Available
Action-conditioned invariants can identify violations that are low-error or high-confidence under a learned predictor, and the violated invariant localizes a minimal repair target before robot execution.
