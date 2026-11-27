"""
Cours 2 — Pierre, Feuille, Ciseaux : le Championnat ! (code de référence)
Python 3 — construit progressivement pendant la séance.
"""

import random

coups = ["pierre", "feuille", "ciseaux"]


def qui_gagne(moi, robot):
    """Machine à gagner : renvoie 'moi', 'robot' ou 'nul'."""
    if moi == robot:
        return "nul"
    if (moi == "pierre" and robot == "ciseaux") or \
       (moi == "ciseaux" and robot == "feuille") or \
       (moi == "feuille" and robot == "pierre"):
        return "moi"
    return "robot"


# --- Mode simple (1 manche) ---
moi = input("pierre, feuille ou ciseaux ? ")
robot = random.choice(coups)
print("L'ordinateur a choisi :", robot)

resultat = qui_gagne(moi, robot)
if resultat == "moi":
    print("Tu gagnes ! 🏆")
elif resultat == "robot":
    print("L'ordinateur gagne ! 🤖")
else:
    print("Match nul ! 🤝")

# --- BONUS : mode championnat (3 manches gagnantes) ---
# mon_score = 0
# robot_score = 0
# while mon_score < 3 and robot_score < 3:
#     ... (demander un coup, appeler qui_gagne, incrémenter le score)
# print(f"Championnat fini : {mon_score} - {robot_score}")

# --- BONUS 2 : règle « puits » ---
# coups = ["pierre", "feuille", "ciseaux", "puits"]
# Le puits bat pierre et ciseaux, mais perd contre feuille !
