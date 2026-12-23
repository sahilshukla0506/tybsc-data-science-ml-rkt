from scipy import stats

ALPHA = 0.05


def one_sample_ttest():
    scores = [72, 88, 64, 74, 67, 79, 85, 75, 89, 77]
    hypothesized_mean = 70
    t_stat, p_val = stats.ttest_1samp(scores, hypothesized_mean)
    print(f"[One-Sample] t = {t_stat:.4f}, p = {p_val:.4f}")
    if p_val < ALPHA:
        print("  -> Reject H0: Sample mean differs significantly from 70.")
    else:
        print("  -> Fail to reject H0: No significant difference from 70.")


def two_sample_ttest():
    group1 = [85, 95, 100, 80, 90, 97, 104, 95, 88, 92, 94, 99]
    group2 = [83, 85, 96, 92, 100, 104, 94, 95, 88, 90, 93, 94]
    t_stat, p_val = stats.ttest_ind(group1, group2)
    print(f"\n[Two-Sample] t = {t_stat:.4f}, p = {p_val:.4f}")
    if p_val < ALPHA:
        print("  -> Reject H0: Significant difference between group means.")
    else:
        print("  -> Fail to reject H0: No significant difference between group means.")


def paired_ttest():
    test1 = [85, 68, 67, 84, 98, 60, 94, 80, 94, 98, 95, 80, 85, 87, 75]
    test2 = [70, 90, 80, 89, 88, 86, 78, 87, 90, 86, 92, 94, 99, 93, 86]
    t_stat, p_val = stats.ttest_rel(test1, test2)
    print(f"\n[Paired]     t = {t_stat:.4f}, p = {p_val:.4f}")
    if p_val < ALPHA:
        print("  -> Reject H0: Significant difference before vs after remedial lectures.")
    else:
        print("  -> Fail to reject H0: No significant difference before vs after.")


if __name__ == "__main__":
    one_sample_ttest()
    two_sample_ttest()
    paired_ttest()
