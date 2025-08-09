# 🎯 Guess My Number – Optimized AI

Un petit jeu en Python où **l’ordinateur devine le nombre que tu as choisi** en un **minimum d’essais**.

## 📌 Fonctionnalités
- **Trois niveaux de difficulté** :
  - Facile → 1 à 10
  - Moyen → 1 à 100
  - Difficile → 1 à 1000
- **Algorithme optimisé** pour deviner le nombre le plus vite possible :
  - **Vérification rapide** si le nombre est l’extrême inférieur ou supérieur
  - **Recherche dichotomique** pour couper la plage en deux à chaque essai
- Toujours **≤ 10 essais** même pour le niveau 1–1000
- Possibilité de trouver en **1 ou 2 coups** si le nombre est un extrême

---

## 🚀 Comment jouer
1. Lancer le script :
   ```bash
   python guess_number.py
