from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

def cluster_customers(df, features, k_range=(2,10)):
    X = df[features].dropna()
    X_scaled = StandardScaler().fit_transform(X)

    sil_scores = []
    inertias = []
    for k in range(k_range[0], k_range[1]+1):
        km = KMeans(n_clusters=k, random_state=42, n_init="auto")
        labels = km.fit_predict(X_scaled)
        sil_scores.append(silhouette_score(X_scaled, labels))
        inertias.append(km.inertia_)

    # Elbow & Silhouette
    plt.plot(range(k_range[0],k_range[1]+1), inertias, marker="o")
    plt.title("Elbow Curve")
    plt.savefig("outputs/figures/elbow_curve.png"); plt.close()

    plt.plot(range(k_range[0],k_range[1]+1), sil_scores, marker="o", color="green")
    plt.title("Silhouette Curve")
    plt.savefig("outputs/figures/silhouette_curve.png"); plt.close()

    best_k = range(k_range[0],k_range[1]+1)[sil_scores.index(max(sil_scores))]
    km = KMeans(n_clusters=best_k, random_state=42, n_init="auto")
    labels = km.fit_predict(X_scaled)
    df["Cluster"] = labels

    # PCA 2D
    pca = PCA(n_components=2)
    X2 = pca.fit_transform(X_scaled)
    plt.scatter(X2[:,0], X2[:,1], c=labels, cmap="tab10", s=30)
    plt.title("PCA 2D Clusters")
    plt.savefig("outputs/figures/pca_clusters.png"); plt.close()

    print("✅ Best K:", best_k)
    return df