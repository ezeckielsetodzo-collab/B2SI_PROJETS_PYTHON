"""Courbe : ventes de la boutique par jour."""
import os
import matplotlib.pyplot as plt

# Dossier du projet (pour enregistrer les images au bon endroit)
BASE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(BASE, "images"), exist_ok=True)

jours = ["Lun", "Mar", "Mer", "Jeu", "Ven"]
ventes = [80, 120, 95, 140, 110]

plt.plot(jours, ventes, marker="o", color="darkorange")
plt.title("Ventes de la boutique par jour")
plt.xlabel("Jours")
plt.ylabel("Nombre de ventes")
plt.grid(True)

plt.savefig(os.path.join(BASE, "images", "courbe.png"), dpi=150)
plt.show()
