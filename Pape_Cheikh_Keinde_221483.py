# Exercice: 
#  Écrire un programme informatique qui permet de coder/ décoder une information selon la norme ASCII ( utiliser python).
#  L'utilisateur doit saisir une chaîne de caractères, le programme doit afficher la chaîne codée en ASCII.
# affiche un menu 1 coder 2 décoder et 0 quitter
def coder_ascii(chaine):
    return ' '.join(str(ord(char)) for char in chaine)

def decoder_ascii(chaine):
    return ''.join(chr(int(code)) for code in chaine.split())
while True:
    print("Menu :")
    print("1. Coder une chaîne en ASCII")
    print("2. Décoder une chaîne ASCII")
    print("0. Quitter")
    choix = input("Entrez votre choix (0, 1, 2) : ")
    if choix == '1':
        chaine_a_coder = input("Entrez la chaîne à coder : ")
        chaine_codee = coder_ascii(chaine_a_coder)
        print("Chaîne codée en ASCII :", chaine_codee)
    elif choix == '2':
        chaine_a_decoder = input("Entrez la chaîne ASCII à décoder : ")
        chaine_decodee = decoder_ascii(chaine_a_decoder)
        print("Chaîne décodée :", chaine_decodee)
    elif choix == '0':
        print("Au revoir !")
        break
    else:
        print("Choix invalide, veuillez réessayer.")
