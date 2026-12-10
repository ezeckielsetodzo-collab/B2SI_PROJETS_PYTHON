"""Histogramme : répartition des prix des articles (en milliers de GNF)."""
import os
import matplotlib.pyplot as plt

# Dossier du projet (pour enregistrer les images au bon endroit)
BASE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(BASE, "images"), exist_ok=True)

prix = [50, 60, 65, 70, 75, 80, 80, 85, 90, 95, 100, 100, 105, 110,
        120, 125, 130, 150, 160, 180, 200, 220, 250, 300]

plt.hist(prix, bins=6, color="seagreen", edgecolor="black")
plt.title("Répartition des prix des articles")
plt.xlabel("Prix (milliers de GNF)")
plt.ylabel("Nombre d'articles")

plt.savefig(os.path.join(BASE, "images", "histogramme.png"), dpi=150)
plt.show()
