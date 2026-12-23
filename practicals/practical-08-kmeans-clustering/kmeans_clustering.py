import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs

data, _ = make_blobs(n_samples=300, centers=4, random_state=42)

# Elbow method
inertias = [KMeans(n_clusters=k, n_init="auto", random_state=42).fit(data).inertia_ for k in range(1, 11)]
plt.plot(range(1, 11), inertias, marker="o")
plt.xlabel("Number of Clusters (k)")
plt.ylabel("Inertia")
plt.title("Elbow Method")
plt.show()

# Fit K-Means with k=4
kmeans = KMeans(n_clusters=4, n_init="auto", random_state=42)
labels = kmeans.fit_predict(data)

plt.scatter(data[:, 0], data[:, 1], c=labels, cmap="viridis", edgecolors="k", s=50)
plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1], c="red", marker="X", s=200, label="Centroids")
plt.legend()
plt.title("K-Means Clustering (k=4)")
plt.show()

for i, center in enumerate(kmeans.cluster_centers_, start=1):
    print(f"Cluster {i} Centroid: {center}")
