from sklearn.cluster import KMeans
import matplotlib.pyplot as plt


def find_optimal_k(X):
    inertia = []
    k_range = range(1, 10)

    for k in k_range:
        model = KMeans(n_clusters=k, random_state=42)
        model.fit(X)
        inertia.append(model.inertia_)

    plt.plot(k_range, inertia, marker="o")
    plt.title("Método del Codo")
    plt.xlabel("Número de clusters")
    plt.ylabel("Inercia")
    plt.show()


def train_kmeans(X, k=3):
    model = KMeans(n_clusters=k, random_state=42)
    labels = model.fit_predict(X)
    return model, labels


def visualize_clusters(data, labels):
    plt.scatter(data["hora"], data["pasajeros"], c=labels)
    plt.xlabel("Hora")
    plt.ylabel("Pasajeros")
    plt.title("Clusters de Demanda")
    plt.show()
