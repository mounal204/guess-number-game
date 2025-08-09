print("Choisis un niveau :")
print("1 - Facile (1 à 10)")
print("2 - Moyen (1 à 100)")
print("3 - Difficile (1 à 1000)")

choice = input("Ton choix : ")
lower_number = 1

if choice == "1":
    max_number = 10
elif choice == "2":
    max_number = 100
else:
    max_number = 1000

print(f"Pense à un nombre entre {lower_number} et {max_number}.")
input("Appuie sur Entrée quand tu es prêt(e)...")

tries = 0 # nombre d'essais

# --- Vérification rapide des extrêmes ---
print(f"Est-ce {lower_number} ?")
tries += 1
if input("Tape '=' si c’est juste, ou autre chose si non : ") == '=':
    print(f"🎯 Trouvé ! Ton nombre est {lower_number} en {tries} essai(s).")
    exit()

print(f"Est-ce {max_number} ?")
tries += 1
if input("Tape '=' si c’est juste, ou autre chose si non : ") == '=':
    print(f"🎯 Trouvé ! Ton nombre est {max_number} en {tries} essai(s).")
    exit()

# --- Recherche dichotomique ---
while lower_number <= max_number:
    guess = (lower_number + max_number) // 2
    tries += 1
    print(f"Est-ce {guess} ?")
    response = input("Tape '+' si c’est plus grand, '-' si c’est plus petit, ou '=' si c’est juste : ")

    if response == '+':
        lower_number = guess + 1
    elif response == '-':
        max_number = guess - 1
    elif response == '=':
        print(f"🎯 Trouvé ! Ton nombre est {guess} en {tries} essai(s).")
        break
    else:
        print("Réponse invalide. Utilise '+', '-' ou '='.")

