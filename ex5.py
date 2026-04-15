def ajouter_tache(titre, description, statut):
    with open("taches.txt", "a") as f:
        f.write(titre + "," + description + "," + statut + "\n")
def afficher_taches():
    with open("taches.txt", "r") as f:
        for ligne in f:
            parts = ligne.strip().split(",")
            if len(parts) == 3:
                titre, description, statut = parts
                print("Titre :", titre)
                print("Description :", description)
                print("Statut :", statut)
                print("----------------------")
for i in range(3):
    titre = input("Titre : ")
    description = input("Description : ")
    statut = input("Statut : ")
    ajouter_tache(titre, description, statut)

afficher_taches()
