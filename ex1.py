valeur = input("Donner la valeur à chercher : ")

compteur = 0

with open("fichier.txt", "r") as f:
    for ligne in f:
        mots = ligne.split()
        for mot in mots:
            if mot == valeur:
                compteur += 1

print("Nombre d'occurrences :", compteur)