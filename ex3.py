mot = input("Donner le mot à supprimer : ")

with open("source.txt", "r") as src:
    with open("resultat.txt", "w") as dest:
        for ligne in src:
            if mot not in ligne:
                dest.write(ligne)

print("le mot est supprimée")