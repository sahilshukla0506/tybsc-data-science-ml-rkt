import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler, StandardScaler


def sample_scaling():
    data = {
        "Feature1": [10, 20, 30, 40, 50],
        "Feature2": [0.1, 0.5, 1.5, 2.0, 2.5],
        "Feature3": [5, 10, 15, 20, 25],
    }
    df = pd.DataFrame(data)
    X = df[["Feature1", "Feature2", "Feature3"]]
    y = df["Feature3"]

    X_train, X_test, _, _ = train_test_split(X, y, test_size=0.2, random_state=42)

    scaler_standard = StandardScaler()
    X_train_std = scaler_standard.fit_transform(X_train)
    _ = scaler_standard.transform(X_test)

    scaler_minmax = MinMaxScaler()
    X_train_norm = scaler_minmax.fit_transform(X_train)
    _ = scaler_minmax.transform(X_test)

    print("=== Original ===\n", X)
    print("\n=== Standardized (train) ===\n", X_train_std)
    print("\n=== Normalized [0, 1] (train) ===\n", X_train_norm)


def dummification_demo():
    df = pd.DataFrame({
        "Feature1": ["A", "B", "A", "C", "B"],
        "Feature2": [10, 20, 30, 40, 50],
        "Target": [1, 0, 1, 1, 0],
    })
    df_encoded = pd.get_dummies(df, columns=["Feature1"], prefix="Feature1")
    print("\n=== One-Hot Encoded ===\n", df_encoded)


def car_dataset_scaling():
    df = pd.DataFrame({
        "Make": ["Honda", "Honda", "Toyota", "Nissan", "Toyota", "Honda", "Ford", "Chevrolet", "Chevrolet", "Dodge", "Dodge"],
        "Model": ["Accord", "Accord", "Camry", "Altima", "Corolla", "Civic", "F-150", "Silverado", "Impala", "Charger", "Charger"],
        "Mileage": [63512, 95135, 75006, 69847, 87278, 138789, 89073, 109231, 87675, 34853, 58173],
        "Sell Price": [4000, 2500, 45000, 3826, 2224, 2723, 3950, 4959, 3791, 4349, 4252],
    })
    cols = ["Mileage", "Sell Price"]
    df_norm = df.copy()
    df_norm[cols] = MinMaxScaler().fit_transform(df[cols])
    df_std = df.copy()
    df_std[cols] = StandardScaler().fit_transform(df[cols])
    print("\n=== Car Dataset Normalized ===\n", df_norm.head())
    print("\n=== Car Dataset Standardized ===\n", df_std.head())


if __name__ == "__main__":
    sample_scaling()
    dummification_demo()
    car_dataset_scaling()
