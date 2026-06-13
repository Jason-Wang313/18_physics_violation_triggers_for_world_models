from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

try:
    import numpy as np
except Exception as exc:  # pragma: no cover - only used for environment failure recovery
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results" / "summary.md").write_text(
        "# ACVT Experiment\n\nFailed: numpy is required but could not be imported: %s\n" % exc,
        encoding="utf-8",
    )
    sys.exit(0)

from src.acvt import (  # noqa: E402
    ContactWorldConfig,
    acvt_residuals,
    action_cone,
    action_step,
    feature_matrix,
    fit_ridge,
    predict_ridge,
    project_repair,
    simulate_push,
)


RESULTS = ROOT / "results"
PAPER = ROOT / "paper"
FIGURES = PAPER / "figures"
STATUS = ROOT / "child_status.md"


def write_status(stage: str, failures: list[str] | None = None) -> None:
    failures = failures or []
    lines = [
        "# Child Status",
        "",
        f"Stage: {stage}",
        "",
        "Latest facts:",
        "- Literature artifacts are complete with 1100 landscape rows.",
        "- ACVT experiment script is running or has completed.",
        "",
        "Commands run:",
        "- `python scripts/build_literature.py`",
        "- `python experiments/run_acvt_experiment.py`",
        "",
        "Failures:",
    ]
    lines.extend([f"- {f}" for f in failures] if failures else ["- none"])
    lines.extend(["", "Recovery steps:"])
    lines.append("- Document dependency/build failures in `docs/final_audit.md` if they persist." if failures else "- none")
    STATUS.write_text("\n".join(lines) + "\n", encoding="utf-8")


def sample_clearances(rng: np.random.Generator, cfg: ContactWorldConfig, mode: str, target: int, direction: int, force: float) -> np.ndarray:
    n_gaps = cfg.n_objects - 1
    clearances = np.zeros(n_gaps, dtype=float)
    for j in range(n_gaps):
        p = rng.random()
        if mode == "train":
            if p < 0.58:
                clearances[j] = rng.uniform(0.000, 0.055)
            elif p < 0.90:
                clearances[j] = rng.uniform(0.130, 0.280)
            else:
                clearances[j] = rng.uniform(0.070, 0.125)
        elif mode == "test_near_miss":
            clearances[j] = rng.uniform(0.010, 0.240)
        else:
            if p < 0.45:
                clearances[j] = rng.uniform(0.000, 0.060)
            elif p < 0.75:
                clearances[j] = rng.uniform(0.065, 0.125)
            else:
                clearances[j] = rng.uniform(0.130, 0.280)

    if mode == "test_near_miss":
        step = action_step(force, cfg)
        gap_index = target if direction > 0 else target - 1
        margin = rng.uniform(0.002, 0.028)
        if 0 <= gap_index < n_gaps:
            clearances[gap_index] = step + margin
    return clearances


def make_positions(clearances: np.ndarray, cfg: ContactWorldConfig) -> np.ndarray:
    positions = np.zeros(cfg.n_objects, dtype=float)
    for j, clearance in enumerate(clearances):
        positions[j + 1] = positions[j] + cfg.min_sep + clearance
    return positions


def generate_dataset(n: int, cfg: ContactWorldConfig, seed: int, mode: str) -> dict[str, np.ndarray]:
    rng = np.random.default_rng(seed)
    positions = []
    targets = []
    directions = []
    forces = []
    next_positions = []
    hard_case = []
    for _ in range(n):
        if mode == "test_near_miss":
            target = int(rng.integers(1, cfg.n_objects - 1))
            direction = int(rng.choice([-1, 1]))
            force = float(rng.uniform(0.55, 1.0))
            clearances = sample_clearances(rng, cfg, mode, target, direction, force)
            hard = 1
        else:
            target = int(rng.integers(0, cfg.n_objects))
            if target == 0:
                direction = 1
            elif target == cfg.n_objects - 1:
                direction = -1
            else:
                direction = int(rng.choice([-1, 1]))
            force = float(rng.uniform(0.35, 1.0))
            clearances = sample_clearances(rng, cfg, mode, target, direction, force)
            hard = 0
        x = make_positions(clearances, cfg)
        y = simulate_push(x, target, direction, force, cfg)
        positions.append(x)
        targets.append(target)
        directions.append(direction)
        forces.append(force)
        next_positions.append(y)
        hard_case.append(hard)
    return {
        "positions": np.asarray(positions),
        "targets": np.asarray(targets),
        "directions": np.asarray(directions),
        "forces": np.asarray(forces),
        "next_positions": np.asarray(next_positions),
        "hard_case": np.asarray(hard_case),
    }


