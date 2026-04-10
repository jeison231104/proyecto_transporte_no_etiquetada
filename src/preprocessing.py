import pandas as pd
from sklearn.preprocessing import StandardScaler


def load_data(path):
    data = pd.read_csv(path)
    return data


def preprocess_data(data):
    features = ["hora", "pasajeros", "tiempo_espera", "dia_semana", "clima"]

    X = data[features]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    return X_scaled, data
