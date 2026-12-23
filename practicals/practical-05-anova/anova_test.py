from scipy import stats
from statsmodels.stats.multicomp import pairwise_tukeyhsd

ALPHA = 0.05

class_a = [85, 90, 88, 82, 87]
class_b = [76, 78, 80, 81, 75]
class_c = [92, 88, 94, 89, 90]

f_stat, p_val = stats.f_oneway(class_a, class_b, class_c)
print(f"F-Statistic: {f_stat:.4f}")
print(f"P-Value:     {p_val:.6f}")

if p_val < ALPHA:
    print("Reject H0: Significant difference in mean exam scores among classes.")
    all_scores = class_a + class_b + class_c
    labels = ["A"] * len(class_a) + ["B"] * len(class_b) + ["C"] * len(class_c)
    tukey = pairwise_tukeyhsd(endog=all_scores, groups=labels, alpha=ALPHA)
    print("\nPost-hoc Tukey HSD Results:")
    print(tukey)
else:
    print("Fail to reject H0: No significant difference among class means.")
