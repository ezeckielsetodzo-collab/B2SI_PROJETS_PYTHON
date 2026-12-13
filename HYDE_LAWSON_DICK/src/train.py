import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# 1. Lire ton fichier CSV
df = pd.read_csv('data/jeu_donnees_reussite_examens.csv')

# 2. X et y (Étape 2.2)
X = df[['heures_revision', 'presence_pct']]  # X = les informations de départ
y = df['reussite']  # y = la réponse à deviner (0 ou 1)

# 3. Découpage entraînement / test (Étape 2.2)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# 4. Préparation et modèle (Étape 2.3)
model = make_pipeline(StandardScaler(), LogisticRegression())

# 5. Entraînement et prédiction (Étape 2.4)
model.fit(X_train, y_train)  # Le modèle apprend
y_pred = model.predict(X_test)  # Le modèle devine sur les élèves de test

# 6. Résultats affichés en bas (Étape 2.5)
print('Exactitude :', round(accuracy_score(y_test, y_pred), 2))

nouvel_eleve = pd.DataFrame([[6, 80]], columns=['heures_revision', 'presence_pct'])
print('Prédiction pour [6h, 80%] :', model.predict(nouvel_eleve)[0])