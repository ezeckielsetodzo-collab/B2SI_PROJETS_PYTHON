
from pathlib import Path
import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import RandomizedSearchCV
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

from preprocessing import load_data, prepare_data


# Chemins du projet
BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / "models"
REPORTS_DIR = BASE_DIR / "reports"

MODELS_DIR.mkdir(exist_ok=True)
REPORTS_DIR.mkdir(exist_ok=True)


def optimize_model():

    print("Chargement des données...")

    train, test = load_data()

    X_train, X_test, y_train, y_test, encoder = prepare_data(
        train, test
    )

    print("\nPréparation de la recherche des meilleurs paramètres...")

    model = RandomForestClassifier(
        random_state=42,
        class_weight="balanced",
        n_jobs=-1
    )

    parameters = {
        "n_estimators": [100, 150],
        "max_depth": [None, 20, 30],
        "min_samples_split": [2, 5, 10],
        "min_samples_leaf": [1, 2, 4],
        "max_features": ["sqrt", 0.5]
    }

    search = RandomizedSearchCV(
        estimator=model,
        param_distributions=parameters,
        n_iter=6,
        scoring="recall",
        cv=3,
        random_state=42,
        n_jobs=1,
        verbose=2
    )

    print("\nOptimisation en cours...")

    search.fit(X_train, y_train)

    best_model = search.best_estimator_

    print("\nMeilleurs paramètres trouvés :")
    print(search.best_params_)

    print("\nÉvaluation sur les données de test...")

    predictions = best_model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions)
    recall = recall_score(y_test, predictions)
    f1 = f1_score(y_test, predictions)

    print("\n===== RÉSULTATS DU MODÈLE OPTIMISÉ =====")

    print(f"Accuracy  : {accuracy:.4f}")
    print(f"Precision : {precision:.4f}")
    print(f"Recall    : {recall:.4f}")
    print(f"F1-score  : {f1:.4f}")

    print("\nRapport de classification:")

    print(
        classification_report(
            y_test,
            predictions,
            target_names=["Normal", "Suspect"]
        )
    )

    print("\nMatrice de confusion:")

    print(
        confusion_matrix(
            y_test,
            predictions
        )
    )

    # Sauvegarder le modèle optimisé
    best_model.set_params(n_jobs=-1)

    joblib.dump(
        best_model,
        MODELS_DIR / "random_forest_optimized.pkl"
    )

    joblib.dump(
        encoder,
        MODELS_DIR / "encoder.pkl"
    )

    # Enregistrer les résultats
    results = pd.DataFrame([{
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1-score": f1
    }])

    results.to_csv(
        REPORTS_DIR / "optimized_model_results.csv",
        index=False
    )

    print("\nModèle optimisé sauvegardé avec succès !")
    print("Résultats enregistrés dans le dossier reports.")


if __name__ == "__main__":
    optimize_model()