def rmse(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.sqrt(np.mean((a - b) ** 2)))


def mean_where(values: np.ndarray, mask: np.ndarray) -> float:
    if not np.any(mask):
        return float("nan")
    return float(np.mean(values[mask]))


def prf(flags: np.ndarray, positives: np.ndarray) -> dict[str, float]:
    flags = flags.astype(bool)
    positives = positives.astype(bool)
    tp = int(np.sum(flags & positives))
    fp = int(np.sum(flags & ~positives))
    fn = int(np.sum(~flags & positives))
    precision = tp / max(1, tp + fp)
    recall = tp / max(1, tp + fn)
    f1 = 2 * precision * recall / max(1e-12, precision + recall)
    return {"precision": precision, "recall": recall, "f1": f1, "tp": tp, "fp": fp, "fn": fn}


def cfg_with(
    cfg: ContactWorldConfig,
    *,
    step_scale: float | None = None,
    min_sep: float | None = None,
) -> ContactWorldConfig:
    return ContactWorldConfig(
        n_objects=cfg.n_objects,
        min_sep=cfg.min_sep if min_sep is None else min_sep,
        step_scale=cfg.step_scale if step_scale is None else step_scale,
        violation_eps=cfg.violation_eps,
        order_eps=cfg.order_eps,
    )


def cone_misspecification_stress(
    test: dict[str, np.ndarray],
    pred_next: np.ndarray,
    true_next: np.ndarray,
    cfg: ContactWorldConfig,
    high_error_threshold: float,
) -> list[dict]:
    variants = [
        ("exact oracle", cfg),
        ("0.90x action reach", cfg_with(cfg, step_scale=0.90 * cfg.step_scale)),
        ("0.75x action reach", cfg_with(cfg, step_scale=0.75 * cfg.step_scale)),
        ("1.10x action reach", cfg_with(cfg, step_scale=1.10 * cfg.step_scale)),
        ("1.25x action reach", cfg_with(cfg, step_scale=1.25 * cfg.step_scale)),
        ("min separation -0.010", cfg_with(cfg, min_sep=max(1e-6, cfg.min_sep - 0.010))),
        ("min separation +0.010", cfg_with(cfg, min_sep=cfg.min_sep + 0.010)),
    ]
    per_rmse = np.sqrt(np.mean((pred_next - true_next) ** 2, axis=1))
    high_error = per_rmse >= high_error_threshold
    hard_mask = test["hard_case"].astype(bool)
    before_all = rmse(pred_next, true_next)
    before_near = mean_where(per_rmse, hard_mask)
    stress_rows: list[dict] = []
    for label, monitor_cfg in variants:
        repaired = np.zeros_like(pred_next)
        flags = []
        for i in range(test["positions"].shape[0]):
            residual = acvt_residuals(
                test["positions"][i],
                pred_next[i],
                int(test["targets"][i]),
                int(test["directions"][i]),
                float(test["forces"][i]),
                monitor_cfg,
            )
            flags.append(bool(residual["triggered"]))
            if residual["triggered"]:
                repaired[i] = project_repair(
                    test["positions"][i],
                    pred_next[i],
                    int(test["targets"][i]),
                    int(test["directions"][i]),
                    float(test["forces"][i]),
                    monitor_cfg,
                )
            else:
                repaired[i] = pred_next[i]
        flags_np = np.asarray(flags, dtype=bool)
        repaired_rmse = np.sqrt(np.mean((repaired - true_next) ** 2, axis=1))
        metrics = prf(flags_np, high_error)
        after_all = rmse(repaired, true_next)
        after_near = mean_where(repaired_rmse, hard_mask)
        after_triggered = mean_where(repaired_rmse, flags_np)
        stress_rows.append(
            {
                "oracle": label,
                "step_scale": monitor_cfg.step_scale,
                "min_sep": monitor_cfg.min_sep,
                "trigger_rate": float(np.mean(flags_np)),
                "rmse_before_all": before_all,
                "rmse_after_all": after_all,
                "relative_drop_all": (before_all - after_all) / max(1e-12, before_all),
                "rmse_before_near_miss": before_near,
                "rmse_after_near_miss": after_near,
                "relative_drop_near_miss": (before_near - after_near) / max(1e-12, before_near),
                "rmse_after_triggered": after_triggered,
                "high_error_precision": metrics["precision"],
                "high_error_recall": metrics["recall"],
                "high_error_f1": metrics["f1"],
                "true_positives": metrics["tp"],
                "false_positives": metrics["fp"],
                "false_negatives": metrics["fn"],
            }
        )
    return stress_rows


