import turtle


def escalier (taille, nb_marches):
    for i in range(0, nb_marches):
        t.forward(taille)
        t.left(90)
        t.forward(taille)
        t.right(90)
    t.forward(taille)
    t.left(90)


def carre(cote):
    for i in range(0, 4):
        t.forward(cote)
        t.left(90)


def carres(taille, nb_carres):
    for i in range (0, nb_carres):
        taille = (i+1)*nb_carres
        carre(taille)

t = turtle.Turtle()

'''size=0
for i in range (0,10):
    size += 10
    carre(size)'''

carres(1, 4)

escalier(30, 8)


turtle.done()