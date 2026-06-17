import tkinter as tk
import os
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

# Création de la fenêtre principale
root = tk.Tk()
root.title("Pierre, Feuille, Ciseaux")

# Labels pour afficher les résultats
label_titre = tk.Label(root, text="Jeu Pierre, Feuille, Ciseaux", font=("Arial", 16))
label_titre.pack(pady=10)

label_joueur = tk.Label(root, text="Joueur: ", font=("Arial", 12))
label_joueur.pack(pady=5)

label_ordinateur = tk.Label(root, text="Ordinateur: ", font=("Arial", 12))
label_ordinateur.pack(pady=5)

label_resultat = tk.Label(root, text="", font=("Arial", 14), fg="green")
label_resultat.pack(pady=5)

label_score = tk.Label(root, text="Score - Joueur: 0 | Ordinateur: 0", font=("Arial", 12))
label_score.pack(pady=5)

# Boutons pour choisir pierre, feuille ou ciseaux
button_pierre = tk.Button(root, text="Pierre", width=15, command=lambda: joueur("pierre"))
button_pierre.pack(pady=5)

button_feuille = tk.Button(root, text="Feuille", width=15, command=lambda: joueur("feuille"))
button_feuille.pack(pady=5)

button_ciseaux = tk.Button(root, text="Ciseaux", width=15, command=lambda: joueur("ciseaux"))
button_ciseaux.pack(pady=5)

# Fonction pour arrêter le jeu
def arreter():
    root.quit()

# Boutons pour arrêter la partie
bouton_arreter = tk.Button(root, text="Arrêter le jeu", width=20, command=arreter)
bouton_arreter.pack(pady=10)

# Lancement de l'interface graphique
root.mainloop()
