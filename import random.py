import random
dif_choix=["pierre","feuille","ciseaux"]
joueur_score = 0
ordinateur_score = 0
while(True):
    ordinateur=random.choice(dif_choix)
    joueur = input("Choisir: pierre, feuille ou ciseaux ")
    while (joueur not in dif_choix):
        joueur = input("Choisir: pierre, feuille ou ciseaux ")
    print(f"L'ordinateur a choisi : {ordinateur}")
    print(f"le joueur a choisi : {joueur}")
    if joueur==ordinateur:
        print("nul")
        print(f"score de l`ordinateur est : {ordinateur_score}",f"/score du joueur est : {joueur_score}")
    elif((joueur=="pierre" and ordinateur=="ciseaux") or
         (joueur=="ciseaux" and ordinateur=="feuille") or
         (joueur=="feuille" and ordinateur=="pierre")):
        print("vous avez gagner")
        joueur_score += 1
        print(f"score de l`ordinateur est : {ordinateur_score}",f"/score du joueur est : {joueur_score}")
    else:
        print("vous avez perdu")
        ordinateur_score += 1
        print(f"score de l`ordinateur est : {ordinateur_score}",f"/score du joueur est : {joueur_score}")
    if joueur_score==3 or ordinateur_score==3:
        print("fin de la partie")
        break
print(f"score de l`ordinateur est : {ordinateur_score}",f"/score du joueur est : {joueur_score}")