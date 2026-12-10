"""Démonstration : colorer en rouge les jours avec plus de 100 ventes."""
import os
import matplotlib.pyplot as plt

# Dossier du projet (pour enregistrer les images au bon endroit)
BASE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(BASE, "images"), exist_ok=True)

jours = ["Lun", "Mar", "Mer", "Jeu", "Ven"]
ventes = [80, 120, 95, 140, 110]

c = 0              # compteur : jours avec plus de 100 ventes
couleurs = []      # couleur de chaque barre

for jour, nombre in zip(jours, ventes):
    if nombre > 100:
        c = c + 1
        couleurs.append("red")
    else:
        couleurs.append("steelblue")

plt.bar(jours, ventes, color=couleurs)
plt.title(f"{c} jours avec plus de 100 ventes")
plt.xlabel("Jours")
plt.ylabel("Nombre de ventes")

plt.savefig(os.path.join(BASE, "images", "demo.png"), dpi=150)
plt.show()
