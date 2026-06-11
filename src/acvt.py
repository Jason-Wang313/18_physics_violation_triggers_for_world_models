from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class ContactWorldConfig:
    n_objects: int = 5
    min_sep: float = 0.06
    step_scale: float = 0.11
    violation_eps: float = 0.014
    order_eps: float = 0.004


def action_step(force: float, cfg: ContactWorldConfig) -> float:
    return cfg.step_scale * abs(float(force))


def action_cone(
    positions: np.ndarray,
    target: int,
    direction: int,
    force: float,
    cfg: ContactWorldConfig,
) -> set[int]:
    """Objects that can be causally affected by a 1D push before execution."""
    n = cfg.n_objects
    cone = {int(target)}
    remaining = action_step(force, cfg)
    current = int(target)
    if direction > 0:
        while current + 1 < n:
            clearance = float(positions[current + 1] - positions[current] - cfg.min_sep)
            if remaining > clearance + 1e-12:
                cone.add(current + 1)
                remaining -= max(0.0, clearance)
                current += 1
            else:
                break
    else:
        while current - 1 >= 0:
            clearance = float(positions[current] - positions[current - 1] - cfg.min_sep)
            if remaining > clearance + 1e-12:
                cone.add(current - 1)
                remaining -= max(0.0, clearance)
                current -= 1
            else:
                break
    return cone


def simulate_push(
    positions: np.ndarray,
    target: int,
    direction: int,
    force: float,
    cfg: ContactWorldConfig,
) -> np.ndarray:
    """Deterministic 1D rigid-disc push with unilateral contact propagation."""
    y = np.array(positions, dtype=float, copy=True)
    signed_step = float(direction) * action_step(force, cfg)
    y[int(target)] += signed_step
    if direction > 0:
        for j in range(int(target), cfg.n_objects - 1):
            overlap = y[j] + cfg.min_sep - y[j + 1]
            if overlap > 0:
                y[j + 1] += overlap
    else:
        for j in range(int(target), 0, -1):
            overlap = y[j - 1] + cfg.min_sep - y[j]
            if overlap > 0:
                y[j - 1] -= overlap
    return y


def acvt_residuals(
    positions: np.ndarray,
    predicted_next: np.ndarray,
    target: int,
    direction: int,
    force: float,
    cfg: ContactWorldConfig,
) -> dict:
    delta = np.asarray(predicted_next, dtype=float) - np.asarray(positions, dtype=float)
    cone = action_cone(positions, target, direction, force, cfg)
    outside = [j for j in range(cfg.n_objects) if j not in cone]
    outside_motion = float(max([abs(delta[j]) for j in outside] or [0.0]))
    sign_violations = 0
    for j in cone:
        if direction > 0 and delta[j] < -cfg.violation_eps:
            sign_violations += 1
        if direction < 0 and delta[j] > cfg.violation_eps:
            sign_violations += 1
    order_gap = 0.0
    for j in range(cfg.n_objects - 1):
        order_gap = max(order_gap, float(predicted_next[j] + cfg.min_sep - predicted_next[j + 1]))
    triggered = (
        outside_motion > cfg.violation_eps
        or order_gap > cfg.order_eps
        or sign_violations > 0
    )
    return {
        "triggered": bool(triggered),
        "cone": sorted(cone),
        "outside_motion": outside_motion,
        "order_gap": order_gap,
        "sign_violations": sign_violations,
    }


def project_repair(
    positions: np.ndarray,
    predicted_next: np.ndarray,
    target: int,
    direction: int,
    force: float,
    cfg: ContactWorldConfig,
) -> np.ndarray:
    """Conservative repair: remove impossible outside-cone motion and enforce order."""
    repaired = np.array(predicted_next, dtype=float, copy=True)
    cone = action_cone(positions, target, direction, force, cfg)
    for j in range(cfg.n_objects):
        if j not in cone:
            repaired[j] = positions[j]
        else:
            delta = repaired[j] - positions[j]
            if direction > 0 and delta < 0:
                repaired[j] = positions[j]
            if direction < 0 and delta > 0:
                repaired[j] = positions[j]
    if direction > 0:
        for j in range(cfg.n_objects - 1):
            if repaired[j] + cfg.min_sep > repaired[j + 1]:
                repaired[j + 1] = repaired[j] + cfg.min_sep
    else:
        for j in range(cfg.n_objects - 1, 0, -1):
            if repaired[j - 1] + cfg.min_sep > repaired[j]:
                repaired[j - 1] = repaired[j] - cfg.min_sep
    return repaired


def feature_matrix(
    positions: np.ndarray,
    targets: np.ndarray,
    directions: np.ndarray,
    forces: np.ndarray,
    cfg: ContactWorldConfig,
) -> np.ndarray:
    positions = np.asarray(positions, dtype=float)
    targets = np.asarray(targets, dtype=int)
    directions = np.asarray(directions, dtype=float).reshape(-1, 1)
    forces = np.asarray(forces, dtype=float).reshape(-1, 1)
    n_samples = positions.shape[0]
    gaps = positions[:, 1:] - positions[:, :-1] - cfg.min_sep
    one_hot = np.zeros((n_samples, cfg.n_objects), dtype=float)
    one_hot[np.arange(n_samples), targets] = 1.0
    signed = directions * forces
    base = np.concatenate(
        [
            np.ones((n_samples, 1), dtype=float),
            positions,
            gaps,
            one_hot,
            directions,
            forces,
            signed,
            positions * signed,
            gaps * signed,
            one_hot * signed,
        ],
        axis=1,
    )
    interaction_cols = []
    for i in range(1, min(base.shape[1], 16)):
        for j in range(i, min(base.shape[1], 16)):
            interaction_cols.append((base[:, i] * base[:, j]).reshape(-1, 1))
    if interaction_cols:
        return np.concatenate([base] + interaction_cols, axis=1)
    return base


def fit_ridge(features: np.ndarray, targets: np.ndarray, ridge: float = 1e-3) -> np.ndarray:
    xtx = features.T @ features
    reg = ridge * np.eye(xtx.shape[0])
    reg[0, 0] = 0.0
    return np.linalg.solve(xtx + reg, features.T @ targets)


def predict_ridge(features: np.ndarray, weights: np.ndarray) -> np.ndarray:
    return features @ weights
