# Cours 2 — « Pierre, Feuille, Ciseaux — le Championnat ! »
**Public** : enfant de 11 ans, après le cours 1 (devinette)
**Durée** : 60 minutes — **Langage** : Python 3 — **Matériel** : un PC partagé (l'enfant tape)

## Objectifs
- **Nouveaux concepts** : listes, indexation, fonctions (`def`), compteur de score, `random.choice()`
- **Révision** : `input()`, `print()`, `if/elif/else`, `while`, `random`
- Produire : `championnat_de_<prénom>.py`

## Déroulé

| Temps | Activité | Concepts |
|---|---|---|
| 5 min | Rappel : on relit `devinette_de_<prénom>.py` de la dernière fois | révision, confiance |
| 10 min | Les listes = « boîtes à jouets » : liste des 3 coups + choix au hasard par l'ordinateur | listes, `random.choice()` |
| 10 min | L'enfant joue sa main + affichage des deux coups | `input()`, `print()` |
| 15 min | Qui gagne ? La grande bataille de `if` (piège du match nul !) | conditions imbriquées |
| 12 min | Fonction `qui_gagne()` + score : première manche → championnat en 3 parties | `def`, compteur |
| 5 min | Défi bonus (emoji ou règle « puits ») + sauvegarde | appropriation |
| 3 min | Quiz éclair + teaser cours 3 | révision |

## Points clés pédagogiques
- **Moment magique** : l'ordinateur qui « réfléchit » à son coup avec `random.choice()` — lien direct avec `random.randint()` du cours 1.
- **La fonction = une « machine à gagner »** : on met les règles dans une boîte réutilisable (premier contact avec DRY).
- **Piège volontaire** : les règles croisées font émerger le besoin de bien structurer ses `if`.
- **Score** : `mon_score = mon_score + 1` → révision de l'affectation avec un but concret.
- Règle d'or inchangée : l'enfant tape, main de l'adulte max 30 s en cas de blocage.

## Table de correspondance Scratch → Python (nouveautés)

| Scratch | Python |
|---|---|
| `liste [coups] contient "pierre", "feuille", "ciseaux"` | `coups = ["pierre", "feuille", "ciseaux"]` |
| `élément au hasard de [coups]` | `random.choice(coups)` |
| `définir [gagner]` (bloc personnalisé) | `def qui_gagne(moi, robot):` |
| `ajouter 1 à [score]` | `score = score + 1` |
