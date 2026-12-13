
from pathlib import Path
import joblib
import pandas as pd

from scipy.sparse import hstack, csr_matrix

from preprocessing import COLUMNS, DATA_DIR


BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / "models"

MODEL_PATH = MODELS_DIR / "random_forest_optimized.pkl"
ENCODER_PATH = MODELS_DIR / "encoder.pkl"


def load_model():
    """Charge le modèle optimisé et son encodeur."""

    if not MODEL_PATH.exists() or not ENCODER_PATH.exists():
        raise FileNotFoundError("Modèle ou encodeur introuvable.")

    model = joblib.load(MODEL_PATH)
    encoder = joblib.load(ENCODER_PATH)

    return model, encoder


def prepare_new_data(data, encoder):
    """Prépare les nouvelles données comme pendant l'entraînement."""

    data = data.copy()

    data = data.drop(
        columns=["label", "difficulty"],
        errors="ignore"
    )

    categorical_columns = [
        "protocol_type", "service", "flag"
    ]

    numerical_columns = [
        col for col in COLUMNS
        if col not in categorical_columns
        and col not in ["label", "difficulty"]
    ]

    missing_columns = [
        col for col in numerical_columns + categorical_columns
        if col not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Colonnes manquantes : {missing_columns}"
        )

    for col in numerical_columns:
        data[col] = pd.to_numeric(
            data[col], errors="coerce"
        )

    data[numerical_columns] = data[numerical_columns].fillna(0)

    encoded = encoder.transform(data[categorical_columns])

    X = hstack([
        csr_matrix(data[numerical_columns].values),
        encoded
    ]).tocsr()

    return X


def predict_csv(file_path):
    """Analyse un fichier CSV et retourne les prédictions."""

    model, encoder = load_model()

    data = pd.read_csv(file_path)

    X = prepare_new_data(data, encoder)

    predictions = model.predict(X)

    results = data.copy()

    results["prediction"] = [
        "Suspect" if prediction == 1 else "Normal"
        for prediction in predictions
    ]

    return results


if __name__ == "__main__":

    print("Chargement du modèle...")

    model, encoder = load_model()

    print("Modèle chargé avec succès !")

    test_file = DATA_DIR / "KDDTest+.txt"

    print("\nChargement des données de test...")

    data = pd.read_csv(
        test_file,
        sep="\t",
        header=None,
        names=COLUMNS
    )

    print("Nombre de connexions :", len(data))

    X = prepare_new_data(data, encoder)

    print("\nAnalyse des connexions...")

    predictions = model.predict(X)

    normal = (predictions == 0).sum()
    suspect = (predictions == 1).sum()

    print("\n========== RÉSULTATS ==========")
    print("Connexions normales :", normal)
    print("Connexions suspectes :", suspect)
    print("Total analysé :", len(predictions))
    print("================================")

    # Création du fichier CSV
    output_file = DATA_DIR / "KDDTest.csv"

    data.to_csv(output_file, index=False)

    print("\nFichier CSV créé :", output_file)
