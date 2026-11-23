# Hangman-Python

Jeu du pendu en console, écrit en Python au lycée pour pratiquer les bases du langage : fonctions, boucles, ensembles, lecture de fichier.

## Fonctionnement

- Un mot est tiré au hasard dans `liste_mots`.
- Le mot s'affiche avec des `_` à la place des lettres à trouver, avec la liste des lettres déjà proposées.
- Chaque erreur fait avancer le dessin ASCII du pendu, jusqu'à 6 erreurs.
- Une saisie invalide (plusieurs caractères, chiffre…) est redemandée.
- En fin de partie, le jeu propose de rejouer.

## Lancer le jeu

Python 3, aucune dépendance.

```bash
git clone https://github.com/NardenLaSouris/Hangman-Python.git
cd Hangman-Python
python3 Hangman_py.py
```

Le programme doit être lancé depuis le dossier du projet, car il lit `liste_mots` à côté du script.

## Personnaliser les mots

`liste_mots` contient un mot par ligne. Il suffit d'en ajouter ou d'en retirer.
