#Programme qui demande une valeur entre 1 et 7 et affiche le jour correspondant 
#avec switch case
from fonctions.verifier_entrer import verifier_saisie
while True:
    jour=verifier_saisie(("Entrez un nombre entre 1 et 7 : "), int)
    match jour:
        case 1:
            print("Lundi")
        case 2:
            print("Mardi")
        case 3:
            print("Mercredi")   
        case 4:
            print("Jeudi")
        case 5:
            print("Vendredi")
        case 6:
            print("Samedi")
        case 7:
            print("Dimanche")
        case _:
            print("Erreur : nombre invalide, veuillez entrer un nombre entre 1 et 7.")  
        
