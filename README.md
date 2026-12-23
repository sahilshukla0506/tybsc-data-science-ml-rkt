# Data Science & Machine Learning (T.Y. B.Sc. CS — Sem VI)

Course notes, statistics guides, **10 practicals** (Excel, Python/Pandas/scikit-learn, Power BI/Tableau), extracted runnable **`.py` scripts**, past Mumbai University exam papers, and Rev-16 references for **Data Science & Machine Learning** at **Seva Sadan's R. K. Talreja College of Arts, Science & Commerce** (University of Mumbai).

## Repository Structure

| Path | Description |
|---|---|
| [`notes/`](notes/) | Unit-wise notes (Unit 1: 5 PDFs, Unit 2: 5 PDFs, Unit 3: 1 PDF) |
| [`statistics/`](statistics/) | 7 focused stats PDFs (Accuracy/Precision/Recall/F1, Confusion Matrix, Z-score & IQR, Hypothesis Testing, Scaling, ANOVA, Chi-Square) |
| [`practicals/`](practicals/) | 10 organized practical folders (`practical-01`..`10`) with original `.docx`/`.pdf` handouts, cleaned `.py` scripts, and READMEs + blank cover page template |
| [`exam-resources/`](exam-resources/) | TYCS DS Unit 2 Important Questions (22 Qs), MU Paper `87008` (R-2023-24), and MU APR 2019 paper |
| [`rev-16-data-science/`](rev-16-data-science/) | Rev-16 syllabus (2018–19), compiled practicals PDF, and unique Unit 1–3 notes |
| [`references/`](references/) | External reference index & journal (credited to **B. K. Birla College, Kalyan — T.Y. BCA 2026–27 ML**) |

## Practicals Index

| # | Practical | Tools / Libraries | Folder |
|---:|---|---|---|
| 1 | Introduction to Excel (Conditional Formatting, Pivot Tables, VLOOKUP, Goal Seek) | MS Excel | [`practical-01-excel-intro/`](practicals/practical-01-excel-intro/) |
| 2 | Data Frames & Basic Data Pre-processing (CSV/JSON, Missing Values, Outliers) | `pandas`, `numpy`, `scipy`, `seaborn` | [`practical-02-dataframes-preprocessing/`](practicals/practical-02-dataframes-preprocessing/) |
| 3 | Feature Scaling & Dummification (Standardization, Normalization, One-Hot) | `pandas`, `scikit-learn` | [`practical-03-feature-scaling-dummification/`](practicals/practical-03-feature-scaling-dummification/) |
| 4 | Hypothesis Testing (One-Sample, Two-Sample & Paired t-Tests) | `scipy`, `numpy` | [`practical-04-hypothesis-testing/`](practicals/practical-04-hypothesis-testing/) |
| 5 | One-Way ANOVA & Tukey HSD Post-Hoc Test | `scipy`, `statsmodels` | [`practical-05-anova/`](practicals/practical-05-anova/) |
| 6 | Simple & Multiple Linear Regression | `scikit-learn`, `matplotlib` | [`practical-06-regression/`](practicals/practical-06-regression/) |
| 7 | Logistic Regression & Decision Tree Classification | `scikit-learn`, `pandas` | [`practical-07-logistic-regression-decision-tree/`](practicals/practical-07-logistic-regression-decision-tree/) |
| 8 | K-Means Clustering & Elbow Method | `scikit-learn`, `matplotlib` | [`practical-08-kmeans-clustering/`](practicals/practical-08-kmeans-clustering/) |
| 9 | Principal Component Analysis (PCA — Wine & Iris) | `scikit-learn`, `matplotlib` | [`practical-09-pca/`](practicals/practical-09-pca/) |
| 10 | Data Visualization & Storytelling (Global Superstore) | Power BI / Tableau / `seaborn` | [`practical-10-data-visualization/`](practicals/practical-10-data-visualization/) |

## Python Environment Setup

```bash
pip install numpy pandas scipy scikit-learn statsmodels matplotlib seaborn
```

## Deduplication & Code Fixes Applied
- **Removed 2 exact MD5 duplicate PDFs:**
  - `UNIT WISE NOTES/UNIT 3/Accuracy, Precision, Recall, F1-score (1).pdf` (identical to `statistics/accuracy-precision-recall-f1.pdf`)
  - `REV-16 DS/UNIT WISE NOTES/UNIT 3/REGRESSION.pdf` (identical to `notes/unit-2/unit-2-chap-3-regression.pdf`)
- **Fixed bugs in extracted `.py` scripts:** Variable typos (`x = StandardScaler()`), removed non-breaking spaces, fixed indentation in t-tests, added missing `pairwise_tukeyhsd` import in ANOVA, replaced removed `load_boston()` with `fetch_california_housing()`, updated deprecated `fillna(method=...)` / `ci=None`, and replaced hardcoded Windows paths with clean arguments/local filenames.
