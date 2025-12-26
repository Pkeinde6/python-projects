# cree un algorithme de cypher block simple 
# entrer une clé K de chiffrement (est binaire) de taille au choix
# appliquer l expension de la clé sur chaque caractere du message E = au choix
# decouper en n blocs de longueur egale
# appliquer une permutation circulaire vers la droite d'ordre 3 sur chaque bloc
# sortie des clés binaire k1 ,k2 ,....kn de longueur 4 pour chaque bloc 

def expension_cle(K, longueur_bloc, nombre_blocs):
    K_expanded = K * (longueur_bloc * nombre_blocs // len(K) + 1)
    return K_expanded[:longueur_bloc * nombre_blocs]
def permutation_circulaire_droite(block, ordre):
    ordre = ordre % len(block)
    return block[-ordre:] + block[:-ordre]
def generation_cles(v, K):
    longueur_bloc = 4
    nombre_blocs = len(v) // longueur_bloc
    K_expanded = expension_cle(K, longueur_bloc, nombre_blocs)
    cles = []
    for i in range(nombre_blocs):
        bloc = v[i * longueur_bloc:(i + 1) * longueur_bloc]
        bloc_permute = permutation_circulaire_droite(bloc, 3)
        cle_bloc = K_expanded[i * longueur_bloc:(i + 1) * longueur_bloc]
        cles.append(cle_bloc)
    return cles
# donnee enter par le user
v = input("Entrez le texte clair binaire : ")
K = input("Entrez la clé binaire : ")
cles = generation_cles(v, K)
print("Clés générées pour chaque bloc :", cles)
# exemple d'utilisation
# v = "110100101011"
# K = "100111111"
# cles = generation_cles(v, K)
