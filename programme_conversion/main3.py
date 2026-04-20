MS_POUCE = 2.54
MS_CM = 0.394

def demander_sense():
    type_converstion = 0
    while type_converstion not in [1, 2]:
        try:
            type_converstion = int(input("Si tu veux convertir des centimètres en pouces, répond 1, si tu veux faire l'inverse, répond 2: "))
            if type_converstion not in [1,2]:
                print("Ton chiffre doit être soit 1 ou 2")      
        except:
            print("Tu dois rentrer 1 ou 2, c'est pas compliqué")    
    return int(type_converstion) 
    #¿Pourquoi quand je mets ce return la fonction ne marche pas?
   


type_converstion = demander_sense()
if type_converstion == 1:
    cm = int(input("Introduis le nombre de centimetres: "))
    print(f"Le résultat est {str(cm * MS_CM)} pouces")
else:
    pouces = int(input("Introduis le nombre de pouces"))
    print(f"Le résultat est {str(pouces * MS_POUCE)} centimètres")  