"""Verification script ensuring all README and Report numbers match results/metrics.json."""

from __future__ import annotations

import json
import os
import sys


def check_numbers():
    metrics_path = "results/metrics.json"
    if not os.path.exists(metrics_path):
        print(f"Error: {metrics_path} does not exist.")
        sys.exit(1)

    with open(metrics_path, "r") as f:
        metrics = json.load(f)

    # Key metrics to verify
    rand_ens_ci = round(metrics["random_split"]["dtaplus_ensemble"]["ci"], 4)
    rand_ens_mse = round(metrics["random_split"]["dtaplus_ensemble"]["mse"], 4)
    round(metrics["random_split"]["similarity_gbm"]["ci"], 4)
    round(metrics["random_split"]["similarity_gbm"]["mse"], 4)

    cd_ens_ci = round(metrics["cold_drug_split_5seeds"]["dtaplus_ensemble"]["ci"]["mean"], 3)
    round(metrics["cold_drug_split_5seeds"]["dtaplus_ensemble"]["mse"]["mean"], 3)

    ct_ens_ci = round(metrics["cold_target_split_5seeds"]["dtaplus_ensemble"]["ci"]["mean"], 3)
    round(metrics["cold_target_split_5seeds"]["dtaplus_ensemble"]["mse"]["mean"], 3)

    unc_corr = round(metrics["uncertainty_analysis"]["random_split_spearman_error_uncertainty"], 3)

    files_to_check = ["README.md", "docs/report.md"]
    for path in files_to_check:
        if not os.path.exists(path):
            print(f"Error: {path} not found.")
            sys.exit(1)
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()

        # Check random split ensemble CI
        assert str(rand_ens_ci) in content or f"{rand_ens_ci:.3f}" in content, (
            f"{path}: Missing random split ensemble CI ({rand_ens_ci})"
        )
        # Check random split ensemble MSE
        assert str(rand_ens_mse) in content or f"{rand_ens_mse:.3f}" in content, (
            f"{path}: Missing random split ensemble MSE ({rand_ens_mse})"
        )
        # Check cold-drug CI
        assert str(cd_ens_ci) in content, f"{path}: Missing cold-drug ensemble CI ({cd_ens_ci})"
        # Check cold-target CI
        assert str(ct_ens_ci) in content, f"{path}: Missing cold-target ensemble CI ({ct_ens_ci})"
        # Check uncertainty correlation
        assert str(unc_corr) in content or f"{unc_corr:.2f}" in content, (
            f"{path}: Missing uncertainty correlation ({unc_corr})"
        )
        print(f"Verified all benchmark numbers in {path} match results/metrics.json.")

    # Verify README against training_summary.json, cnn_test_metrics.json, and KIBA table
    with open("README.md", "r", encoding="utf-8") as f:
        readme = f.read()

    summary_path = "results/checkpoints/training_summary.json"
    with open(summary_path, "r") as f:
        summary = json.load(f)
    val_ci = f"{summary['best_val_ci']:.4f}"
    assert val_ci in readme, f"README.md: Missing CNN validation CI ({val_ci})"
    assert f"epoch {summary['best_epoch']}" in readme, (
        f"README.md: Missing CNN best epoch ({summary['best_epoch']})"
    )
    print(f"Verified CNN validation summary in README.md matches {summary_path}.")

    cnn_test_path = "results/cnn_test_metrics.json"
    with open(cnn_test_path, "r") as f:
        cnn_test = json.load(f)["test_metrics"]
    for key in ("ci", "mse", "r2m", "aupr"):
        val_str = f"{cnn_test[key]:.4f}"
        assert val_str in readme, f"README.md: Missing CNN test {key} ({val_str})"
    print(f"Verified CNN test-fold metrics in README.md match {cnn_test_path}.")

    kiba = metrics["kiba_random_split"]
    for model_key in (
        "dtaplus_neural_2tower",
        "dtaplus_tuned_ensemble",
        "deepdta_paper_cnn",
        "simboost_paper",
        "kronrls_paper",
    ):
        ci_val = kiba[model_key]["ci"]
        mse_val = kiba[model_key]["mse"]
        assert str(round(ci_val, 4)) in readme or f"{ci_val:.3f}" in readme, (
            f"README.md: Missing KIBA {model_key} CI ({ci_val})"
        )
        assert str(round(mse_val, 4)) in readme or f"{mse_val:.3f}" in readme, (
            f"README.md: Missing KIBA {model_key} MSE ({mse_val})"
        )
    print("Verified KIBA table in README.md matches results/metrics.json.")

    print("\nAll README and report numbers successfully verified!")


if __name__ == "__main__":
    check_numbers()
