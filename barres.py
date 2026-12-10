"""Barres : ventes de la boutique par produit."""
import os
import matplotlib.pyplot as plt

# Dossier du projet (pour enregistrer les images au bon endroit)
BASE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(BASE, "images"), exist_ok=True)

produits = ["Robes", "T-shirts", "Pantalons", "Chaussures", "Sacs"]
ventes = [45, 70, 38, 52, 26]

plt.bar(produits, ventes, color="steelblue")
plt.title("Ventes par produit")
plt.xlabel("Produits")
plt.ylabel("Nombre de ventes")

plt.savefig(os.path.join(BASE, "images", "barres.png"), dpi=150)
plt.show()
