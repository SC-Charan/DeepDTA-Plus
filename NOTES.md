# DeepDTA-Plus — Audit & Cleanup Tasks

## Prioritized Tasks (Results Integrity & Reproducibility First)
1. [x] Evaluate the trained `deepdta_cnn_best.pt` checkpoint on the official Davis test fold and record test-fold CI, MSE, $r_m^2$, and AUPR in `results/metrics.json` and `README.md`.
2. [x] Extend `scripts/check_readme_numbers.py` to also verify the KIBA benchmark table and `results/checkpoints/training_summary.json` CNN numbers against `README.md`.
3. Add a reproducibility section to `README.md` documenting `pip install -e .`, `scripts/fetch_data.sh`, training/evaluation commands, and random seed (`42`).
4. [x] Add an explicit `is_mock` / `engine_mode` field to `PredictionResult` in `frontend/lib/api.ts` and display a per-result mock badge whenever `generateMockPrediction()` is used.
5. Add unit tests in `tests/` covering `SimilarityGBM`, `DTAEnsemble`, and `uncertainty.py`.
6. Remove or consolidate duplicate root wrappers (`data_loader.py`, `evaluate.py`, `train.py`, `models/__init__.py`) and the three identical `127 KB` HTML copies (`index.html`, `frontend/public/app.html`, `frontend/public/demo.html`).
7. Add `LICENSE` and `CITATION.cff` files at the repository root attributing DeepDTA (Öztürk et al., 2018), Davis, and KIBA.
8. Check `index.html`, `frontend/public/app.html`, and `frontend/public/demo.html` for the same silent mock fallback and label it.
9. Update saved history entries without a `source` field to show as "source unknown".
