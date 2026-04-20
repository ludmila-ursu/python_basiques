import winsound
import time

# afficher le menu avec les options de cuisson
def afficher_menu():
    titre = "\nCuisson des oeufs"
    print(titre)
    print("-"*len(titre))


# récupérer le choix donné par l'utilisateur pour la cuisson des oeufs
def recuperer_choix_utilisateur():
    choix = ""
    while True: 
        choix = input("""1) Oeufs à la coque (3 min) \n2) Oeufs mollets (6 min) \n3) Oeufs durs (9 min) \nVotre choix: """)
        if not (choix == "1" or choix == "2" or choix == "3"):
            print("\nChoisissez 1 ou 2 ou 3")
        else:
            break
    return int(choix)


# afficher la durée restante de cuisson, ainsi qu'un point pour chaque seconde de cuisson passée
def afficher_duree_cuisson(duree_totale):
    print("Cuisson en cours", end="", flush=True)

    while True:
        for i in range(10):
            time.sleep(1)
            print(".", end="", flush=True)
        duree_totale = duree_totale - 10
        min = duree_totale//60 # division entière (pas de virgules)
        sec = duree_totale-min*60
        if duree_totale == 0:
            break
        print("\nDurée restante : ", end = "")
        print(f"{min:02d}:{sec:02d}", end ="")
    print("\nDurée restante : 00:00")
    print("Cuisson terminée !")



afficher_menu()
choix_utilisateur=recuperer_choix_utilisateur()
afficher_duree_cuisson(choix_utilisateur*180)
# faire sonner un beep une fois que la cuisson est terminée
winsound.Beep(1000, 500)

"""
Cuisson des oeufs



Vous aimez les oeufs à la coque, ou les oeufs durs ? Dans tous les cas le plus important c'est de respecter la cuisson.



Pour cet exercice de code, vous allez réaliser un programme de type "minuteur" qui permettra d'afficher en temps réel le temps restant de cuisson.



-> Votre programme proposera 3 options :

- Oeufs à la coque : 3 minutes

- Oeufs mollets : 6 minutes

- Oeufs durs : 9 minutes



Une fois l'option choisie, votre programme commencera à attendre la durée concernée.

A chaque seconde, vous afficherez un "." sur une même ligne (afin que l'on voit un effet de progression).

Et toutes les 10 secondes vous irez à la ligne suivante en affichant le temps restant.



Exemple:

..........

Temps restant : 2:50..........

Temps restant : 2:40.....

(voir la vidéo ci-dessus pour avoir une illustration)



Quand le temps est écoulé, vous afficherez "Cuisson terminée", et votre programme se terminera.

BONUS : Vous pourrez aussi jouer un son une fois la cuisson terminée



NOTION SUPPLÉMENTAIRES

Pour réaliser ce programme vous aurez besoin des notion supplémentaires suivantes :



-> Bloquer le programme pendant 1 seconde :

import time
time.sleep(1)


-> Afficher un point sans aller à la ligne :

print(".", end="", flush=True)


-> Boucler 5 secondes et afficher un "." à chaque seconde :

for i in range(5):
    time.sleep(1)
    print(".", end="", flush=True)


-> Convertir la durée "d" en secondes, en minutes/secondes :

d = 100
min = d//60 # division entière (pas de virgules)
sec = d-min*60


-> Afficher un nombre avec 2 chiffres complétés par un "0" (si nécessaire) :

print(f"{min:02d}")


-> Jouer un son



"""