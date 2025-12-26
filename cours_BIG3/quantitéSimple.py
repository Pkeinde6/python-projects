## programme qui demande a l utilisateur de saisir une quantite de produit vendus,le prix de vente et affiche le chiffre d affaire
## données : produit vendu,prix de vente,quantite vendue

print("---------- Programme de calcul du chiffre d'affaire -------------")

prix_vente = int(input("Entrez le prix de vente du produit : "))
quantite_vendue = int(input("Entrez la quantité vendue : "))
print("Le chiffre d'affaire pour", quantite_vendue, "est de :", prix_vente * quantite_vendue, "FCFA.")