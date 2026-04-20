def demande_type_conversion():
    choix_int = -99
    while choix_int == -99:
        choix_str = input("Selectionnez le type de conversion (0-Fin / 1-pouces vers cm / 2-cm vers pouces): ")
        try:
            choix_int = int(choix_str)
        except ValueError:
            print("ERREUR: vous devez entrer 0, 1 ou 2.")
        else:
            if choix_int < 0 or choix_int > 2 :
                print("ERREUR: vous devez entrer 0, 1 ou 2.")
                choix_int = -99
    return choix_int


def demande_valeur(choix):
    valeur_float = 0
    while valeur_float == 0:
        valeur_str = input(f"Rentrez la valeur en {choix} à convertir : ")
        try:
            valeur_float = float(valeur_str)
        except:
            print("ERREUR: vous devez rentrer une valeur.")
    return valeur_float


def conversion(val_initial, choix):
    val_final = 0
    if choix == "pouces":
        val_final = val_initial*2.54
    elif choix == "cm":
        val_final = val_initial*0.394
    return val_final


choix_int = -99
while choix_int != 0:
    choix_int = demande_type_conversion()
    if choix_int == 1:
        choix = "pouces"
    elif choix_int == 2:
        choix = "cm"
    else:
        break
    valeur_a_convertir = demande_valeur(choix)
    valeur = conversion(valeur_a_convertir, choix)
    print(f"La valeur convertie est : {valeur} {choix}")