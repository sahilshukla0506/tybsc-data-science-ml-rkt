# Practical 02 — Data Frames & Basic Data Pre-processing

**Aim:** Load CSV/JSON data into Pandas DataFrames, handle missing values and outliers (Z-score & IQR), and transform data using filtering, sorting, and grouping.

## Files Included
- [`prac-02-prints.docx`](prac-02-prints.docx) — Lab printout
- [`prac-02-written.pdf`](prac-02-written.pdf) — Written theory & notes
- [`preprocessing.py`](preprocessing.py) — Clean runnable script (missing values, Z-score & IQR outliers, student CSV & car transformation exercises)

## Fixes Applied from Handout
- Replaced hardcoded Windows paths (`C:\Users\Sanjay Tiwari\...`) with self-contained DataFrames/local CSVs.
- Updated deprecated `fillna(method="pad")` / `"bfill"` calls to `ffill()` / `bfill()`.
- Corrected Z-score outlier threshold comment (`threshold = 3` vs `1`).

```bash
python3 preprocessing.py
```
