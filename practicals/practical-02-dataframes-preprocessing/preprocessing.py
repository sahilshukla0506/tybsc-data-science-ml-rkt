import numpy as np
import pandas as pd
from scipy import stats


def student_preprocessing():
    data = {
        "Rollno": [1, 2, 3, 4, 5, 6, 7, 8, 9],
        "Name": ["Sudin", "Shaima", "Raina", "Paul", "Rahul", "Gopal", "Yatin", "Jim", "Nima"],
        "Age": [44, 46, 27, 38, 46, 67, 59, 36, 45],
        "Marks": [47, 86, 45, None, 45, 67, 45, 34, 32],
        "Class": ["FY", "SY", "TY", "SY", "FY", "TY", "FY", "FY", "TY"],
    }
    df = pd.DataFrame(data)
    df.to_csv("student_data.csv", index=False)
    df = pd.read_csv("student_data.csv")

    print("=== Null counts ===")
    print(df.isnull().sum())

    df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
    z = np.abs(stats.zscore(df[["Age", "Marks"]]))
    df_clean = df[(z < 3).all(axis=1)]
    print("\n=== Cleaned student data (Z < 3) ===")
    print(df_clean)


def outlier_detection_demo():
    datasets = [11, 17, 16, 15, 14, 13, 12, 256, 255, 250]
    arr = np.array(datasets)

    # Z-score method (threshold = 1.5 highlights the extreme cluster clearly)
    z_scores = (arr - arr.mean()) / arr.std()
    z_outliers = arr[np.abs(z_scores) > 1.5].tolist()
    print("\n=== Z-score outliers (|z| > 1.5) ===", z_outliers)

    # IQR method
    q1, q3 = np.percentile(sorted(datasets), [25, 75])
    iqr = q3 - q1
    lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    iqr_outliers = [x for x in datasets if x < lower or x > upper]
    print(f"=== IQR fences: [{lower:.2f}, {upper:.2f}] | Outliers: {iqr_outliers} ===")


def car_transformations():
    data = {
        "Make": ["Honda", "Honda", "Toyota", "Nissan", "Toyota", "Honda", "Ford", "Chevrolet", "Chevrolet", "Dodge", "Dodge"],
        "Model": ["Accord", "Accord", "Camry", "Altima", "Corolla", "Civic", "F-150", "Silverado", "Impala", "Charger", "Charger"],
        "Color": ["Red", "Blue", "Black", "Green", "Black", "White", "Black", "Green", "Silver", "Silver", "Silver"],
        "Mileage": [63512, 95135, 75006, 69847, 87278, 138789, 89073, 109231, 87675, 34853, 58173],
        "Sell Price": [4000, 2500, 45000, 3826, 2224, 2723, 3950, 4959, 3791, 4349, 4252],
        "Buy Price": [3000, 2000, 44000, 3000, 2100, 1900, 3000, 4500, 3500, 3500, 4000],
    }
    df = pd.DataFrame(data)
    df.to_csv("car_data.csv", index=False)
    df = pd.read_csv("car_data.csv")

    print("\n=== Cars with Buy Price >= 3000 ===")
    print(df[df["Buy Price"] >= 3000])

    print("\n=== Sorted by Buy Price (ascending) ===")
    print(df.sort_values("Buy Price"))

    print("\n=== Mean Buy Price grouped by Model ===")
    print(df.groupby("Model")["Buy Price"].mean())


if __name__ == "__main__":
    student_preprocessing()
    outlier_detection_demo()
    car_transformations()