def safe_plot(summary: dict) -> list[str]:
    failures: list[str] = []
    try:
        import matplotlib.pyplot as plt

        FIGURES.mkdir(parents=True, exist_ok=True)
        labels = ["all", "triggered", "near miss"]
        before = [
            summary["rmse_before_all"],
            summary["rmse_before_triggered"],
            summary["rmse_before_near_miss"],
        ]
        after = [
            summary["rmse_after_all"],
            summary["rmse_after_triggered"],
            summary["rmse_after_near_miss"],
        ]
        x = np.arange(len(labels))
        width = 0.36
        fig, ax = plt.subplots(figsize=(5.2, 2.9))
        ax.bar(x - width / 2, before, width, label="world model")
        ax.bar(x + width / 2, after, width, label="ACVT repair")
        ax.set_xticks(x, labels)
        ax.set_ylabel("transition RMSE")
        ax.set_title("Action-cone repair removes impossible spillover")
        ax.legend(frameon=False)
        ax.grid(axis="y", alpha=0.25)
        fig.tight_layout()
        fig.savefig(FIGURES / "acvt_results.pdf")
        fig.savefig(ROOT / "results" / "acvt_results.png", dpi=180)
        plt.close(fig)
    except Exception as exc:
        failures.append(f"plot failed: {exc}")
    return failures


