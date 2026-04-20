import random

NOMBRE_VIES = 4
NOMBRE_MIN = 1
NOMBRE_MAX = 10
NOMBRE_MAGIQUE = random.randint(NOMBRE_MIN, NOMBRE_MAX)


def demander_nombre(nb_min, nb_max, vies, nb_magique):
    while vies > 0 :
            print(f"Vous avez {vies} vie(s) restantes.")

            while True:
                try:
                    nombre = int(input(f"Quel est le nombre magique? entre {nb_min} et {nb_max}: "))
                    if nb_max < nombre < nb_min:
                        print(f"Vous devez renseigner un nombre entre  {nb_min} et {nb_max}. Réessayez: ")
                    else:
                         break
                except ValueError:
                    print("Vous devez renseigner un nombre valide. Réessayez: ")
            if nombre == nb_magique:
                 return True
            
            vies -=1
            if nb_magique < nombre:
                 print("Le nombre magique est plus petit.")
            if nb_magique > nombre:
                print("Le nombre magique est plus grand.")
    return False


if demander_nombre(NOMBRE_MIN, NOMBRE_MAX, NOMBRE_VIES, NOMBRE_MAGIQUE) :
    print("Félicitations, vous avez gagné! Rejouer ?" )
else:
    print(f"Perdu. Le nombre magique était {NOMBRE_MAGIQUE}. Voulez-vous réessayer ? ")