import random
import time
import os
 
def clear_screen():
    if(os.name == 'posix'):
        os.system('clear')
    else:
        os.system('cls')





sequence = ""
for i in range(4):
    sequence += str(random.randint(0, 9))

score = 0


while True:

    clear_screen()
    print("Retenez la séquence...")
    time.sleep(1)
    #--------------
    print(sequence)
    time.sleep(3)
    # ----------------
    clear_screen()
    reponse = input("Entrez la séquence : ")

    if reponse == sequence:
        print("bonne réponse")
        score += 1
        print(f"Votre score : {score}")
        time.sleep(1)
        # Ajouter un nombre à la séquence:
        sequence += str(random.randint(0, 9))
    else:
        print(f"Mauvaise réponse !")
        print(f"La séquence était : {sequence}")
        print(f"Score final : {score}")
        break    