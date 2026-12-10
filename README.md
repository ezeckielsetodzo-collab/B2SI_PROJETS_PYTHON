# Exposé : la bibliothèque Matplotlib

Exposé réalisé en **B2SI** sur les bibliothèques Python, avec **Matplotlib** pour créer des graphiques.

**Groupe :** [Groupe 6: DIALLO, ANEM, AGBAMARO]

## Thème : une boutique de vêtements

Pour illustrer Matplotlib, nous avons créé les graphiques d'une boutique de vêtements fictive : ventes par jour, ventes par produit, catégories et prix des articles. Les données sont inventées.

## Contenu du projet

| Fichier | Graphique | Fonction Matplotlib |
|---|---|---|
| `courbe.py` | Ventes par jour | `plt.plot()` |
| `barres.py` | Ventes par produit | `plt.bar()` |
| `camembert.py` | Ventes par catégorie | `plt.pie()` |
| `histogramme.py` | Répartition des prix | `plt.hist()` |
| `demo.py` | Jours avec plus de 100 ventes (boucle `for` et compteur) | `plt.bar()` |
| `images/` | Les graphiques enregistrés en PNG | `plt.savefig()` |

## Installation

1. Installer Python, puis dans le terminal :
   ```
   pip install matplotlib
   ```
   (ou `pip install -r requirements.txt`)

2. Lancer un fichier, par exemple :
   ```
   python courbe.py
   ```
   Si `python` n'est pas reconnu, utiliser `py courbe.py`.

Chaque programme affiche le graphique et l'enregistre dans le dossier `images/`. Il faut fermer la fenêtre du graphique pour que le programme se termine.

## Aperçu

### Courbe : ventes par jour
![Courbe](images/courbe.png)

### Barres : ventes par produit
![Barres](images/barres.png)

### Camembert : ventes par catégorie
![Camembert](images/camembert.png)

### Histogramme : prix des articles
![Histogramme](images/histogramme.png)

### Démonstration : jours avec plus de 100 ventes
![Démonstration](images/demo.png)

## Ce que nous avons appris

- Une bibliothèque est du code déjà écrit que l'on réutilise avec `import`.
- Les commandes essentielles de Matplotlib : `plt.plot`, `plt.bar`, `plt.pie`, `plt.hist`, `plt.title`, `plt.xlabel`, `plt.ylabel`, `plt.show`.
- Un graphique peut être personnalisé (couleurs, légende, grille) et enregistré en image.

## Source

Documentation officielle : https://matplotlib.org
