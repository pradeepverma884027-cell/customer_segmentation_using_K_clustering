import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# Load dataset
df = pd.read_csv("data/Mall_Customers.csv")

# Select features
X = df[["Annual Income (k$)", "Spending Score (1-100)"]]

print(X.head())

# Elbow Method
wcss = []

for i in range(1, 11):
    model = KMeans(
        n_clusters=i,
        init="k-means++",
        random_state=42
    )
    model.fit(X)
    wcss.append(model.inertia_)

# Plot Elbow Curve
plt.figure(figsize=(8,5))
plt.plot(range(1,11), wcss, marker="o")
plt.title("Elbow Method")
plt.xlabel("Number of Clusters")
plt.ylabel("WCSS")
plt.grid(True)

plt.savefig("images/elbow_curve.png")
plt.show()

# ------------------------------------
# Train Final K-Means Model
# ------------------------------------
kmeans = KMeans(
    n_clusters=5,
    init="k-means++",
    random_state=42,
    n_init=10
)

clusters = kmeans.fit_predict(X)

df["Cluster"] = clusters

print(df.head())

print(kmeans.cluster_centers_)


plt.figure(figsize=(10,7))

for i in range(5):

    plt.scatter(
        X.iloc[clusters == i, 0],
        X.iloc[clusters == i, 1],
        s=100,
        label=f"Cluster {i+1}"
    )

plt.scatter(
    kmeans.cluster_centers_[:,0],
    kmeans.cluster_centers_[:,1],
    s=300,
    c="black",
    marker="X",
    label="Centroids"
)

plt.title("Customer Segmentation using K-Means")

plt.xlabel("Annual Income (k$)")

plt.ylabel("Spending Score (1-100)")

plt.legend()

plt.grid(True)

plt.savefig("images/customer_clusters.png")

plt.show()


from sklearn.metrics import silhouette_score

score = silhouette_score(X, clusters)

print(f"Silhouette Score: {score:.3f}")

# Display average values for each cluster
cluster_summary = df.groupby("Cluster")[["Annual Income (k$)", "Spending Score (1-100)"]].mean()

print("\nCluster Summary:")
print(cluster_summary)