import pandas as pd
from sklearn import datasets
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier, export_text


def iris_logistic_regression():
    iris = datasets.load_iris()
    X = iris.data
    y_binary = (iris.target == 0).astype(int)  # Setosa vs others

    X_train, X_test, y_train, y_test = train_test_split(X, y_binary, test_size=0.3, random_state=42)
    model = LogisticRegression().fit(X_train, y_train)
    y_pred = model.predict(X_test)

    print(f"[Logistic Regression - Iris] Accuracy: {accuracy_score(y_test, y_pred):.4f}")
    print(classification_report(y_test, y_pred))


def play_tennis_decision_tree(csv_path="tennis.csv"):
    df = pd.read_csv(csv_path)
    encoders = {}
    for col in ["Outlook", "Wind", "PlayTennis"]:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        encoders[col] = le

    X = df[["Outlook", "Wind"]]
    y = df["PlayTennis"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = DecisionTreeClassifier(random_state=42).fit(X_train, y_train)
    print(f"[Decision Tree - PlayTennis] Accuracy: {accuracy_score(y_test, model.predict(X_test)) * 100:.2f}%")
    print(export_text(model, feature_names=["Outlook", "Wind"]))


def restaurant_wait_tree(csv_path="restaurant_wait.csv"):
    df = pd.read_csv(csv_path)
    df = df.apply(lambda col: col.astype("category").cat.codes)
    X, y = df.drop(columns=["Wait"]), df["Wait"]
    model = DecisionTreeClassifier(random_state=42).fit(X, y)
    print("[Decision Tree - Restaurant Wait]\n" + export_text(model, feature_names=X.columns.tolist()))


if __name__ == "__main__":
    iris_logistic_regression()
    # Provide tennis.csv / restaurant_wait.csv in the same folder to run:
    # play_tennis_decision_tree()
    # restaurant_wait_tree()
