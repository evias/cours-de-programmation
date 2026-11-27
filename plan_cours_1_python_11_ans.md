# Cours 1 — « La Devi(n)ette ! »
**Public** : enfant de 11 ans, débutant (après Scratch)
**Durée** : 60 minutes — **Langage** : Python 3 — **Matériel** : un PC partagé (l'enfant tape)

## Objectifs
- Passer de Scratch au « vrai code » sans rupture : chaque bloc Scratch a son équivalent Python.
- Concepts : variables, `input()`/`print()`, `int()`, `if/elif/else`, boucle `while`, `random.randint()`.
- Produire un jeu complet et sauvegardé : `devinette_de_<prénom>.py`.

## Déroulé

| Temps | Activité | Concepts |
|---|---|---|
| 5 min | Accueil + démo du jeu cible (l'animateur joue une partie) | motivation |
| 10 min | Pont Scratch→Python : le programme demande le prénom et répond | `input()`, `print()`, variables |
| 10 min | Étape A : nombre secret fixe (ex. 7), une seule tentative | comparaisons |
| 15 min | Étape B : dire « trop petit / trop grand » | `if/elif/else` |
| 15 min | Étape C : nombre aléatoire + boucle « tant que tu n'as pas gagné » | `random.randint()`, `while`, `int()` |
| 5 min | Quiz oral + annonce du cours 2 | révision |

## Table de correspondance Scratch → Python

| Scratch | Python |
|---|---|
| `demander [Quelle est ton âge ?] et attendre` | `age = input("Quelle est ton âge ? ")` |
| `dire (Bonjour !)` | `print("Bonjour !")` |
| `mettre [score] à 0` | `score = 0` |
| `si <...> alors ... sinon` | `if ...: ... else: ...` |
| `répéter indéfiniment` | `while True:` |
| `nombre au hasard entre 1 et 10` | `random.randint(1, 10)` |

## Points clés pédagogiques
- **2 « moments magiques »** : le programme qui répond par le prénom de l'enfant, puis l'ordinateur qui « choisit tout seul » son nombre.
- **Erreur à faire vivre volontairement** : oublier `int()` → `"5" > 3` plante. Excellente leçon texte vs nombre.
- **Règle d'or** : l'enfant tape, l'adulte guide. Si blocage > 3 min, l'adulte prend la main 30 s puis rend le clavier.
- Sauvegarde finale dans le dossier de l'enfant : fierté + reprise facile la prochaine fois.
