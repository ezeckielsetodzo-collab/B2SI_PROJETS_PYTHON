"""Camembert : part de chaque catégorie dans les ventes."""
import os
import matplotlib.pyplot as plt

# Dossier du projet (pour enregistrer les images au bon endroit)
BASE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(BASE, "images"), exist_ok=True)

categories = ["Vêtements", "Chaussures", "Accessoires"]
parts = [50, 30, 20]

plt.pie(parts, labels=categories, autopct="%1.0f%%")
plt.title("Répartition des ventes par catégorie")

plt.savefig(os.path.join(BASE, "images", "camembert.png"), dpi=150)
plt.show()