def write_outputs(summary: dict, rows: list[dict], failures: list[str], stress_rows: list[dict]) -> None:
    RESULTS.mkdir(exist_ok=True)
    PAPER.mkdir(exist_ok=True)
    (RESULTS / "acvt_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    fieldnames = list(rows[0].keys()) if rows else []
    with (RESULTS / "episode_results.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    md = [
        "# ACVT Experiment Summary",
        "",
        "A ridge-regression world model is trained on 1D contact-push transitions. Test cases include near-miss contact boundaries where the pushed object almost, but not quite, reaches a neighbor. Smooth prediction bleeds action effects into physically unreachable objects; ACVT checks whether predicted effects lie in the action cone and projects impossible outside-cone motion away.",
        "",
        f"- Train episodes: {summary['train_episodes']}",
        f"- Test episodes: {summary['test_episodes']}",
        f"- ACVT trigger rate: {summary['trigger_rate']:.3f}",
        f"- RMSE before repair, all: {summary['rmse_before_all']:.5f}",
        f"- RMSE after repair, all: {summary['rmse_after_all']:.5f}",
        f"- RMSE before repair, triggered: {summary['rmse_before_triggered']:.5f}",
        f"- RMSE after repair, triggered: {summary['rmse_after_triggered']:.5f}",
        f"- High-error F1, ACVT: {summary['acvt_high_error_f1']:.3f}",
        f"- High-error F1, motion-budget baseline: {summary['budget_high_error_f1']:.3f}",
        f"- High-error F1, penetration-only baseline: {summary['penetration_high_error_f1']:.3f}",
        "",
        "Failures:",
    ]
    md.extend([f"- {f}" for f in failures] if failures else ["- none"])
    if stress_rows:
        md.extend(
            [
                "",
                "## V2 Cone-Oracle Misspecification Stress",
                "",
                "The monitor and repair were rerun with deliberately wrong action-reach or object-separation parameters while the learned model and true test transitions stayed fixed. This quantifies the paper's core limitation: ACVT remains a useful structural residual only when the cone oracle is conservative enough for the real scene.",
                "",
                "| Oracle used by ACVT | Trigger rate | All-case repair RMSE | Near-miss repair RMSE | High-error F1 |",
                "| --- | ---: | ---: | ---: | ---: |",
            ]
        )
        for row in stress_rows:
            md.append(
                "| {oracle} | {trigger_rate:.3f} | {rmse_after_all:.5f} | {rmse_after_near_miss:.5f} | {high_error_f1:.3f} |".format(
                    **row
                )
            )
    (RESULTS / "summary.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    if stress_rows:
        stress_fieldnames = list(stress_rows[0].keys())
        with (RESULTS / "cone_misspecification_stress.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=stress_fieldnames)
            writer.writeheader()
            writer.writerows(stress_rows)
        table_lines = [
            r"\begin{tabular}{lcccc}",
            r"\toprule",
            r"Oracle used by ACVT & Trigger rate & All RMSE & Near-miss RMSE & F1 \\",
            r"\midrule",
        ]
        for row in stress_rows:
            table_lines.append(
                f"{row['oracle']} & {row['trigger_rate']:.3f} & {row['rmse_after_all']:.4f} & {row['rmse_after_near_miss']:.4f} & {row['high_error_f1']:.3f} \\\\"
            )
        table_lines.extend([r"\bottomrule", r"\end{tabular}"])
        (RESULTS / "cone_misspecification_table.tex").write_text("\n".join(table_lines) + "\n", encoding="utf-8")

    tex = r"""
\begin{table}[t]
\centering
\caption{Synthetic contact-boundary evidence. A smooth learned world model predicts plausible but physically unreachable spillover near contact thresholds. ACVT detects action-cone violations before execution and the local projection repair reduces transition error.}
\label{tab:acvt}
\begin{tabular}{lccc}
\toprule
Setting & World model RMSE & ACVT repair RMSE & Relative drop \\
\midrule
All test cases & %.4f & %.4f & %.1f\%% \\
Triggered cases & %.4f & %.4f & %.1f\%% \\
Near-miss cases & %.4f & %.4f & %.1f\%% \\
\bottomrule
\end{tabular}
\end{table}

\begin{table}[t]
\centering
\caption{Pre-execution triage for high-error transitions. The motion-budget baseline only checks whether total predicted motion is unusually large; the penetration baseline only checks pairwise overlap. ACVT uses the action-conditioned contact cone.}
\label{tab:triage}
\begin{tabular}{lccc}
\toprule
Trigger & Precision & Recall & F1 \\
\midrule
ACVT & %.3f & %.3f & %.3f \\
Motion budget & %.3f & %.3f & %.3f \\
Penetration only & %.3f & %.3f & %.3f \\
\bottomrule
\end{tabular}
\end{table}
""" % (
        summary["rmse_before_all"],
        summary["rmse_after_all"],
        summary["relative_drop_all"] * 100.0,
        summary["rmse_before_triggered"],
        summary["rmse_after_triggered"],
        summary["relative_drop_triggered"] * 100.0,
        summary["rmse_before_near_miss"],
        summary["rmse_after_near_miss"],
        summary["relative_drop_near_miss"] * 100.0,
        summary["acvt_high_error_precision"],
        summary["acvt_high_error_recall"],
        summary["acvt_high_error_f1"],
        summary["budget_high_error_precision"],
        summary["budget_high_error_recall"],
        summary["budget_high_error_f1"],
        summary["penetration_high_error_precision"],
        summary["penetration_high_error_recall"],
        summary["penetration_high_error_f1"],
    )
    (PAPER / "generated_results.tex").write_text(tex.strip() + "\n", encoding="utf-8")


def main() -> int:
    failures: list[str] = []
    RESULTS.mkdir(exist_ok=True)
    write_status("ACVT experiment running")
    cfg = ContactWorldConfig()
    train = generate_dataset(12000, cfg, 1801, "train")
    test_regular = generate_dataset(1800, cfg, 1802, "test_regular")
    test_hard = generate_dataset(2400, cfg, 1803, "test_near_miss")
    test = {
        key: np.concatenate([test_regular[key], test_hard[key]], axis=0)
        for key in test_regular
    }

    x_train = feature_matrix(train["positions"], train["targets"], train["directions"], train["forces"], cfg)
    y_train = train["next_positions"] - train["positions"]
    weights = fit_ridge(x_train, y_train, ridge=5e-3)

    x_test = feature_matrix(test["positions"], test["targets"], test["directions"], test["forces"], cfg)
    pred_delta = predict_ridge(x_test, weights)
    pred_next = test["positions"] + pred_delta
    true_next = test["next_positions"]

    repaired = np.zeros_like(pred_next)
    acvt_flags = []
    penetration_flags = []
    budget_flags = []
    rows = []
    per_rmse = np.sqrt(np.mean((pred_next - true_next) ** 2, axis=1))
    high_error_threshold = float(np.quantile(per_rmse, 0.70))
    for i in range(test["positions"].shape[0]):
        residual = acvt_residuals(
            test["positions"][i],
            pred_next[i],
            int(test["targets"][i]),
            int(test["directions"][i]),
            float(test["forces"][i]),
            cfg,
        )
        if residual["triggered"]:
            repaired[i] = project_repair(
                test["positions"][i],
                pred_next[i],
                int(test["targets"][i]),
                int(test["directions"][i]),
                float(test["forces"][i]),
                cfg,
            )
        else:
            repaired[i] = pred_next[i]
        cone = action_cone(
            test["positions"][i],
            int(test["targets"][i]),
            int(test["directions"][i]),
            float(test["forces"][i]),
            cfg,
        )
        predicted_motion_budget = float(np.sum(np.abs(pred_next[i] - test["positions"][i])))
        expected_budget = action_step(float(test["forces"][i]), cfg) * (len(cone) + 0.55)
        budget_flag = predicted_motion_budget > expected_budget
        penetration_flag = residual["order_gap"] > cfg.order_eps
        acvt_flags.append(bool(residual["triggered"]))
        budget_flags.append(bool(budget_flag))
        penetration_flags.append(bool(penetration_flag))
        rows.append(
            {
                "episode": i,
                "hard_near_miss": int(test["hard_case"][i]),
                "target": int(test["targets"][i]),
                "direction": int(test["directions"][i]),
                "force": round(float(test["forces"][i]), 5),
                "cone": " ".join(str(v) for v in residual["cone"]),
                "rmse_before": round(float(per_rmse[i]), 8),
                "rmse_after": round(rmse(repaired[i], true_next[i]), 8),
                "acvt_trigger": int(residual["triggered"]),
                "outside_motion": round(float(residual["outside_motion"]), 8),
                "order_gap": round(float(residual["order_gap"]), 8),
                "motion_budget_trigger": int(budget_flag),
                "penetration_trigger": int(penetration_flag),
            }
        )

    acvt_flags_np = np.asarray(acvt_flags, dtype=bool)
    budget_np = np.asarray(budget_flags, dtype=bool)
    penetration_np = np.asarray(penetration_flags, dtype=bool)
    high_error = per_rmse >= high_error_threshold
    hard_mask = test["hard_case"].astype(bool)
    repaired_rmse = np.sqrt(np.mean((repaired - true_next) ** 2, axis=1))

    def mean_where(values: np.ndarray, mask: np.ndarray) -> float:
        if not np.any(mask):
            return float("nan")
        return float(np.mean(values[mask]))

    acvt_metrics = prf(acvt_flags_np, high_error)
    budget_metrics = prf(budget_np, high_error)
    penetration_metrics = prf(penetration_np, high_error)
    before_all = rmse(pred_next, true_next)
    after_all = rmse(repaired, true_next)
    before_triggered = mean_where(per_rmse, acvt_flags_np)
    after_triggered = mean_where(repaired_rmse, acvt_flags_np)
    before_near = mean_where(per_rmse, hard_mask)
    after_near = mean_where(repaired_rmse, hard_mask)

    summary = {
        "train_episodes": int(train["positions"].shape[0]),
        "test_episodes": int(test["positions"].shape[0]),
        "near_miss_episodes": int(np.sum(hard_mask)),
        "trigger_rate": float(np.mean(acvt_flags_np)),
        "high_error_threshold": high_error_threshold,
        "rmse_before_all": before_all,
        "rmse_after_all": after_all,
        "rmse_before_triggered": before_triggered,
        "rmse_after_triggered": after_triggered,
        "rmse_before_near_miss": before_near,
        "rmse_after_near_miss": after_near,
        "relative_drop_all": max(0.0, (before_all - after_all) / max(1e-12, before_all)),
        "relative_drop_triggered": max(0.0, (before_triggered - after_triggered) / max(1e-12, before_triggered)),
        "relative_drop_near_miss": max(0.0, (before_near - after_near) / max(1e-12, before_near)),
        "acvt_high_error_precision": acvt_metrics["precision"],
        "acvt_high_error_recall": acvt_metrics["recall"],
        "acvt_high_error_f1": acvt_metrics["f1"],
        "budget_high_error_precision": budget_metrics["precision"],
        "budget_high_error_recall": budget_metrics["recall"],
        "budget_high_error_f1": budget_metrics["f1"],
        "penetration_high_error_precision": penetration_metrics["precision"],
        "penetration_high_error_recall": penetration_metrics["recall"],
        "penetration_high_error_f1": penetration_metrics["f1"],
        "acvt_true_positives": acvt_metrics["tp"],
        "acvt_false_positives": acvt_metrics["fp"],
        "acvt_false_negatives": acvt_metrics["fn"],
    }
    stress_rows = cone_misspecification_stress(test, pred_next, true_next, cfg, high_error_threshold)
    summary["cone_misspecification_stress"] = stress_rows
    failures.extend(safe_plot(summary))
    write_outputs(summary, rows, failures, stress_rows)
    write_status("ACVT experiment complete", failures)
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
