##importation de fonctions necessaires
from fonctions.verifier_entrer import verifier_saisie
play = verifier_saisie(("Voulez-vous jouer? si oui taper (1) sinon taper (0) : "),int)


while play == 1 :
    chiffre = 8
    essaie = []
    vie = 5
    nombre_indice = 3
    indices = {
        ##des indices pour deviner le chiffre 8
        0: "C'est un chiffre pair.",
        1: "C'est un chiffre entre 5 et 10.",
        2: "C'est le cube de 2.",
        3: "C'est le chiffre préféré de Lucky Luke."
    }

    print(" ")
    print("##################################################")
    print("##  BIENVENUE DANS LE JEU DE DEVINE CHIFFRE !   ##")
    print("##################################################")
    print(" ")

    while vie > 0 :
        if nombre_indice > 0:
            choix = input("Voulez-vous un indice ? (oui/non) : ")
            if choix.lower() == "oui" :
                if nombre_indice > 0 :
                    indice = len(essaie)
                    print("Indice :", indices[indice])
                    essaie.append(indice)
                    nombre_indice = nombre_indice - 1
                else :
                    print("Vous n'avez plus d'indices disponibles.")
        else:
            print("Vous n'avez plus d'indices disponibles.")
        proposition = verifier_saisie("Devinez le chiffre entre 1 et 10 : ", int)
        if(proposition != chiffre) :
            vie= vie - 1
            print("Mauvaise réponse ! Il vous reste", vie, "vies.")
        
    if vie <= 0 :
        print("Vous avez perdu ! Le chiffre était", chiffre)
        break
    if proposition == chiffre :
        print("Félicitations ! Vous avez deviné le chiffre", chiffre)
        play = verifier_saisie(("Voulez-vous rejouer? si oui taper (1) sinon taper (0) : "),int)
