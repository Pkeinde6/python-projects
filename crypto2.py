def permutation(block, pi):
    return ''.join(block[i] for i in pi)


def inverse_permutation(block, pi):
    pi_inv = [0] * len(pi)
    for i, p in enumerate(pi):
        pi_inv[p] = i
    return ''.join(block[i] for i in pi_inv)


def xor_str(a, b):
    return ''.join(str(int(a[i]) ^ int(b[i])) for i in range(len(a)))


def chiffrement_bloc(v, K, pi):
    # Vérification message
    if len(v) % 20 != 0:
        raise ValueError("Le message doit avoir une longueur multiple de 20 bits (20, 40, 60...).")

    longueur_bloc = len(v) // 5  # taille d'un sous-bloc

    if longueur_bloc % 4 != 0:
        raise ValueError("Chaque sous-bloc doit être divisible par 4 bits.")

    nb_cles = longueur_bloc // 4

    if len(K) != nb_cles:
        raise ValueError(f"Il faut exactement {nb_cles} clés de 4 bits.")

    # vérifier chaque clé
    for cle in K:
        if len(cle) != 4:
            raise ValueError("Chaque clé doit être de 4 bits.")

    # découpage des sous-blocs
    Go = v[0*longueur_bloc : 1*longueur_bloc]
    Do = v[1*longueur_bloc : 2*longueur_bloc]
    Eo = v[2*longueur_bloc : 3*longueur_bloc]
    Fo = v[3*longueur_bloc : 4*longueur_bloc]
    Hn = v[4*longueur_bloc : 5*longueur_bloc]

    # split en blocs de 4 bits
    def split4(s):
        return [s[i:i+4] for i in range(0, len(s), 4)]

    Go4 = split4(Go)
    Do4 = split4(Do)
    Eo4 = split4(Eo)
    Fo4 = split4(Fo)

    G2_list = []
    D2_list = []
    E2_list = []
    F2_list = []

    for i in range(nb_cles):

        G0 = Go4[i]
        D0 = Do4[i]
        E0 = Eo4[i]
        F0 = Fo4[i]
        Ki = K[i]

        # TOUR 1
        D1 = xor_str(G0, Ki)
        G1 = xor_str(permutation(D0, pi), G0)

        F1 = xor_str(F0, Ki)
        E1 = xor_str(permutation(F1, pi), F0)

        # TOUR 2
        D2 = xor_str(G1, Ki)
        G2 = xor_str(permutation(D1, pi), G1)

        E2 = xor_str(E1, Ki)
        F2 = xor_str(permutation(E2, pi), E1)

        G2_list.append(G2)
        D2_list.append(D2)
        E2_list.append(E2)
        F2_list.append(F2)

    # Reconstruction
    G2 = ''.join(G2_list)
    D2 = ''.join(D2_list)
    E2 = ''.join(E2_list)
    F2 = ''.join(F2_list)

    # concaténation finale
    C = G2 + D2 + E2 + F2 + Hn

    # permutation inverse finale
    return inverse_permutation(C, pi)


# -------------------- PROGRAMME PRINCIPAL ------------------------

v = input("Entrez le texte clair binaire : ")

if len(v) % 4 != 0:
    raise ValueError("Le message doit être multiple de 20 bits (20, 40, 60...).")

longueur_bloc = len(v) // 5

if longueur_bloc % 4 != 0:
    raise ValueError("Un sous-bloc doit être divisible par 4 bits.")

nb_cles = longueur_bloc // 4

print(f"Il faut {nb_cles} clés de 4 bits.")

K = []
for i in range(nb_cles):
    cle = input(f"Entrez la clé K{i+1} (4 bits) : ")
    K.append(cle)

pi = [2, 1, 3, 0]

C = chiffrement_bloc(v, K, pi)
print("Texte chiffré :", C)
