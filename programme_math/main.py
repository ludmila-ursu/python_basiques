import operator
import random 

NB_QUESTIONS = 4
NB_MIN = 1
NB_MAX = 10
OPERATIONS = ["+", "-", "*", "/"]
ops = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv
}

score = 0

for i in range (0, NB_QUESTIONS):
    print(f"Question n°{i+1} sur {NB_QUESTIONS}:")
    gen_op = random.choice(OPERATIONS)
    nb_1 = random.randint(NB_MIN, NB_MAX)
    nb_2 = random.randint(NB_MIN, NB_MAX)
    res = int(input(f"Calculez: {nb_1} {gen_op} {nb_2} = "))
    correct_res = ops[gen_op](nb_1, nb_2)
    if res == correct_res:
        print("Réponse correcte")
        score += 1
        print()
    else:
        print("Réponse incorrecte")
        print()

if score == 4:
    print(f"Votre note est de {score}/NB_QUESTIONS")
    print("Bravo, note maximale!")
elif score != 0:
    print(f"Votre note est de {score}/NB_QUESTIONS")
    print("Pas mal!")
else:
    print("Continuez de vous entrainer, vous y arriverez!")