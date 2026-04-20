import random
import time
import os


def clear_screen():
    if os.name == 'posix':
        os.system('clear')
    else:
        os.system('cls')

score = 0
valeur_maximale = 9999
sequence = random.randint(1, valeur_maximale)

while True:
    print("Retenez la séquence : ")
    print(sequence)
    time.sleep(1)
    clear_screen()

    tentative = int(input("Votre réponse: "))
    if(tentative == sequence):
        score += 1
        sequence = int(str(f"{sequence}9"))
    else:
        break


print(f"Mauvaise réponse, la séquence était : {str(sequence)}")