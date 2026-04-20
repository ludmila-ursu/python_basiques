import os
import time
import random


def clear_screen():
    if(os.name == 'posix'):
        os.system('clear')
    else:
        os.system('cls')


def sequence_initial():
    nbre_initial = ""
    for i in range(4):
        clear_screen()
        n = random.randint(0, 9)
        nbre_initial = nbre_initial + str(n)
    return nbre_initial


score = 0

print("""
    Bienvenur dans le jeur Simon.
    Le but du jeu est de mémoriser une séquence de chiffres qui s'affichent à l'écran, et de les reproduire dans le même ordre.
    A chaque tour, une nouvelle séquence de chiffres s'affiche, et vous devez la mémoriser avant de la reproduire.
    """)
time.sleep(3)

nbre_aleatoire = sequence_initial()

print(f"Nombre initial : {nbre_aleatoire}")

time.sleep(3)
clear_screen()

reponse_user = input("Quel était la séquence ? : ")

while reponse_user == nbre_aleatoire:
    score += 1
    clear_screen()
    print("Bravo ! Vous avez trouvé la séquence.")
    nbre_aleatoire = nbre_aleatoire + str(random.randint(0, 9))
    print(f"Nouvelle séquence : {nbre_aleatoire}")
    time.sleep(3)
    clear_screen()
    reponse_user = input("Quel était la séquence ? : ")

print(f"Dommage ! Vous avez perdu. La sequence était : {nbre_aleatoire}")
print(f"Votre score final est de : {score}")