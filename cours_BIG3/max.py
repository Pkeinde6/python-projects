from fonctions.verifier_entrer import verifier_saisie
a=verifier_saisie("Entrez le premier nombre : ", float)
b=verifier_saisie("Entrez le deuxième nombre : ", float)
print("Le plus grand nombre est : ", a if a > b else b)
 