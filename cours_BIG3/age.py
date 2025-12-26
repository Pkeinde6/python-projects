#programme qui verifie l age de vote
from fonctions.verifier_entrer import verifier_saisie
while True:
        age = verifier_saisie(("Entrez votre âge : "), int)
        if age < 0 :
            print("Erreur : âge invalide, veuillez entrer un âge positif.")
        elif age < 18 :
            print("Vous êtes mineur.")
        else :
            print("Vous êtes majeur.")