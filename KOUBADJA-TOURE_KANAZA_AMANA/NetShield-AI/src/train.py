
from pathlib import Path
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

from preprocessing import load_data, prepare_data


# Chemins du projet
BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / "models"
MODELS_DIR.mkdir(exist_ok=True)


def train_model():
    print("Chargement des données...")

    train, test = load_data()
    X_train, X_test, y_train, y_test, encoder = prepare_data(train, test)

    print("Entraînement du modèle Random Forest...")

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        n_jobs=-1,
        class_weight="balanced"
    )

    model.fit(X_train, y_train)

    print("Évaluation du modèle...")

    predictions = model.predict(X_test)

    print("\nAccuracy :", accuracy_score(y_test, predictions))
    print("\nRapport de classification :")
    print(
        classification_report(
            y_test,
            predictions,
            labels=[0, 1],
            target_names=["Normal", "Suspect"],
            zero_division=0
        )
    )

    print("\nMatrice de confusion :")
    print(confusion_matrix(y_test, predictions, labels=[0, 1]))

    # Sauvegarder le modèle et l'encodeur
    joblib.dump(model, MODELS_DIR / "random_forest.pkl")
    joblib.dump(encoder, MODELS_DIR / "encoder.pkl")

    print("\nModèle et encodeur sauvegardés dans le dossier models !")


if __name__ == "__main__":
    train_model()
