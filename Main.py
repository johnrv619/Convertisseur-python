print("BIENVENUE")
print("Vous voulez convertir:")
print("1 - pouce -> cm")
print("2 - cm -> pouce")
print("0 - Quitter")
choice = int(input("Entrez ici votre choix : "))
while True:
    if choice == 1:
        print("Vous avez choisie pouce -> cm !")
        valuse = float-(input("Entrez ici votre valeur en pouce (pouce -> cm) : "))
        cm= valuse*2.54
        print(valuse, "pouce vaut ", cm, "en cm")
    elif choice == 2:
        print("Vous avez choisie cm -> pouce !")
        valuse = float(input("Entrez ici votre valeur en cm (cm -> pouce) : "))
        po= valuse*0.394
        print(valuse, "cm vaut ", po, "en pouce")
    elif choice == 0:
        print("Au revoir !")
        break
    else:
        print("Choix invalide ! ")
    print("BIENVENUE")
    print("Vous voulez convertir:")
    print("1 - pouce -> cm")
    print("2 - cm -> pouce")
    print("0 - Quitter")
    choice = int(input("Entrez ici votre choix : "))