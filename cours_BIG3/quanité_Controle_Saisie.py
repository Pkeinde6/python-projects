from fonctions.verifier_entrer import verifier_saisie 

print("---------- Programme de calcul du chiffre d'affaire -------------")

# Saisie et validation du prix de vente
quantite_vendue = verifier_saisie("Entrez la quantité vendue : ", int)
prix_vente = verifier_saisie("Entrez le prix de vente du produit : ", float)
print("Le chiffre d'affaire pour", quantite_vendue, "produit(s) est de :", prix_vente * quantite_vendue, "FCFA.")
print("Fin du programme.")