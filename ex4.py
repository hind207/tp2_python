def ajouter_contact(nom, numero):
    with open("contacts.txt", "a") as f:
        f.write(nom + "," + numero + "\n")
def rechercher_contact(nom):
    with open("contacts.txt", "r") as f:
        for ligne in f:
            nom_fichier, numero = ligne.strip().split(",")
            if nom_fichier == nom:
                return numero
    return "Contact introuvable"
for i in range(3):
    nom = input("Donner le nom : ")
    numero = input("Donner le numéro : ")
    ajouter_contact(nom, numero)
resultat = rechercher_contact("Ait Ali")
print("Résultat :", resultat)
