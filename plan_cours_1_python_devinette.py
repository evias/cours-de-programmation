"""
Cours 1 — La Devi(n)ette ! (code de référence)
Python 3 — jeu de devinettes pour un débutant de 11 ans.
"""

import random

print("=== LA DEVINETTE ===")
print("Je pense à un nombre entre 1 et 10...")
print()

secret = random.randint(1, 10)      # Étape C : l'ordinateur choisit tout seul
essais = 0
gagne = False

while not gagne:
    texte = input("Ton nombre : ")   # input() renvoie du TEXTE
    nombre = int(texte)              # on le transforme en NOMBRE
    essais = essais + 1

    if nombre < secret:
        print("Trop petit ! Essaie encore.")
    elif nombre > secret:
        print("Trop grand ! Essaie encore.")
    else:
        gagne = True

print()
print(f"BRAVO ! Tu as trouvé {secret} en {essais} essais !")

# --- BONUS (à montrer si l'enfant va vite) ---
# 1. Fourchette 1 à 100 : random.randint(1, 100)
# 2. Limiter à 5 essais : while not gagne and essais < 5
# 3. ASCII art de victoire
