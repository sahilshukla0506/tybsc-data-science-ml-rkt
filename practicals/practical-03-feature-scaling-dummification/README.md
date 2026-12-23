# Practical 03 — Feature Scaling & Dummification

**Aim:** Apply standardization (`StandardScaler`), min-max normalization (`MinMaxScaler`), and one-hot encoding (`pd.get_dummies`) to prepare features for ML models.

## Files Included
- [`prac-03-prints.docx`](prac-03-prints.docx) — Lab printout
- [`prac-03-written.pdf`](prac-03-written.pdf) — Written theory & notes
- [`feature_scaling.py`](feature_scaling.py) — Clean runnable script

## Fixes Applied from Handout
- Fixed `NameError` typo where `x = StandardScaler()` was assigned instead of `scaler_standard = StandardScaler()`.
- Replaced removed `sklearn.datasets.load_boston()` (deprecated/removed in scikit-learn 1.2+) with `fetch_california_housing()`.

```bash
python3 feature_scaling.py
```
