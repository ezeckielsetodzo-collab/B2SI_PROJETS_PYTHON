
from pathlib import Path
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

from preprocessing import load_data, prepare_data


BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"
REPORTS_DIR.mkdir(exist_ok=True)


def compare_models():
    print("Chargement des données...")

    train, test = load_data()
    X_train, X_test, y_train, y_test, encoder = prepare_data(train, test)

    models = {
        "Random Forest": RandomForestClassifier(
            n_estimators=100,
            random_state=42,
            n_jobs=-1,
            class_weight="balanced"
        ),

        "Logistic Regression": make_pipeline(
            StandardScaler(with_mean=False),
            LogisticRegression(
                max_iter=1000,
                class_weight="balanced",
                random_state=42
            )
        )
    }

    results = []

    for name, model in models.items():
        print(f"\nEntraînement de {name}...")

        model.fit(X_train, y_train)
        predictions = model.predict(X_test)

        results.append({
            "Modèle": name,
            "Accuracy": accuracy_score(y_test, predictions),
            "Precision": precision_score(y_test, predictions, zero_division=0),
            "Recall": recall_score(y_test, predictions, zero_division=0),
            "F1-score": f1_score(y_test, predictions, zero_division=0)
        })

    results_df = pd.DataFrame(results)

    print("\n===== COMPARAISON DES MODÈLES =====")
    print(results_df.to_string(index=False))

    results_df.to_csv(
        REPORTS_DIR / "model_comparison.csv",
        index=False
    )

    print("\nRésultats enregistrés dans reports/model_comparison.csv")


if __name__ == "__main__":
    compare_models()
