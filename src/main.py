from preprocessing import load_data, preprocess_data
from model import find_optimal_k, train_kmeans, visualize_clusters
import os


def main():
    # 📍 Ruta dinámica (solución profesional)
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(base_path, "data", "transporte.csv")

    # 1. Cargar datos
    data = load_data(data_path)

    # 2. Preprocesar datos
    X_scaled, data_original = preprocess_data(data)

    # 3. Método del codo
    print("Calculando el mejor número de clusters...")
    find_optimal_k(X_scaled)

    # 4. Entrenar modelo
    k = 3
    model, labels = train_kmeans(X_scaled, k)

    # 5. Agregar clusters al dataset
    data_original["cluster"] = labels

    # 6. Mostrar resultados
    print("\nPrimeros datos con clusters:")
    print(data_original.head())

    # 7. Visualización
    visualize_clusters(data_original, labels)


if __name__ == "__main__":
    main()
