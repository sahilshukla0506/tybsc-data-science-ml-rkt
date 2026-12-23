import matplotlib.pyplot as plt
import pandas as pd
from sklearn.datasets import load_iris, load_wine
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler


def run_pca(dataset, title):
    df = pd.DataFrame(dataset.data, columns=dataset.feature_names)
    df_scaled = StandardScaler().fit_transform(df)

    pca = PCA(n_components=2)
    pca_data = pca.fit_transform(df_scaled)
    print(f"[{title}] Explained variance ratio: {pca.explained_variance_ratio_} (total: {pca.explained_variance_ratio_.sum():.2%})")

    plt.scatter(pca_data[:, 0], pca_data[:, 1], c=dataset.target, cmap="viridis", edgecolors="k")
    plt.xlabel("Principal Component 1")
    plt.ylabel("Principal Component 2")
    plt.title(title)
    plt.show()


if __name__ == "__main__":
    run_pca(load_wine(), "PCA on Wine Dataset")
    run_pca(load_iris(), "PCA on Iris Dataset")
