import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

def plot_clusters(vectors, labels):
    reduced = PCA(n_components=2).fit_transform(vectors)

    plt.scatter(reduced[:,0], reduced[:,1], c=labels)
    plt.title("LLM Behavioral Embedding Map")
    plt.show()
