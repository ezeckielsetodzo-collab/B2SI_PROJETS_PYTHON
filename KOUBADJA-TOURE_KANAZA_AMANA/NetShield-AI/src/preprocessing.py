
from pathlib import Path
import pandas as pd
from sklearn.preprocessing import OneHotEncoder
from scipy.sparse import hstack, csr_matrix

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

COLUMNS = [
    "duration", "protocol_type", "service", "flag",
    "src_bytes", "dst_bytes", "land", "wrong_fragment",
    "urgent", "hot", "num_failed_logins", "logged_in",
    "num_compromised", "root_shell", "su_attempted",
    "num_root", "num_file_creations", "num_shells",
    "num_access_files", "num_outbound_cmds",
    "is_host_login", "is_guest_login", "count",
    "srv_count", "serror_rate", "srv_serror_rate",
    "rerror_rate", "srv_rerror_rate", "same_srv_rate",
    "diff_srv_rate", "srv_diff_host_rate",
    "dst_host_count", "dst_host_srv_count",
    "dst_host_same_srv_rate", "dst_host_diff_srv_rate",
    "dst_host_same_src_port_rate",
    "dst_host_srv_diff_host_rate",
    "dst_host_serror_rate", "dst_host_srv_serror_rate",
    "dst_host_rerror_rate", "dst_host_srv_rerror_rate",
    "label", "difficulty"
]


def load_data():
    train = pd.read_csv(
        DATA_DIR / "KDDTrain+.txt",
        sep="\t",
        header=None,
        names=COLUMNS
    )

    test = pd.read_csv(
        DATA_DIR / "KDDTest.csv",
        sep=","
    )

    # Harmoniser les colonnes
    test = test.drop(columns=["difficulty"], errors="ignore")

    return train, test



def prepare_data(train, test, encoder=None, fit_encoder=True):

    train = train.copy()
    test = test.copy()

    train = train.drop(columns=["difficulty"], errors="ignore")
    test = test.drop(columns=["difficulty"], errors="ignore")

    train["label"] = train["label"].astype(str).str.strip().str.lower()
    test["label"] = test["label"].astype(str).str.strip().str.lower()

    y_train = (train["label"] != "normal").astype(int)
    y_test = (test["label"] != "normal").astype(int)

    X_train = train.drop(columns=["label"])
    X_test = test.drop(columns=["label"])

    categorical_columns = [
        "protocol_type", "service", "flag"
    ]

    numerical_columns = [
        col for col in X_train.columns
        if col not in categorical_columns
    ]

    print("\nVérification des colonnes numériques :")

    for col in numerical_columns:
        X_train[col] = pd.to_numeric(X_train[col], errors="coerce")
        X_test[col] = pd.to_numeric(X_test[col], errors="coerce")

        if X_train[col].isna().any() or X_test[col].isna().any():
            print(f"Attention : valeurs manquantes dans {col}")

    X_train[numerical_columns] = X_train[numerical_columns].fillna(0)
    X_test[numerical_columns] = X_test[numerical_columns].fillna(0)

    if encoder is None:
        encoder = OneHotEncoder(
            handle_unknown="ignore",
            sparse_output=True
        )

    if fit_encoder:
        train_encoded = encoder.fit_transform(
            X_train[categorical_columns]
        )
    else:
        train_encoded = encoder.transform(
            X_train[categorical_columns]
        )

    test_encoded = encoder.transform(
        X_test[categorical_columns]
    )

    X_train_final = hstack([
        csr_matrix(X_train[numerical_columns].values),
        train_encoded
    ]).tocsr()

    X_test_final = hstack([
        csr_matrix(X_test[numerical_columns].values),
        test_encoded
    ]).tocsr()

    return (
        X_train_final,
        X_test_final,
        y_train,
        y_test,
        encoder
    )


if __name__ == "__main__":

    print("Chargement des données...")

    train, test = load_data()

    print("Prétraitement en cours...")

    X_train, X_test, y_train, y_test, encoder = prepare_data(
        train, test
    )

    print("\n===== VÉRIFICATION =====")
    print("Données d'entraînement :", X_train.shape)
    print("Données de test :", X_test.shape)
    print("Nombre de catégories :", len(encoder.categories_))
    print("Encodeur opérationnel :", encoder is not None)

    print("\nPrétraitement terminé avec succès !")
