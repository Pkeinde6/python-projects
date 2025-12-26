from fonctions.division import division, saisie_nombre
#division de deux nombres avec gestion des erreurs

a= saisie_nombre("Entrez le numérateur : ") 
b= saisie_nombre("Entrez le dénominateur : ")

print("Le résultat de la division est : ", division(a, b))

