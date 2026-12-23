# Practical 05 — One-Way ANOVA & Tukey HSD Post-Hoc Test

**Aim:** Compare mean exam scores across three groups (Classes A, B, C) using one-way ANOVA, and run Tukey's HSD post-hoc test to identify which pairs differ significantly.

## Files Included
- [`prac-05-prints.docx`](prac-05-prints.docx) — Lab printout
- [`anova_test.py`](anova_test.py) — Clean runnable script

## Fix Applied from Handout
- Added missing import `from statsmodels.stats.multicomp import pairwise_tukeyhsd`.

```bash
python3 anova_test.py
```
