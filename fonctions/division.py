def saisie_nombre(message):
    while True:
        try:
            valeur = float(input(message))
            return valeur
        except ValueError:
            print("Erreur : veuillez saisir un nombre valide.")

def division(a, b):
    if b == 0:
        print("Erreur : division par zéro interdite.")
        return None
    return a / b



