def demander_nom(personne_par):
    reponse_nom = ""
    while reponse_nom == "":
        reponse_nom = input(f"{personne_par}, quel est votre nom? ")
    return reponse_nom


def demander_age(nom_par):
    age_int = 0
    while age_int == 0:
        try:
            age_int = int(input(f"{nom_par}, quel est votre âge? "))
        except:
            print("age doit être un nombre")
    return age_int

def afficher_info_personne(nom_pers, age_pers, taille=0):
    print(f"Vous vous appelez {nom_pers} et vous avez {age_pers} ans.")
    if age_pers < 17:
        print("Vous êtes mineur")
    elif age_pers == 17:
        print("Vous serez bientôt majeur")
    elif age_pers == 18:
        print("Tout juste majeur")
    elif age_pers >= 65:
        print("Vous êtes senior")
    else:
        print("Vous êtes majeur")

    if not taille == 0:
        print(f"Votre taille est de {taille} m")

''' nom1 = demander_nom()
nom2 = demander_nom()

age1 = demander_age(nom1)
age2 = demander_age(nom2)

afficher_info_personne(nom1, age1)
afficher_info_personne(nom2, age2)'''


'''nom = "toto"
print("Bonjour")
print()
print("Je m'appelle " + nom + ".")
print(f"Mon nom est bien {nom}.")'''

NB_PERSONNES = 1
for i in range(0, NB_PERSONNES):
    nom = "Personne_" + str(i+1)
    print(nom)
    nom=demander_nom(nom)
    age = demander_age(nom)
    afficher_info_personne(nom, age)