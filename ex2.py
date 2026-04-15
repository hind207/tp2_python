with open("source.txt", "r") as src:
    with open("destination.txt", "w") as dest:
        for ligne in src:
            dest.write(ligne)

print(" fichier Copie ")