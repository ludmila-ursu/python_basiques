def convertir(valeure, cible):
    if cible == "cm":
        return round(valeure * 2.54, 2)
    return round(valeure * 0.394, 2)


def choix_conversion():
    while True:
            choix = input("""Vous souhaitez convertir:
                * de pouces vers cm -> saisir 1
                * de cm vers pouces -> saisir 2
                        """)
            if choix == "1":
                unite_cible = "cm"
                unite_origine = "pouces"
                break
            elif choix == "2":
                unite_cible = "pouces"
                unite_origine = "cm"
                break
            elif choix == "q":
                return None, None
            else:
                print("Options possibles: 1 ou 2")
    return unite_cible, unite_origine


def conversion(unite_cible, unite_origine):
    if unite_cible == None or unite_origine == None:
        return
    while True: 
        while True:
            try:
                valeur_a_convertir_str = input(f"""Valeur à convertir de {unite_origine} en {unite_cible}; q pour sortir:
                    """)
                if valeur_a_convertir_str == "q":
                    return
                else:
                    valeur_a_convertir_float = float(valeur_a_convertir_str)
                break
            except:
                print("Veuillez rentrer un nombre valide")
                print()
                
        
        valeure_convertie = convertir(valeur_a_convertir_float, unite_cible) 
        print(f"{valeur_a_convertir_float} {unite_origine} = {valeure_convertie} {unite_cible}")
        print()


unit_cible, unit_origine = choix_conversion()
conversion(unit_cible,  unit_origine)





'''
1 pouce = 2.54 cm
1 cm = 0.394 pouces
Exemple :Un écran de 17 pouces de diagonale, correspond à 43,18 cm (=17*2.54)



Voici comment votre programme doit se comporter :


2 - Demander à l'utilisateur de rentrer la valeur à convertir (en réaffichant l’unité demandée)

3 - Afficher la valeur convertie (et l'unité : cm ou pouces)

- fin du programme.



Nombres à virgule :

Nous avons vu comment manipuler des données numériques avec Python, notamment avec le type "int" qui concerne les nombres entiers (sans virgules).

Pour cet exercice, vous allez être amené à manipuler des nombres à virgule. Il s'agit du type "float".

Le principe du float est similaire à celui du int.

Pour utiliser un nombre à virgule, il faut utiliser le point (et non une virgule).

Exemples :

a = 5  # int

b = 5.2 # float

c = 5,2 # erreur : ne pas utiliser de virgule, mais le point



Optionnel :

Boucler pour convertir plusieurs valeurs (en conservant toujours le même sens de conversion), et proposer une option pour sortir du programme.



Votre réponse :

Codez avec l'éditeur de votre choix, puis faites un copier/coller de votre code directement dans le champ de la réponse.

Questions for this assignment
Collez directement votre code ici, en utilisant le formatage <> code.

OPTIONNEL : Dites moi ici vos remarques : avez-vous aimé cet exercice ? Est-ce que c'était difficile/facile ? Souhaitez-vous d'autres exercices de ce type ? Combien de temps ça vous a pris ?

'''