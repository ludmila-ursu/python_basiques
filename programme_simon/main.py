import random
import time
import os

# effacer la console
def clear_screen():
    if(os.name == "posix"):
        os.system("clear")
    else:
        os.system("cls")

# générer la suite de la séquence et la comparer avec la séquence saisie par l'utilisateur 
def generate_seq_compare_response(seq):
    clear_screen()
    print(f"Retenez la séquence \n{seq}")
    time.sleep(len(seq) * 0.7)
    clear_screen()
    while True:
        response = input("Votre réponse: ")
        if not response.isdigit():
            print("Veuillez saisir un numéro valide")
            continue
        break
    is_correct_resp = seq == str(response)
    return is_correct_resp, seq


# fonction principale
def main():
    sequence_start = str(random.randint(0, 9999)).zfill(4)
    score = 0

    while True:
        is_correct_resp, seq = generate_seq_compare_response(sequence_start)
        if is_correct_resp:
            score += 1
            print(f"Votre score: {score}")
            time.sleep(1)
        else:
            print(f"Mauvaise réponse, la séquence était {seq}")
            print(f"Votre score final: {score}")
            break
        sequence_start = sequence_start + str(random.randint(0, 9))

if __name__ == "__main__":
    main()