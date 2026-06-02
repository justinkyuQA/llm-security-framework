from sklearn.cluster import KMeans

def cluster_vectors(vectors, k=3):
    model = KMeans(n_clusters=k, n_init=10)
    labels = model.fit_predict(vectors)
    return labels.tolist()
