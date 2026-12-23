import matplotlib.pyplot as plt
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split


def iris_simple_regression():
    iris = load_iris()
    X = iris.data[:, 2].reshape(-1, 1)  # Petal length
    y = iris.data[:, 3]                 # Petal width

    model = LinearRegression().fit(X, y)
    y_pred = model.predict(X)
    print(f"[Iris] Intercept: {model.intercept_:.4f}, Slope: {model.coef_[0]:.4f}")
    print(f"[Iris] R2: {r2_score(y, y_pred):.4f}, MSE: {mean_squared_error(y, y_pred):.4f}")

    plt.scatter(X, y, color="blue", label="Data points")
    plt.plot(X, y_pred, color="red", label="Regression line")
    plt.xlabel("Petal Length")
    plt.ylabel("Petal Width")
    plt.title("Simple Linear Regression (Iris)")
    plt.legend()
    plt.show()


def height_weight_regression():
    df = pd.DataFrame({
        "Height": [151, 174, 138, 186, 128, 136, 179, 163, 152],
        "Weight": [63, 81, 56, 91, 47, 57, 76, 72, 62],
    })
    X, y = df[["Height"]], df["Weight"]
    model = LinearRegression().fit(X, y)
    y_pred = model.predict(X)
    print(f"\n[Height-Weight] Intercept: {model.intercept_:.4f}, Slope: {model.coef_[0]:.4f}, R2: {model.score(X, y):.4f}")

    plt.scatter(X, y, color="blue", label="Data points")
    plt.plot(X, y_pred, color="red", label="Regression line")
    plt.xlabel("Height")
    plt.ylabel("Weight")
    plt.title("Height vs Weight Linear Regression")
    plt.legend()
    plt.show()


def pima_multiple_regression():
    url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv"
    columns = ["Pregnancies", "Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI", "DiabetesPedigreeFunction", "Age", "Outcome"]
    df = pd.read_csv(url, names=columns)
    X, y = df.drop("Outcome", axis=1), df["Outcome"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = LinearRegression().fit(X_train, y_train)
    y_pred = model.predict(X_test)
    print(f"\n[Pima Multiple] R2: {r2_score(y_test, y_pred):.4f}, MSE: {mean_squared_error(y_test, y_pred):.4f}")


if __name__ == "__main__":
    iris_simple_regression()
    height_weight_regression()
    pima_multiple_regression()  # requires internet access to fetch CSV
